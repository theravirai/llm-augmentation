import hashlib
import json
import os
import shlex
import shutil
import subprocess
import time
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from llm_augmentation.config import load_config
from .task import Task


@dataclass
class RepoContext:
    """
    Context representing a prepared, task-isolated target codebase and compiled artifacts.
    """
    repo_path: Path
    task_id: str
    base_commit: str
    target_classes_dirs: List[Path] = field(default_factory=list)
    is_compilable: bool = True
    compile_error: Optional[str] = None
    current_commit: str = ""
    commit_message: str = ""
    cache_dir: Optional[Path] = None
    manifest_path: Optional[Path] = None
    build_system: str = ""
    docker_image: str = ""
    dependency_jars: List[Path] = field(default_factory=list)
    runtime_dir: Optional[Path] = None
    runtime_artifacts: List[Path] = field(default_factory=list)
    runtime_kind: str = ""
    jdk_version: str = ""
    from_cache: bool = False

    @property
    def target_classes_arg(self) -> str:
        """Returns comma-separated target class directories for SootUp."""
        return ",".join(str(p.resolve()) for p in self.target_classes_dirs)

    @property
    def dependency_jars_arg(self) -> str:
        """Returns comma-separated dependency JAR paths for SootUp."""
        return ",".join(str(p.resolve()) for p in self.dependency_jars)


