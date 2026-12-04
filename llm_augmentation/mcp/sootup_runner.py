import os
import subprocess
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Tuple

from llm_augmentation.config import load_config


class SootUpContainerRunner:
    """
    Runs SootUp Java 17 engine (`SootUpMcpServer` / `SootUpAnalyzer`) inside a dedicated
    Java 17 Docker container with read-only mounts for compiled classes, dependency JARs,
    and target JDK runtime artifacts.
    """

    def __init__(self, sootup_engine_dir: str | Path, config: Optional[Dict] = None):
        self.engine_dir = Path(sootup_engine_dir).resolve()
        self.config = config if config is not None else load_config()
        sootup_cfg = self.config.get("sootup", {})
        self.docker_image: str = sootup_cfg.get("docker_image", "eclipse-temurin:17-jdk")
        self.jvm_memory: str = sootup_cfg.get("jvm_memory", "-Xmx4g")

    def ensure_ready(self) -> None:
        """Ensures sootup_engine classes + bundled libs exist and the Java 17 Docker image is available."""
        classes_dir = self.engine_dir / "target" / "classes"
        libs_dir = self.engine_dir / "target" / "libs"
        if not classes_dir.is_dir() or not libs_dir.is_dir() or not any(libs_dir.glob("*.jar")):
            res = subprocess.run(["mvn", "-o", "compile", "-q"], cwd=self.engine_dir)
            if res.returncode != 0:
                subprocess.run(["mvn", "compile", "-q"], cwd=self.engine_dir, check=True)

        from llm_augmentation.evaluation.swebench_runner import SweBenchRunner

        ok, msg = SweBenchRunner.ensure_docker_image(self.docker_image, docker_platform=None)
        if not ok:
            raise RuntimeError(f"Failed to prepare SootUp Java 17 image '{self.docker_image}': {msg}")

    @staticmethod
    def _normalize_paths(paths: Optional[str | Path | Iterable[str | Path]]) -> List[Path]:
        if not paths:
            return []
        if isinstance(paths, (str, Path)):
            raw_items = [p.strip() for p in str(paths).split(",") if p.strip()]
        else:
            raw_items = [str(p).strip() for p in paths if str(p).strip()]
        return [Path(item).resolve() for item in raw_items]

    @staticmethod
    def _relative_to(child: Path, parent: Path) -> Optional[Path]:
        try:
            return child.relative_to(parent)
        except ValueError:
            return None

    def prepare_mounts_and_paths(
        self,
        target_dirs: Optional[str | Path | Iterable[str | Path]] = None,
        library_paths: Optional[str | Path | Iterable[str | Path]] = None,
        runtime_paths: Optional[str | Path | Iterable[str | Path]] = None,
        cache_dir: Optional[Path] = None,
        runtime_dir: Optional[Path] = None,
    ) -> Tuple[List[Tuple[Path, str, str]], str, str, str]:
        """
        Builds read-only Docker bind mounts and maps host paths into container paths.
        Returns `(mounts, mapped_target_dir, mapped_library_paths, mapped_runtime_paths)`.
        """
        mounts: List[Tuple[Path, str, str]] = [(self.engine_dir, "/engine", "ro")]
        mounted_roots: Dict[Path, str] = {self.engine_dir: "/engine"}

        if cache_dir is not None:
            c_res = Path(cache_dir).resolve()
            if c_res.exists() and c_res not in mounted_roots:
                mounts.append((c_res, "/task_cache", "ro"))
                mounted_roots[c_res] = "/task_cache"

        if runtime_dir is not None:
            r_res = Path(runtime_dir).resolve()
            if r_res.exists() and r_res not in mounted_roots:
                mounts.append((r_res, "/jdk_runtime", "ro"))
                mounted_roots[r_res] = "/jdk_runtime"

        extra_counter = 0

        def map_path(host_path: Path) -> str:
            nonlocal extra_counter
            resolved = host_path.resolve()
            for root, c_root in mounted_roots.items():
                rel = self._relative_to(resolved, root)
                if rel is not None:
                    rel_str = str(rel).replace("\\", "/")
                    return c_root if rel_str == "." else f"{c_root}/{rel_str}"

            mount_src = resolved if resolved.is_dir() else resolved.parent
            if mount_src in mounted_roots:
                c_base = mounted_roots[mount_src]
            else:
                c_base = f"/extra_{extra_counter}"
                extra_counter += 1
                if mount_src.exists():
                    mounts.append((mount_src, c_base, "ro"))
                mounted_roots[mount_src] = c_base
            if resolved == mount_src:
                return c_base
            return f"{c_base}/{resolved.name}"

        mapped_targets = [map_path(p) for p in self._normalize_paths(target_dirs)]
        mapped_libs = [map_path(p) for p in self._normalize_paths(library_paths)]
        mapped_runtime = [map_path(p) for p in self._normalize_paths(runtime_paths)]

        return (
            mounts,
            ",".join(mapped_targets),
            ",".join(mapped_libs),
            ",".join(mapped_runtime),
        )

    def build_stdio_mcp_command(
        self,
        mounts: List[Tuple[Path, str, str]],
        mapped_target_dir: str,
        mapped_library_paths: str,
        mapped_runtime_paths: str,
    ) -> List[str]:
        """Builds `docker run -i --rm ...` command launching `SootUpMcpServer` in Java 17."""
        cmd = ["docker", "run", "-i", "--rm"]
        for host_path, c_path, mode in mounts:
            cmd.extend(["-v", f"{host_path}:{c_path}:{mode}"])
        if mapped_library_paths:
            cmd.extend(["-e", f"SOOTUP_LIBRARY_PATHS={mapped_library_paths}"])
        if mapped_runtime_paths:
            cmd.extend(["-e", f"SOOTUP_RUNTIME_PATHS={mapped_runtime_paths}"])
        cmd.extend([
            self.docker_image,
            "java",
            self.jvm_memory,
            "-cp",
            "/engine/target/classes:/engine/target/libs/*",
            "org.sootup.analyzer.SootUpMcpServer",
        ])
        if mapped_target_dir:
            cmd.append(mapped_target_dir)
        return cmd

    def open_batch_session(
        self,
        mounts: List[Tuple[Path, str, str]],
        mapped_target_dir: str,
        mapped_library_paths: str = "",
        mapped_runtime_paths: str = "",
    ) -> "SootUpBatchSession":
        """Opens a single Java 17 `SootUpAnalyzer --batch` container process reusing one JavaView."""
        cmd = ["docker", "run", "-i", "--rm"]
        for host_path, c_path, mode in mounts:
            cmd.extend(["-v", f"{host_path}:{c_path}:{mode}"])
        if mapped_library_paths:
            cmd.extend(["-e", f"SOOTUP_LIBRARY_PATHS={mapped_library_paths}"])
        if mapped_runtime_paths:
            cmd.extend(["-e", f"SOOTUP_RUNTIME_PATHS={mapped_runtime_paths}"])
        cmd.extend([
            self.docker_image,
            "java",
            self.jvm_memory,
            "-cp",
            "/engine/target/classes:/engine/target/libs/*",
            "org.sootup.analyzer.SootUpAnalyzer",
            mapped_target_dir,
            "--batch",
        ])
        return SootUpBatchSession(cmd, cwd=self.engine_dir)

    def start_analyzer_session(
        self,
        container_name: str,
        mounts: List[Tuple[Path, str, str]],
        mapped_library_paths: str = "",
        mapped_runtime_paths: str = "",
    ) -> Tuple[bool, str]:
        """Starts a short-lived Java 17 container for batched `SootUpAnalyzer` invocations."""
        cmd = ["docker", "run", "-d"]
        for host_path, c_path, mode in mounts:
            cmd.extend(["-v", f"{host_path}:{c_path}:{mode}"])
        if mapped_library_paths:
            cmd.extend(["-e", f"SOOTUP_LIBRARY_PATHS={mapped_library_paths}"])
        if mapped_runtime_paths:
            cmd.extend(["-e", f"SOOTUP_RUNTIME_PATHS={mapped_runtime_paths}"])
        cmd.extend(["--name", container_name, self.docker_image, "tail", "-f", "/dev/null"])
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        if res.returncode != 0:
            return False, (res.stderr or res.stdout).strip()
        return True, container_name

    def exec_analyzer(
        self,
        container_name: str,
        mapped_target_dir: str,
        analyzer_args: List[str],
        timeout: int = 120,
    ) -> subprocess.CompletedProcess:
        """Executes `SootUpAnalyzer` inside an already-running Java 17 container."""
        cmd = [
            "docker", "exec", container_name,
            "java", self.jvm_memory,
            "-cp", "/engine/target/classes:/engine/target/libs/*",
            "org.sootup.analyzer.SootUpAnalyzer",
            mapped_target_dir,
            *analyzer_args,
        ]
        return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)


