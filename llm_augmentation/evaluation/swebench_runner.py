import importlib.util
import json
import os
import platform
import shutil
import subprocess
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


@dataclass
class SweBenchResult:
    """Structured result from SWE-bench Multilingual Docker harness evaluation."""

    instance_id: str
    model_name_or_path: str
    patch_generated: bool = False
    patch_applied: bool = False
    f2p_passed: int = 0
    f2p_total: int = 0
    p2p_passed: int = 0
    p2p_total: int = 0
    resolved: bool = False
    eval_duration_seconds: float = 0.0
    report_path: Optional[str] = None
    failure_reason: str = ""

    def to_dict(self) -> Dict[str, Any]:
        return {
            "instance_id": self.instance_id,
            "model_name_or_path": self.model_name_or_path,
            "patch_generated": self.patch_generated,
            "patch_applied": self.patch_applied,
            "f2p_passed": self.f2p_passed,
            "f2p_total": self.f2p_total,
            "p2p_passed": self.p2p_passed,
            "p2p_total": self.p2p_total,
            "resolved": self.resolved,
            "eval_duration_seconds": round(self.eval_duration_seconds, 2),
            "report_path": self.report_path,
            "failure_reason": self.failure_reason,
        }


class SweBenchRunner:
    """
    Executes F2P/P2P verification via the official SWE-bench Docker harness.
    Handles ARM64 macOS linux/amd64 pre-pulling and conservative worker limits.
    """

    @staticmethod
    def resolve_swebench_python(configured_bin: Optional[str] = None) -> Optional[Path]:
        """Finds a Python interpreter with the `swebench` package installed."""
        candidates: List[Path] = []
        if configured_bin:
            candidates.append(Path(configured_bin).expanduser())
        env_bin = os.environ.get("SWEBENCH_PYTHON")
        if env_bin:
            candidates.append(Path(env_bin).expanduser())

        if importlib.util.find_spec("swebench") is not None:
            candidates.append(Path(sys.executable))

        repo_root = Path(__file__).resolve().parent.parent.parent
        candidates.extend([
            repo_root / ".venv_swebench" / "bin" / "python",
            repo_root / ".venv" / "bin" / "python",
            repo_root / "venv" / "bin" / "python",
        ])

        for p in candidates:
            if p.exists():
                return p

        # Check CLI entrypoint in PATH
        cli_bin = shutil.which("swebench")
        if cli_bin:
            py_sibling = Path(cli_bin).parent / "python"
            if py_sibling.exists():
                return py_sibling
        return None

    @staticmethod
    def export_predictions(predictions: List[Dict[str, str]], output_jsonl: Path) -> Path:
        """Writes predictions in standard SWE-bench JSONL schema."""
        output_jsonl.parent.mkdir(parents=True, exist_ok=True)
        lines = [json.dumps(p) for p in predictions]
        output_jsonl.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")
        return output_jsonl

    @staticmethod
    def resolve_docker_image_name(
        instance_id: str,
        dataset_name: str,
        swebench_python: Path,
    ) -> str:
        """Resolves the exact SWE-bench Docker Hub evaluation image tag via swebench."""
        script = (
            "from swebench.harness.utils import load_swebench_dataset, make_test_spec; "
            f"ds = load_swebench_dataset({dataset_name!r}, 'test', [{instance_id!r}]); "
            "print(make_test_spec(ds[0]).image)"
        )
        res = subprocess.run(
            [str(swebench_python), "-c", script],
            capture_output=True,
            text=True,
            check=True,
            timeout=120,
        )
        lines = [ln.strip() for ln in res.stdout.splitlines() if ln.strip()]
        return lines[-1]

    @classmethod
    def resolve_task_image(
        cls,
        instance_id: str,
        task_image: Optional[str] = None,
        dataset_name: str = "SWE-bench/SWE-bench_Multilingual",
        swebench_python: Optional[str] = None,
    ) -> str:
        """Uses task.image directly when present; falls back to swebench image resolution."""
        if task_image and task_image.strip():
            return task_image.strip()
        py_bin = cls.resolve_swebench_python(swebench_python)
        if not py_bin:
            raise RuntimeError(
                "Task image not specified and swebench Python environment not found "
                "(install swebench or configure swebench.python_bin)"
            )
        return cls.resolve_docker_image_name(instance_id, dataset_name, py_bin)

    @staticmethod
    def start_container(
        image_name: str,
        container_name: str,
        docker_platform: str = "linux/amd64",
        mounts: Optional[List[Tuple[Path, str, str]]] = None,
        timeout: int = 120,
    ) -> Tuple[bool, str]:
        """Starts a detached container with optional bind mounts `(host_path, container_path, mode)`."""
        cmd = ["docker", "run", "-d"]
        if platform.machine().lower() in {"arm64", "aarch64"} or docker_platform:
            cmd.extend(["--platform", docker_platform])
        for host_path, container_path, mode in mounts or []:
            cmd.extend(["-v", f"{Path(host_path).resolve()}:{container_path}:{mode}"])
        cmd.extend(["--name", container_name, image_name, "tail", "-f", "/dev/null"])
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        if res.returncode != 0:
            return False, (res.stderr or res.stdout).strip()
        return True, container_name

    @staticmethod
    def stop_container(container_name: Optional[str]) -> None:
        """Force-removes a running or stopped container if named."""
        if container_name:
            subprocess.run(["docker", "rm", "-f", container_name], capture_output=True)

    @staticmethod
    def ensure_docker_image(image_name: str, docker_platform: Optional[str] = "linux/amd64") -> Tuple[bool, str]:
        """
        Ensures the target Docker image exists locally.
        On ARM64 hosts, pulls explicitly with --platform linux/amd64 when docker_platform is set.
        """
        inspect = subprocess.run(
            ["docker", "image", "inspect", image_name],
            capture_output=True,
            text=True,
        )
        if inspect.returncode == 0:
            return True, f"Cached locally: {image_name}"

        cmd = ["docker", "pull"]
        if docker_platform:
            cmd.extend(["--platform", docker_platform])
        cmd.append(image_name)

        pull = subprocess.run(cmd, capture_output=True, text=True, timeout=900)
        if pull.returncode != 0:
            return False, (pull.stderr or pull.stdout).strip()
        return True, f"Pulled {image_name}"

    @staticmethod
    def effective_max_workers(requested: int = 1) -> int:
        """Clamps concurrency to 1 when Docker Desktop memory is below 16 GiB to prevent OOM."""
        try:
            res = subprocess.run(
                ["docker", "info", "--format", "{{.MemTotal}}"],
                capture_output=True,
                text=True,
                timeout=10,
            )
            if res.returncode == 0 and res.stdout.strip().isdigit():
                mem_bytes = int(res.stdout.strip())
                if mem_bytes < 16 * (1024 ** 3):
                    return 1
        except Exception:
            pass
        return max(1, requested)

    @staticmethod
    def parse_instance_report(
        report_file: Path,
        instance_id: str,
        model_name_or_path: str,
        patch_generated: bool = True,
        eval_duration_seconds: float = 0.0,
    ) -> SweBenchResult:
        """Parses SWE-bench per-instance `report.json` into a structured `SweBenchResult`."""
        data = json.loads(report_file.read_text(encoding="utf-8"))
        entry = data.get(instance_id, {})
        tests = entry.get("tests_status", {})

        f2p = tests.get("FAIL_TO_PASS", {})
        p2p = tests.get("PASS_TO_PASS", {})
        f2p_succ = len(f2p.get("success", []))
        f2p_fail = len(f2p.get("failure", []))
        p2p_succ = len(p2p.get("success", []))
        p2p_fail = len(p2p.get("failure", []))

        resolved = bool(entry.get("resolved", False))
        applied = bool(entry.get("patch_successfully_applied", False))
        reason = ""
        if not resolved:
            if not applied:
                reason = "Patch failed to apply cleanly"
            elif f2p_fail > 0:
                reason = f"Failed {f2p_fail}/{f2p_succ + f2p_fail} FAIL_TO_PASS test(s)"
            elif p2p_fail > 0:
                reason = f"Failed {p2p_fail}/{p2p_succ + p2p_fail} PASS_TO_PASS test(s)"
            elif entry.get("infra_failure"):
                reason = "SWE-bench container infrastructure failure"

        return SweBenchResult(
            instance_id=instance_id,
            model_name_or_path=model_name_or_path,
            patch_generated=patch_generated,
            patch_applied=applied,
            f2p_passed=f2p_succ,
            f2p_total=f2p_succ + f2p_fail,
            p2p_passed=p2p_succ,
            p2p_total=p2p_succ + p2p_fail,
            resolved=resolved,
            eval_duration_seconds=eval_duration_seconds,
            report_path=str(report_file),
            failure_reason=reason,
        )

    @classmethod
    def run_evaluation(
        cls,
        instance_id: str,
        model_patch: str,
        model_name_or_path: str,
        work_dir: Path,
        run_id: str,
        dataset_name: str = "SWE-bench/SWE-bench_Multilingual",
        swebench_python: Optional[str] = None,
        docker_platform: str = "linux/amd64",
        timeout: int = 900,
        max_workers: int = 1,
    ) -> SweBenchResult:
        """Runs official SWE-bench F2P/P2P Docker evaluation on a generated patch."""
        t0 = time.time()
        if not model_patch or not model_patch.strip():
            return SweBenchResult(
                instance_id=instance_id,
                model_name_or_path=model_name_or_path,
                patch_generated=False,
                failure_reason="Empty model_patch generated",
            )

        py_bin = cls.resolve_swebench_python(swebench_python)
        if not py_bin:
            return SweBenchResult(
                instance_id=instance_id,
                model_name_or_path=model_name_or_path,
                patch_generated=True,
                failure_reason="swebench Python environment not found (install swebench or configure swebench.python_bin)",
            )

        work_dir = Path(work_dir).resolve()
        work_dir.mkdir(parents=True, exist_ok=True)
        pred_file = work_dir / f"{instance_id}_{model_name_or_path}_pred.jsonl"
        cls.export_predictions(
            [{
                "instance_id": instance_id,
                "model_name_or_path": model_name_or_path,
                "model_patch": model_patch,
            }],
            pred_file,
        )

        # Ensure Docker daemon is running and pre-pull linux/amd64 image on ARM64
        try:
            image_name = cls.resolve_docker_image_name(instance_id, dataset_name, py_bin)
            ok, msg = cls.ensure_docker_image(image_name, docker_platform=docker_platform)
            if not ok:
                return SweBenchResult(
                    instance_id=instance_id,
                    model_name_or_path=model_name_or_path,
                    patch_generated=True,
                    eval_duration_seconds=time.time() - t0,
                    failure_reason=f"Docker image pull failed: {msg}",
                )
        except Exception as e:
            return SweBenchResult(
                instance_id=instance_id,
                model_name_or_path=model_name_or_path,
                patch_generated=True,
                eval_duration_seconds=time.time() - t0,
                failure_reason=f"Image preparation error: {e}",
            )

        workers = cls.effective_max_workers(max_workers)
        reports_dir = work_dir / "swebench_reports"
        reports_dir.mkdir(parents=True, exist_ok=True)

        cmd = [
            str(py_bin), "-m", "swebench.harness.run_evaluation",
            "--dataset_name", dataset_name,
            "--split", "test",
            "--instance_ids", instance_id,
            "--predictions_path", str(pred_file),
            "--max_workers", str(workers),
            "--timeout", str(timeout),
            "--run_id", run_id,
            "--report_dir", str(reports_dir),
        ]
        res = subprocess.run(cmd, cwd=work_dir, capture_output=True, text=True, timeout=timeout + 180)
        elapsed = time.time() - t0

        instance_report = work_dir / "logs" / "run_evaluation" / run_id / model_name_or_path / instance_id / "report.json"
        if instance_report.exists():
            return cls.parse_instance_report(
                report_file=instance_report,
                instance_id=instance_id,
                model_name_or_path=model_name_or_path,
                patch_generated=True,
                eval_duration_seconds=elapsed,
            )

        err_tail = (res.stderr or res.stdout or "").splitlines()[-10:]
        return SweBenchResult(
            instance_id=instance_id,
            model_name_or_path=model_name_or_path,
            patch_generated=True,
            eval_duration_seconds=elapsed,
            failure_reason="SWE-bench evaluation produced no instance report.json: " + " | ".join(err_tail),
        )