class RepoManager:
    """
    Manages task-isolated codebase preparation via SWE-bench Docker containers and an
    immutable per-(instance_id, base_commit) cache. Never mutates shared workspace/{repo} clones.
    """

    MANIFEST_SCHEMA_VERSION = 1

    KNOWN_WORKSPACE_ROOTS = [
        Path("workspace"),
        Path("/Volumes/BrainStorm/Github/SootUp-Store/swebench-java-evaluation/workspace"),
        Path("/Volumes/BrainStorm/Github/SootUp-Store/thesis-experiments"),
    ]

    _GRADLE_DEPS_INIT_SCRIPT = """
allprojects {
    tasks.register("exportCompileDeps") {
        doLast {
            def cfg = configurations.findByName("compileClasspath")
            if (cfg != null && cfg.canBeResolved) {
                cfg.resolve().each { f ->
                    if (f.name.endsWith(".jar")) {
                        println("DEP_JAR=" + f.absolutePath)
                    }
                }
            }
        }
    }
}
"""

    def __init__(
        self,
        workspace_roots: Optional[List[Path | str]] = None,
        task_cache_dir: Optional[Path | str] = None,
        runtime_cache_dir: Optional[Path | str] = None,
        config: Optional[Dict[str, Any]] = None,
    ):
        self.config = config if config is not None else load_config()
        paths_cfg = self.config.get("paths", {})
        sb_cfg = self.config.get("swebench", {})

        self.task_cache_dir = Path(
            task_cache_dir or paths_cfg.get("task_cache_dir", "workspace/task_cache")
        ).resolve()
        self.runtime_cache_dir = Path(
            runtime_cache_dir or paths_cfg.get("runtime_cache_dir", "workspace/runtime_cache")
        ).resolve()

        self.dataset_name: str = sb_cfg.get("dataset_name", "SWE-bench/SWE-bench_Multilingual")
        self.docker_platform: str = sb_cfg.get("docker_platform", "linux/amd64")
        self.compile_timeout: int = int(sb_cfg.get("compile_timeout", sb_cfg.get("timeout", 900)))
        self.swebench_python: Optional[str] = sb_cfg.get("python_bin")

        self.workspace_roots: List[Path] = []
        if workspace_roots:
            self.workspace_roots.extend([Path(r).resolve() for r in workspace_roots])
        for default_root in self.KNOWN_WORKSPACE_ROOTS:
            if default_root.exists() and default_root.resolve() not in self.workspace_roots:
                self.workspace_roots.append(default_root.resolve())

    @staticmethod
    def repo_slug_for(repo_or_task: str | Task) -> str:
        """Returns normalized repository folder slug (e.g. 'google/gson' -> 'google__gson')."""
        repo = repo_or_task.repo if isinstance(repo_or_task, Task) else str(repo_or_task)
        return repo.strip().replace("/", "__") or "unknown_repo"

    def get_task_cache_dir(self, task: Task) -> Path:
        """Returns the immutable cache directory keyed by (repo, instance_id, base_commit)."""
        return self.task_cache_dir / self.repo_slug_for(task) / task.instance_id / task.base_commit

    def find_repo_dir(self, repo_name: str) -> Optional[Path]:
        """
        Locates a read-only reference directory for a repo like 'google/gson' or 'apache/druid'.
        """
        short_name = repo_name.split("/")[-1]
        owner = repo_name.split("/")[0] if "/" in repo_name else ""

        search_candidates = [
            f"{owner}/{short_name}",
            f"{owner}-{short_name}/{short_name}",
            short_name,
        ]

        for root in self.workspace_roots:
            for cand in search_candidates:
                candidate_path = root / cand
                if candidate_path.is_dir() and (candidate_path / ".git").exists():
                    return candidate_path

            for p in root.glob(f"**/{short_name}"):
                if p.is_dir() and (p / ".git").exists():
                    return p

        return None

    def prepare_repo_for_task(
        self,
        task: Task,
        checkout: bool = True,  # Kept for signature compatibility; cache is always at base_commit
        compile_if_needed: bool = True,
        force_rebuild: bool = False,
    ) -> RepoContext:
        """
        Prepares an isolated, immutable task workspace at `task.base_commit`.
        Reuses a verified cache entry if present; otherwise compiles inside the task's
        SWE-bench Docker container and exports clean source, `.class` dirs, deps, and JDK runtime.
        """
        _ = checkout
        cache_dir = self.get_task_cache_dir(task)

        if not force_rebuild:
            cached_ctx = self._load_cached_context(task, cache_dir)
            if cached_ctx is not None:
                print(
                    f"[*] Using verified task cache for {task.instance_id} @ {task.base_commit[:12]} "
                    f"({len(cached_ctx.target_classes_dirs)} class dir(s), {len(cached_ctx.dependency_jars)} dep JAR(s))",
                    flush=True,
                )
                return cached_ctx

        if not compile_if_needed:
            return self._prepare_source_only_context(task, cache_dir)

        return self._build_in_docker(task, cache_dir)

    def _prepare_source_only_context(self, task: Task, cache_dir: Path) -> RepoContext:
        """
        Exports clean base_commit source without compiling or mutating shared workspace clones.
        """
        src_dir = cache_dir / "src"
        repo_ref = self.find_repo_dir(task.repo)
        if not src_dir.exists() and repo_ref and self._git_commit_exists(repo_ref, task.base_commit):
            self._export_git_archive_to_dir(repo_ref, task.base_commit, src_dir)

        effective_path = src_dir if src_dir.exists() else (repo_ref or src_dir)
        commit_msg = self._read_git_commit_subject(repo_ref, task.base_commit) if repo_ref else ""
        return RepoContext(
            repo_path=effective_path,
            task_id=task.instance_id,
            base_commit=task.base_commit,
            target_classes_dirs=[],
            is_compilable=False,
            compile_error="Compilation skipped (compile_if_needed=False) and no verified bytecode cache exists.",
            current_commit=task.base_commit if src_dir.exists() else "",
            commit_message=commit_msg,
            cache_dir=cache_dir if cache_dir.exists() else None,
        )

    def _load_cached_context(self, task: Task, cache_dir: Path) -> Optional[RepoContext]:
        """Validates an existing task cache entry strictly against manifest.json and disk state."""
        manifest_path = cache_dir / "manifest.json"
        complete_marker = cache_dir / ".complete"
        if not manifest_path.is_file() or not complete_marker.is_file():
            return None

        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        except Exception:
            return None

        if manifest.get("schema_version") != self.MANIFEST_SCHEMA_VERSION:
            return None
        if manifest.get("instance_id") != task.instance_id:
            return None
        if manifest.get("base_commit") != task.base_commit:
            return None
        if manifest.get("verified_head_commit") != task.base_commit:
            return None
        if manifest.get("compile_succeeded") is not True:
            return None

        src_dir = cache_dir / "src"
        classes_root = cache_dir / "classes"
        if not src_dir.is_dir() or not classes_root.is_dir():
            return None

        rel_class_dirs = manifest.get("class_dirs") or []
        if not rel_class_dirs:
            return None

        resolved_class_dirs: List[Path] = []
        for rel in rel_class_dirs:
            cdir = (classes_root / rel).resolve()
            if not self._is_within(cdir, classes_root.resolve()):
                return None
            if not cdir.is_dir() or not any(cdir.rglob("*.class")):
                return None
            resolved_class_dirs.append(cdir)

        deps_root = cache_dir / "deps"
        resolved_deps: List[Path] = []
        for rel_jar in manifest.get("dependency_jars") or []:
            jpath = (deps_root / rel_jar).resolve()
            if not self._is_within(jpath, deps_root.resolve()) or not jpath.is_file():
                return None
            resolved_deps.append(jpath)

        runtime_dir: Optional[Path] = None
        runtime_artifacts: List[Path] = []
        jdk_fp = manifest.get("jdk_fingerprint", "")
        if jdk_fp:
            cand_rt_dir = (self.runtime_cache_dir / jdk_fp).resolve()
            if not cand_rt_dir.is_dir() or not (cand_rt_dir / ".complete").is_file():
                return None
            runtime_dir = cand_rt_dir
            for rel_rt in manifest.get("runtime_artifacts") or []:
                rt_path = (cand_rt_dir / rel_rt).resolve()
                if not self._is_within(rt_path, cand_rt_dir) or not rt_path.exists():
                    return None
                runtime_artifacts.append(rt_path)

        return RepoContext(
            repo_path=src_dir,
            task_id=task.instance_id,
            base_commit=task.base_commit,
            target_classes_dirs=resolved_class_dirs,
            is_compilable=True,
            compile_error=None,
            current_commit=manifest.get("verified_head_commit", task.base_commit),
            commit_message=manifest.get("commit_message", ""),
            cache_dir=cache_dir,
            manifest_path=manifest_path,
            build_system=manifest.get("build_system", ""),
            docker_image=manifest.get("docker_image", ""),
            dependency_jars=resolved_deps,
            runtime_dir=runtime_dir,
            runtime_artifacts=runtime_artifacts,
            runtime_kind=manifest.get("runtime_kind", ""),
            jdk_version=manifest.get("jdk_version", ""),
            from_cache=True,
        )

    def _build_in_docker(self, task: Task, cache_dir: Path) -> RepoContext:
        """
        Checks out `task.base_commit` and compiles production bytecode inside the task's
        SWE-bench Docker image, exporting clean sources, classes, dependency JARs, and JDK runtime.
        """
        from llm_augmentation.evaluation.swebench_runner import SweBenchRunner

        try:
            image_name = SweBenchRunner.resolve_task_image(
                instance_id=task.instance_id,
                task_image=task.image,
                dataset_name=self.dataset_name,
                swebench_python=self.swebench_python,
            )
        except Exception as e:
            return RepoContext(
                repo_path=cache_dir / "src",
                task_id=task.instance_id,
                base_commit=task.base_commit,
                is_compilable=False,
                compile_error=f"Failed to resolve SWE-bench Docker image: {e}",
            )

        ok_img, msg_img = SweBenchRunner.ensure_docker_image(
            image_name, docker_platform=self.docker_platform
        )
        if not ok_img:
            return RepoContext(
                repo_path=cache_dir / "src",
                task_id=task.instance_id,
                base_commit=task.base_commit,
                docker_image=image_name,
                is_compilable=False,
                compile_error=f"Docker image preparation failed: {msg_img}",
            )

        self.task_cache_dir.mkdir(parents=True, exist_ok=True)
        self.runtime_cache_dir.mkdir(parents=True, exist_ok=True)

        safe_id = "".join(c if c.isalnum() or c in "._-" else "_" for c in task.instance_id)
        staging_dir = self.task_cache_dir / f".staging_{safe_id}_{os.getpid()}_{int(time.time())}"
        (staging_dir / "src").mkdir(parents=True, exist_ok=True)
        (staging_dir / "classes").mkdir(parents=True, exist_ok=True)
        (staging_dir / "deps").mkdir(parents=True, exist_ok=True)
        (staging_dir / "generated_sources").mkdir(parents=True, exist_ok=True)
        (staging_dir / "_gradle_init.gradle").write_text(
            self._GRADLE_DEPS_INIT_SCRIPT.strip() + "\n", encoding="utf-8"
        )

        cname = f"llm_aug.prep.{safe_id.lower()}.{os.getpid()}.{int(time.time())}"
        container_started = False
        try:
            ok_start, start_msg = SweBenchRunner.start_container(
                image_name=image_name,
                container_name=cname,
                docker_platform=self.docker_platform,
                mounts=[
                    (staging_dir, "/export", "rw"),
                    (self.runtime_cache_dir, "/runtime_cache", "rw"),
                ],
            )
            if not ok_start:
                return RepoContext(
                    repo_path=cache_dir / "src",
                    task_id=task.instance_id,
                    base_commit=task.base_commit,
                    docker_image=image_name,
                    is_compilable=False,
                    compile_error=f"Failed to start SWE-bench container '{image_name}': {start_msg}",
                )
            container_started = True

            print(
                f"[*] Compiling {task.instance_id} @ {task.base_commit[:12]} in Docker ({image_name})...",
                flush=True,
            )
            script = self._build_container_script(task.base_commit)
            exec_res = subprocess.run(
                ["docker", "exec", cname, "bash", "-c", script],
                capture_output=True,
                text=True,
                timeout=self.compile_timeout,
            )

            meta = self._parse_key_value_file(staging_dir / "_meta.env")
            build_log_path = staging_dir / "_build.log"
            build_log = build_log_path.read_text(encoding="utf-8", errors="replace") if build_log_path.exists() else ""

            if exec_res.returncode != 0 or meta.get("COMPILE_OK") != "1":
                err_tail = "\n".join(
                    (build_log or exec_res.stderr or exec_res.stdout).splitlines()[-60:]
                ).strip()
                return RepoContext(
                    repo_path=cache_dir / "src",
                    task_id=task.instance_id,
                    base_commit=task.base_commit,
                    current_commit=meta.get("HEAD_COMMIT", ""),
                    commit_message=meta.get("COMMIT_MSG", ""),
                    build_system=meta.get("BUILD_SYSTEM", ""),
                    docker_image=image_name,
                    is_compilable=False,
                    compile_error=f"Docker build failed (rc={exec_res.returncode}): {err_tail}",
                )

            build_system = meta.get("BUILD_SYSTEM", "")
            classes_root = staging_dir / "classes"
            class_dirs = self.find_target_classes(classes_root, build_system=build_system)
            if not class_dirs:
                return RepoContext(
                    repo_path=cache_dir / "src",
                    task_id=task.instance_id,
                    base_commit=task.base_commit,
                    current_commit=meta.get("HEAD_COMMIT", ""),
                    commit_message=meta.get("COMMIT_MSG", ""),
                    build_system=build_system,
                    docker_image=image_name,
                    is_compilable=False,
                    compile_error="Docker compilation exited 0, but no production .class files were exported.",
                )

            # Verify HEAD commit matches task.base_commit strictly
            head_commit = meta.get("HEAD_COMMIT", "")
            if head_commit != task.base_commit:
                return RepoContext(
                    repo_path=cache_dir / "src",
                    task_id=task.instance_id,
                    base_commit=task.base_commit,
                    current_commit=head_commit,
                    docker_image=image_name,
                    is_compilable=False,
                    compile_error=f"Container HEAD mismatch: expected {task.base_commit}, got {head_commit}",
                )

            rel_class_dirs = [str(p.relative_to(classes_root)) for p in class_dirs]
            total_class_files = sum(1 for cdir in class_dirs for _ in cdir.rglob("*.class"))
            deps_root = staging_dir / "deps"
            rel_dep_jars = sorted(str(p.relative_to(deps_root)) for p in deps_root.glob("*.jar"))

            gen_root = staging_dir / "generated_sources"
            rel_gen_dirs = sorted(
                str(p.relative_to(gen_root))
                for p in gen_root.glob("**/generated*")
                if p.is_dir() and any(p.rglob("*.java"))
            )

            jdk_fp = meta.get("JDK_FP", "")
            runtime_kind = meta.get("RUNTIME_KIND", "")
            runtime_artifacts = self._collect_runtime_artifacts(self.runtime_cache_dir / jdk_fp, runtime_kind)

            # Remove temporary helper files before sealing immutable cache
            for tmp_name in ("_gradle_init.gradle", "_meta.env", "_build.log"):
                tmp_file = staging_dir / tmp_name
                if tmp_file.exists():
                    tmp_file.unlink()

            manifest = {
                "schema_version": self.MANIFEST_SCHEMA_VERSION,
                "instance_id": task.instance_id,
                "repo": task.repo,
                "base_commit": task.base_commit,
                "verified_head_commit": head_commit,
                "commit_message": meta.get("COMMIT_MSG", ""),
                "docker_image": image_name,
                "docker_platform": self.docker_platform,
                "build_system": build_system,
                "compile_command": meta.get("COMPILE_CMD", ""),
                "compile_succeeded": True,
                "compile_error": None,
                "jdk_version": meta.get("JDK_VERSION", ""),
                "container_java_home": meta.get("JAVA_HOME", ""),
                "jdk_fingerprint": jdk_fp,
                "runtime_kind": runtime_kind,
                "runtime_artifacts": runtime_artifacts,
                "class_dirs": rel_class_dirs,
                "total_class_files": total_class_files,
                "dependency_jars": rel_dep_jars,
                "generated_source_dirs": rel_gen_dirs,
                "created_at_utc": datetime.now(timezone.utc).isoformat(),
            }
            (staging_dir / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
            (staging_dir / ".complete").write_text("ok\n", encoding="utf-8")

            cache_dir.parent.mkdir(parents=True, exist_ok=True)
            if cache_dir.exists():
                shutil.rmtree(cache_dir)
            staging_dir.rename(cache_dir)

            ctx = self._load_cached_context(task, cache_dir)
            if ctx is None:
                return RepoContext(
                    repo_path=cache_dir / "src",
                    task_id=task.instance_id,
                    base_commit=task.base_commit,
                    docker_image=image_name,
                    is_compilable=False,
                    compile_error="Post-promotion cache validation failed.",
                )
            ctx.from_cache = False
            print(
                f"[+] Prepared immutable cache for {task.instance_id}: "
                f"build={ctx.build_system}, classes={total_class_files} files across {len(ctx.target_classes_dirs)} dir(s), "
                f"deps={len(ctx.dependency_jars)} JAR(s), jdk='{ctx.jdk_version}'",
                flush=True,
            )
            return ctx

        except subprocess.TimeoutExpired:
            return RepoContext(
                repo_path=cache_dir / "src",
                task_id=task.instance_id,
                base_commit=task.base_commit,
                docker_image=image_name,
                is_compilable=False,
                compile_error=f"Docker build timed out after {self.compile_timeout}s",
            )
        except Exception as e:
            return RepoContext(
                repo_path=cache_dir / "src",
                task_id=task.instance_id,
                base_commit=task.base_commit,
                docker_image=image_name,
                is_compilable=False,
                compile_error=f"Docker build exception: {e}",
            )
        finally:
            if container_started:
                from llm_augmentation.evaluation.swebench_runner import SweBenchRunner
                SweBenchRunner.stop_container(cname)
            if staging_dir.exists():
                shutil.rmtree(staging_dir, ignore_errors=True)

    @staticmethod
    def _build_container_script(base_commit: str) -> str:
        """
        Generates the deterministic bash script executed inside `/testbed` in the SWE-bench container.
        """
        q_commit = shlex.quote(base_commit)
        return f"""set -uo pipefail
cd /testbed
git config --global --add safe.directory /testbed

# Discover any pre-compiled Maven modules BEFORE git clean (SWE-bench image hints for large multi-module repos)
PREBUILT_MODULES=""
for tc in $(find . -path '*/target/classes' -type d 2>/dev/null); do
  mod="${{tc%/target/classes}}"
  mod="${{mod#./}}"
  if [ -n "$mod" ] && [ "$mod" != "." ] && [ -f "$mod/pom.xml" ]; then
    PREBUILT_MODULES="${{PREBUILT_MODULES:+$PREBUILT_MODULES,}}$mod"
  fi
done
PREBUILT_MODULES=$(printf '%s' "$PREBUILT_MODULES" | tr ',' '\\n' | sort -u | paste -sd, -)

# Preserve any container-level build-system compatibility fix (e.g. pom.xml version pin) if already at target base_commit
PRE_HEAD=$(git rev-parse HEAD 2>/dev/null || true)
rm -f /tmp/_container_env.patch
if [ "$PRE_HEAD" = {q_commit} ]; then
  git diff > /tmp/_container_env.patch 2>/dev/null || rm -f /tmp/_container_env.patch
fi

git checkout -f {q_commit} >/dev/null 2>&1
git clean -fdx >/dev/null 2>&1 || true
if [ -s /tmp/_container_env.patch ]; then
  git apply /tmp/_container_env.patch >/dev/null 2>&1 || true
fi

HEAD_COMMIT=$(git rev-parse HEAD)
COMMIT_MSG=$(git log -1 --pretty=%s | tr '\\n' ' ')
if [ "$HEAD_COMMIT" != {q_commit} ]; then
  echo "HEAD_COMMIT=$HEAD_COMMIT" > /export/_meta.env
  echo "COMPILE_OK=0" >> /export/_meta.env
  echo "Git checkout verification failed: $HEAD_COMMIT != {base_commit}" > /export/_build.log
  exit 1
fi

# 1. Export clean tracked sources BEFORE compiling
git archive --format=tar HEAD | tar -xf - -C /export/src

# 2. Detect JDK and cache target runtime once per JDK fingerprint
JAVA_VER=$(java -version 2>&1 | head -n 1 | tr '\\n' ' ')
ARCH=$(uname -m)
JDK_FP=$(printf '%s_%s' "$JAVA_VER" "$ARCH" | tr -cs 'A-Za-z0-9._-' '_' | sed 's/^_//;s/_$//')
JAVA_HOME_VAL="${{JAVA_HOME:-}}"
if [ -z "$JAVA_HOME_VAL" ]; then
  JAVA_BIN=$(command -v java)
  JAVA_HOME_VAL=$(dirname "$(dirname "$(readlink -f "$JAVA_BIN")")")
fi

RT_KIND="none"
RT_DIR="/runtime_cache/$JDK_FP"
if [ -f "$RT_DIR/.complete" ]; then
  if [ -f "$RT_DIR/rt.jar" ] || [ -f "$RT_DIR/runtime.jar" ]; then
    RT_KIND="rt_jar"
  elif [ -d "$RT_DIR/modules" ]; then
    RT_KIND="jimage_modules"
  fi
else
  RT_STAGE="/runtime_cache/.staging_${{JDK_FP}}_$$"
  rm -rf "$RT_STAGE"
  mkdir -p "$RT_STAGE"
  if [ -f "$JAVA_HOME_VAL/jre/lib/rt.jar" ]; then
    cp "$JAVA_HOME_VAL/jre/lib/rt.jar" "$RT_STAGE/rt.jar"
    [ -f "$JAVA_HOME_VAL/jre/lib/jce.jar" ] && cp "$JAVA_HOME_VAL/jre/lib/jce.jar" "$RT_STAGE/jce.jar" || true
    [ -f "$JAVA_HOME_VAL/jre/lib/jsse.jar" ] && cp "$JAVA_HOME_VAL/jre/lib/jsse.jar" "$RT_STAGE/jsse.jar" || true
    RT_KIND="rt_jar"
  elif [ -f "$JAVA_HOME_VAL/lib/rt.jar" ]; then
    cp "$JAVA_HOME_VAL/lib/rt.jar" "$RT_STAGE/rt.jar"
    RT_KIND="rt_jar"
  elif [ -x "$JAVA_HOME_VAL/bin/jimage" ] && [ -f "$JAVA_HOME_VAL/lib/modules" ]; then
    JIMG_TMP="/tmp/_jimg_$$"
    rm -rf "$JIMG_TMP"
    "$JAVA_HOME_VAL/bin/jimage" extract --dir="$JIMG_TMP" "$JAVA_HOME_VAL/lib/modules" >/dev/null 2>&1
    if [ -x "$JAVA_HOME_VAL/bin/jar" ]; then
      JAR_ARGS=""
      for mdir in "$JIMG_TMP"/*; do
        [ -d "$mdir" ] && JAR_ARGS="$JAR_ARGS -C $mdir ."
      done
      "$JAVA_HOME_VAL/bin/jar" cf "$RT_STAGE/runtime.jar" $JAR_ARGS >/dev/null 2>&1 && RT_KIND="rt_jar" || true
      rm -rf "$JIMG_TMP"
    fi
    if [ "$RT_KIND" != "rt_jar" ]; then
      mkdir -p "$RT_STAGE/modules"
      mv "$JIMG_TMP"/* "$RT_STAGE/modules/" 2>/dev/null || true
      rm -rf "$JIMG_TMP"
      RT_KIND="jimage_modules"
    fi
  fi
  if [ "$RT_KIND" != "none" ]; then
    touch "$RT_STAGE/.complete"
    if [ ! -f "$RT_DIR/.complete" ]; then
      rm -rf "$RT_DIR" 2>/dev/null || true
      mv "$RT_STAGE" "$RT_DIR" 2>/dev/null || rm -rf "$RT_STAGE"
    else
      rm -rf "$RT_STAGE"
    fi
  else
    rm -rf "$RT_STAGE"
  fi
fi

# 3. Detect build system and compile production classes
BUILD_SYSTEM=""
COMPILE_CMD=""
MVN_TOOL=""
if [ -f mvnw ]; then
  chmod +x mvnw
  BUILD_SYSTEM="mvnw"
  MVN_TOOL="./mvnw"
  COMPILE_CMD="./mvnw compile -DskipTests -B"
elif [ -f pom.xml ]; then
  if command -v mvnd >/dev/null 2>&1; then
    BUILD_SYSTEM="mvnd"
    MVN_TOOL="mvnd"
    COMPILE_CMD="mvnd compile -DskipTests -B"
  else
    BUILD_SYSTEM="maven"
    MVN_TOOL="mvn"
    COMPILE_CMD="mvn compile -DskipTests -B"
  fi
elif [ -f gradlew ]; then
  chmod +x gradlew
  BUILD_SYSTEM="gradle"
  COMPILE_CMD="./gradlew compileJava --no-daemon"
elif [ -f build.xml ]; then
  BUILD_SYSTEM="ant"
  COMPILE_CMD="ant compile"
else
  echo "COMPILE_OK=0" > /export/_meta.env
  echo "HEAD_COMMIT=$HEAD_COMMIT" >> /export/_meta.env
  echo "No supported build system (mvnw, pom.xml, gradlew, build.xml) found in /testbed" > /export/_build.log
  exit 1
fi

SCOPED_PL_FLAG=""
set +e
if [ "$BUILD_SYSTEM" = "gradle" ]; then
  ./gradlew compileJava --no-daemon > /export/_build.log 2>&1
  BUILD_RC=$?
  if [ $BUILD_RC -ne 0 ]; then
    ./gradlew classes --no-daemon >> /export/_build.log 2>&1
    BUILD_RC=$?
    [ $BUILD_RC -eq 0 ] && COMPILE_CMD="./gradlew classes --no-daemon"
  fi
else
  POM_COUNT=$(find . -maxdepth 3 -name 'pom.xml' 2>/dev/null | wc -l | tr -d ' ')
  if [ -n "$PREBUILT_MODULES" ] && [ "$POM_COUNT" -gt 10 ]; then
    # Large multi-module repo (e.g. Druid/Lucene): compile the pre-warmed module graph offline first
    SCOPED_PL_FLAG="-pl $PREBUILT_MODULES -am"
    COMPILE_CMD="$MVN_TOOL compile -o -DskipTests -B $SCOPED_PL_FLAG"
    $COMPILE_CMD > /export/_build.log 2>&1
    BUILD_RC=$?
    if [ $BUILD_RC -ne 0 ]; then
      COMPILE_CMD="$MVN_TOOL compile -DskipTests -B $SCOPED_PL_FLAG"
      $COMPILE_CMD >> /export/_build.log 2>&1
      BUILD_RC=$?
    fi
  else
    $COMPILE_CMD > /export/_build.log 2>&1
    BUILD_RC=$?
    if [ $BUILD_RC -ne 0 ]; then
      if [ -n "$PREBUILT_MODULES" ]; then
        SCOPED_PL_FLAG="-pl $PREBUILT_MODULES -am"
      fi
      COMPILE_CMD="$MVN_TOOL compile -o -DskipTests -B $SCOPED_PL_FLAG"
      $COMPILE_CMD >> /export/_build.log 2>&1
      BUILD_RC=$?
    fi
  fi
fi
set -e

{{
  echo "HEAD_COMMIT=$HEAD_COMMIT"
  echo "COMMIT_MSG=$COMMIT_MSG"
  echo "BUILD_SYSTEM=$BUILD_SYSTEM"
  echo "COMPILE_CMD=$COMPILE_CMD"
  echo "JDK_VERSION=$JAVA_VER"
  echo "JAVA_HOME=$JAVA_HOME_VAL"
  echo "JDK_FP=$JDK_FP"
  echo "RUNTIME_KIND=$RT_KIND"
}} > /export/_meta.env

if [ $BUILD_RC -ne 0 ]; then
  echo "COMPILE_OK=0" >> /export/_meta.env
  exit $BUILD_RC
fi

# 4. Discover and export production .class directories
export_dir() {{
  local rel="${{1#./}}"
  mkdir -p "/export/classes/$(dirname "$rel")"
  cp -a "$rel" "/export/classes/$rel"
}}

if [ "$BUILD_SYSTEM" = "mvnw" ] || [ "$BUILD_SYSTEM" = "mvnd" ] || [ "$BUILD_SYSTEM" = "maven" ]; then
  while IFS= read -r d; do
    [ -z "$d" ] && continue
    case "$d" in
      */src/target/classes|*/test-classes*) continue ;;
    esac
    if find "$d" -name '*.class' -print -quit | grep -q .; then
      export_dir "$d"
    fi
  done < <(find . -path '*/target/classes' -type d)

  while IFS= read -r g; do
    [ -z "$g" ] && continue
    rel="${{g#./}}"
    mkdir -p "/export/generated_sources/$(dirname "$rel")"
    cp -a "$rel" "/export/generated_sources/$rel"
  done < <(find . -path '*/target/generated-sources' -type d)

elif [ "$BUILD_SYSTEM" = "gradle" ]; then
  while IFS= read -r d; do
    [ -z "$d" ] && continue
    if find "$d" -name '*.class' -print -quit | grep -q .; then
      export_dir "$d"
    fi
  done < <(find . \\( -path '*/build/classes/java/main' -o -path '*/build/classes/kotlin/main' -o -path '*/build/classes/groovy/main' \\) -type d)

  while IFS= read -r g; do
    [ -z "$g" ] && continue
    rel="${{g#./}}"
    mkdir -p "/export/generated_sources/$(dirname "$rel")"
    cp -a "$rel" "/export/generated_sources/$rel"
  done < <(find . -path '*/build/generated/sources' -type d)

elif [ "$BUILD_SYSTEM" = "ant" ]; then
  for d in build/lombok-main build/lombok-main8 build/lombok-utils build/lombok-utils6 build/lombok-transplants; do
    if [ -d "$d" ] && find "$d" -name '*.class' -print -quit | grep -q .; then
      export_dir "$d"
    fi
  done
  while IFS= read -r d; do
    [ -z "$d" ] && continue
    case "$d" in
      *test*|*Test*|*stub*|*spiProcessor*|*mavenEcjBootstrapAgent*|*lombok-version*) continue ;;
    esac
    if [ ! -d "/export/classes/${{d#./}}" ] && find "$d" -name '*.class' -print -quit | grep -q .; then
      export_dir "$d"
    fi
  done < <(find build -maxdepth 3 \\( -name 'classes' -o -name 'main' \\) -type d 2>/dev/null)
fi

# 5. Export project dependency JARs
copy_dep_jar() {{
  local jar_path="$1"
  local allow_in_testbed="${{2:-0}}"
  [ -f "$jar_path" ] || return 0
  if [ "$allow_in_testbed" != "1" ]; then
    case "$jar_path" in
      /testbed/*) return 0 ;;
    esac
  fi
  local base
  base=$(basename "$jar_path")
  if [ ! -f "/export/deps/$base" ]; then
    cp "$jar_path" "/export/deps/$base"
  else
    local tag
    tag=$(printf '%s' "$jar_path" | cksum | awk '{{print $1}}')
    cp "$jar_path" "/export/deps/${{tag}}_${{base}}"
  fi
}}

if [ -n "$MVN_TOOL" ]; then
  rm -f /tmp/_deps_cp.txt
  $MVN_TOOL dependency:build-classpath -o $SCOPED_PL_FLAG -Dmdep.outputFile=/tmp/_deps_cp.txt -Dmdep.appendOutput=true -Dmdep.includeScope=compile -q -B >/dev/null 2>&1 || \
  $MVN_TOOL dependency:build-classpath $SCOPED_PL_FLAG -Dmdep.outputFile=/tmp/_deps_cp.txt -Dmdep.appendOutput=true -Dmdep.includeScope=compile -q -B >/dev/null 2>&1 || true
  if [ -f /tmp/_deps_cp.txt ]; then
    while IFS= read -r jp; do
      copy_dep_jar "$jp" 0
    done < <(tr ':' '\\n' < /tmp/_deps_cp.txt | sort -u)
  fi
elif [ "$BUILD_SYSTEM" = "gradle" ]; then
  ./gradlew --init-script /export/_gradle_init.gradle exportCompileDeps --no-daemon -q 2>/dev/null | sed -n 's/^DEP_JAR=//p' | sort -u > /tmp/_deps_cp.txt || true
  while IFS= read -r jp; do
    copy_dep_jar "$jp" 0
  done < /tmp/_deps_cp.txt
elif [ "$BUILD_SYSTEM" = "ant" ] && [ -d lib ]; then
  while IFS= read -r jp; do
    copy_dep_jar "/testbed/${{jp#./}}" 1
  done < <(find lib -name '*.jar' \
    ! -path '*/test/*' \
    ! -path '*/sources/*' \
    ! -path '*/buildtools/*' \
    ! -path '*/javac6/*' \
    ! -name '*junit*' \
    ! -name '*hamcrest*' \
    ! -name 'ivyplusplus.jar' \
    ! -name 'openjdk*_rt.jar')
fi

echo "COMPILE_OK=1" >> /export/_meta.env
exit 0
"""

    @staticmethod
    def _parse_key_value_file(path: Path) -> Dict[str, str]:
        data: Dict[str, str] = {}
        if not path.is_file():
            return data
        for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
            if "=" in line:
                k, v = line.split("=", 1)
                data[k.strip()] = v.strip()
        return data

    @staticmethod
    def _collect_runtime_artifacts(rt_dir: Path, runtime_kind: str) -> List[str]:
        if not rt_dir.is_dir():
            return []
        if runtime_kind == "rt_jar":
            return sorted(p.name for p in rt_dir.glob("*.jar") if p.is_file())
        if runtime_kind == "jimage_modules":
            mod_root = rt_dir / "modules"
            if not mod_root.is_dir():
                return []
            return sorted(
                f"modules/{p.name}"
                for p in mod_root.iterdir()
                if p.is_dir() and any(p.rglob("*.class"))
            )
        return []

    @staticmethod
    def _is_within(child: Path, parent: Path) -> bool:
        try:
            child.relative_to(parent)
            return True
        except ValueError:
            return False

    @staticmethod
    def _git_commit_exists(repo_dir: Path, commit: str) -> bool:
        try:
            res = subprocess.run(
                ["git", "cat-file", "-e", f"{commit}^{{commit}}"],
                cwd=repo_dir,
                capture_output=True,
                timeout=15,
            )
            return res.returncode == 0
        except Exception:
            return False

    @staticmethod
    def _read_git_commit_subject(repo_dir: Path, commit: str) -> str:
        try:
            return subprocess.check_output(
                ["git", "log", "-1", "--pretty=%s", commit],
                cwd=repo_dir,
                text=True,
                stderr=subprocess.DEVNULL,
                timeout=15,
            ).strip()
        except Exception:
            return ""

    @staticmethod
    def _export_git_archive_to_dir(repo_dir: Path, commit: str, dst_dir: Path) -> bool:
        try:
            dst_dir.mkdir(parents=True, exist_ok=True)
            archive = subprocess.run(
                ["git", "archive", "--format=tar", commit],
                cwd=repo_dir,
                capture_output=True,
                check=True,
                timeout=120,
            )
            subprocess.run(
                ["tar", "-xf", "-", "-C", str(dst_dir)],
                input=archive.stdout,
                check=True,
                capture_output=True,
                timeout=120,
            )
            return True
        except Exception:
            shutil.rmtree(dst_dir, ignore_errors=True)
            return False

    @classmethod
    def detect_build_system(cls, repo_dir: Path) -> Optional[str]:
        if (repo_dir / "mvnw").is_file():
            return "mvnw"
        if (repo_dir / "pom.xml").is_file():
            return "maven"
        if (repo_dir / "gradlew").is_file():
            return "gradle"
        if (repo_dir / "build.xml").is_file():
            return "ant"
        return None

    @classmethod
    def find_target_classes(
        cls,
        repo_dir: Path,
        build_system: Optional[str] = None,
    ) -> List[Path]:
        """
        Finds all production compiled class directories containing `.class` files
        across Maven (`target/classes`), Gradle (`build/classes/*/main`), and Ant (`build/lombok-*`).
        """
        if not repo_dir.exists():
            return []

        dirs: List[Path] = []
        seen = set()

        def _add_if_has_classes(path: Path) -> None:
            resolved = path.resolve()
            if resolved in seen:
                return
            if path.is_dir() and any(path.rglob("*.class")):
                seen.add(resolved)
                dirs.append(path)

        # Maven
        if build_system in (None, "maven", "mvnd", "mvnw"):
            for p in repo_dir.glob("**/target/classes"):
                p_str = str(p)
                if "/src/target/classes" in p_str or "test-classes" in p_str:
                    continue
                _add_if_has_classes(p)

        # Gradle
        if build_system in (None, "gradle"):
            for pattern in (
                "**/build/classes/java/main",
                "**/build/classes/kotlin/main",
                "**/build/classes/groovy/main",
            ):
                for p in repo_dir.glob(pattern):
                    _add_if_has_classes(p)

        # Ant (Lombok & generic Ant)
        if build_system in (None, "ant"):
            for name in (
                "build/lombok-main",
                "build/lombok-main8",
                "build/lombok-utils",
                "build/lombok-utils6",
                "build/lombok-transplants",
            ):
                _add_if_has_classes(repo_dir / name)
            for pattern in ("**/build/**/classes", "**/build/classes*"):
                for p in repo_dir.glob(pattern):
                    p_str = str(p).lower()
                    if any(
                        skip in p_str
                        for skip in (
                            "test",
                            "stub",
                            "spiprocessor",
                            "mavenecjbootstrapagent",
                            "lombok-version",
                        )
                    ):
                        continue
                    _add_if_has_classes(p)

        return sorted(dirs, key=lambda p: str(p))