class SootUpBatchSession:
    """Persistent stdio session to `SootUpAnalyzer --batch` inside a Java 17 Docker container."""

    SENTINEL = "__SOOTUP_END__"

    def __init__(self, cmd: List[str], cwd: Path):
        self.process = subprocess.Popen(
            cmd,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            bufsize=1,
            cwd=cwd,
        )

    def query(self, mode: str, *args: str) -> str:
        if not self.process or self.process.poll() is not None:
            raise RuntimeError("SootUpAnalyzer batch process is not running.")
        line = "\t".join([mode, *(a for a in args if a is not None)]) + "\n"
        self.process.stdin.write(line)
        self.process.stdin.flush()

        out_lines: List[str] = []
        while True:
            resp_line = self.process.stdout.readline()
            if not resp_line:
                stderr_out = self.process.stderr.read()
                raise RuntimeError(f"SootUpAnalyzer batch process closed unexpectedly. Stderr: {stderr_out}")
            stripped = resp_line.rstrip("\r\n")
            if stripped == self.SENTINEL:
                break
            if not stripped.startswith("SLF4J"):
                out_lines.append(stripped)
        return "\n".join(out_lines).strip()

    def close(self) -> None:
        if self.process:
            try:
                if self.process.stdin and not self.process.stdin.closed:
                    self.process.stdin.close()
                self.process.wait(timeout=2)
            except Exception:
                try:
                    self.process.terminate()
                    self.process.wait(timeout=3)
                except Exception:
                    self.process.kill()
            finally:
                self.process = None

    def __enter__(self) -> "SootUpBatchSession":
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        self.close()
