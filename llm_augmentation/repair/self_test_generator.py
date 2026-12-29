import hashlib
import json
import re
import shlex
import subprocess
import tempfile
import time
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from llm_augmentation.agents.llm_gateway import LLMGateway
from llm_augmentation.benchmark.repo_manager import RepoContext
from llm_augmentation.benchmark.task import Task
from llm_augmentation.evaluation.swebench_runner import SweBenchRunner
from llm_augmentation.tools.source_tools import SOURCE_TOOLS, SourceToolsExecutor


@dataclass
class SelfTestExecutionResult:
    """Structured outcome of compiling and running a self-generated JUnit test in Docker."""

    status: str  # "passed", "failed", "compile_error", "infra_error"
    compiled: bool = False
    passed: bool = False
    failed: bool = False
    tests_run: int = 0
    failure_summary: str = ""
    raw_log_tail: str = ""
    exit_code: int = -1
    duration_seconds: float = 0.0

    def to_dict(self) -> Dict[str, Any]:
        return {
            "status": self.status,
            "compiled": self.compiled,
            "passed": self.passed,
            "failed": self.failed,
            "tests_run": self.tests_run,
            "failure_summary": self.failure_summary,
            "exit_code": self.exit_code,
            "duration_seconds": round(self.duration_seconds, 2),
        }


@dataclass
class SelfTestSpec:
    """Frozen, shared self-generated regression test for a benchmark task (zero-oracle)."""

    schema_version: int
    task_id: str
    repo: str
    base_commit: str
    build_system: str
    test_rel_path: str
    test_class: str
    test_code: str
    test_module: str = ""
    rationale: str = ""
    valid: bool = False
    compiled_on_base: bool = False
    failed_on_base: bool = False
    base_status: str = ""
    base_failure_kind: str = ""  # "assertion", "exception", "compile_error", "infra_error", ""
    base_failure_summary: str = ""
    generation_attempts: int = 0
    token_usage: Dict[str, int] = field(default_factory=lambda: {
        "prompt_tokens": 0,
        "completion_tokens": 0,
        "total_tokens": 0,
    })
    latency_seconds: float = 0.0
    sha256: str = ""
    model: str = ""
    created_at_utc: str = ""
    system_prompt: str = ""

    def to_meta_dict(self) -> Dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "task_id": self.task_id,
            "repo": self.repo,
            "base_commit": self.base_commit,
            "build_system": self.build_system,
            "test_rel_path": self.test_rel_path,
            "test_class": self.test_class,
            "test_module": self.test_module,
            "rationale": self.rationale,
            "valid": self.valid,
            "compiled_on_base": self.compiled_on_base,
            "failed_on_base": self.failed_on_base,
            "base_status": self.base_status,
            "base_failure_kind": self.base_failure_kind,
            "base_failure_summary": self.base_failure_summary,
            "generation_attempts": self.generation_attempts,
            "token_usage": dict(self.token_usage),
            "latency_seconds": round(self.latency_seconds, 2),
            "sha256": self.sha256,
            "model": self.model,
            "created_at_utc": self.created_at_utc,
            "system_prompt": self.system_prompt,
        }


class SelfTestGenerator:
    """
    Independently generates ONE shared, frozen regression test per task strictly from
    `problem_statement` and public `base_commit` repository APIs.

    Information-boundary guarantees:
    - Never reads `task.test_patch`, `task.patch`, `task.fail_to_pass`, `task.pass_to_pass`,
      `task.eval_script`, `task.hints_text`, or any Stage-1 Condition A/B/C output.
    - Enforces the reproduction gate: a generated test is marked `valid = True` ONLY if it
      compiles cleanly AND fails on unpatched `base_commit`.
    - Caches the frozen test source + provenance metadata under
      `datasets/self_tests/{repo_slug}/{task_id}/` so Conditions A, B, and C share the exact
      same verification gate.
    """

    SCHEMA_VERSION = 1

    SYSTEM_PROMPT = (
        "You are an expert Java software engineer writing a single, minimal, deterministic JUnit regression test "
        "that reproduces the bug described in a GitHub issue report.\n"
        "You have read-only access to the unpatched repository at `base_commit` via:\n"
        "- find_files: Find files matching a glob pattern (e.g. '*JsonReader*Test*.java', 'pom.xml').\n"
        "- list_directory: List directory layout and packages.\n"
        "- search_source_code: Search for classes, methods, or existing tests.\n"
        "- read_source_file: Read source lines from production and existing test files.\n\n"
        "CRITICAL RULES:\n"
        "1. First inspect the relevant public production API AND 1-2 existing neighbor test files in the same "
        "module/package to match the repository's EXACT Java language level, JUnit version (JUnit 4 vs JUnit 5), "
        "imports, base test class (if required), and test directory layout.\n"
        "2. Write a self-contained test class with a UNIQUE name starting with `TestSelfRepro_` "
        "(e.g. `TestSelfRepro_1234` — MUST start with `Test` so Maven, Gradle, and Lucene's `**/Test*.class` "
        "filters all discover it; do NOT overwrite any existing repository file) placed in the appropriate "
        "test source directory and package so it can access public/package-private APIs cleanly.\n"
        "3. The test MUST assert the CORRECT expected behavior described in the issue report — so that:\n"
        "   - It COMPILES cleanly against the unpatched `base_commit`.\n"
        "   - It sets up VALID preconditions (e.g., valid JSON input before reaching `END_DOCUMENT`, properly "
        "initialized objects/builders, non-null inputs unless testing null handling) so it fails on the ACTUAL "
        "reported bug rather than throwing an unintended setup exception such as `EOFException` or `NullPointerException`!\n"
        "   - For Ant / Lombok tasks, compiled project classes are already on `build/` on the test classpath — do NOT "
        "search for or assert that `lombok.jar` exists on `java.class.path`; invoke Lombok APIs directly (or use "
        "existing helper classes in `test/` like `TestClassFileMetaData`, `ClassFileMetaData`, `PostCompiler`, `DirectoryRunner`).\n"
        "   - It FAILS on the unpatched `base_commit` (prefer an assertion failure on the buggy return value/state; "
        "use an unexpected exception failure ONLY if the issue report itself states that an exception is thrown).\n"
        "   - It PASSES once the bug is properly fixed.\n"
        "4. Do NOT over-specify unstated exact error message strings unless the issue explicitly quotes them; "
        "assert exception type / behavioral contract instead.\n"
        "5. Keep the test fast, deterministic (no network, no sleeps, no randomness), and focused on the "
        "core defect described in the issue (including edge cases explicitly mentioned in the issue).\n"
        "6. Do NOT modify production code. Return your final answer as a small metadata JSON block "
        "followed by a raw Java code block (do NOT put Java code inside a JSON string — keep it unescaped "
        "in the ```java block):\n"
        "```json\n"
        "{\n"
        '  "test_rel_path": "module/src/test/java/pkg/TestSelfRepro_1234.java",\n'
        '  "test_class": "pkg.TestSelfRepro_1234",\n'
        '  "test_module": "module_dir_or_empty_string",\n'
        '  "rationale": "Concise description of how this test reproduces the issue and verifies the fix"\n'
        "}\n"
        "```\n"
        "```java\n"
        "package pkg;\n"
        "...\n"
        "```"
    )

    def __init__(
        self,
        model: str = "gpt-oss-120b",
        gateway: Optional[LLMGateway] = None,
        cache_dir: Optional[Path | str] = None,
        swebench_python: Optional[str] = None,
        dataset_name: str = "SWE-bench/SWE-bench_Multilingual",
        docker_platform: str = "linux/amd64",
        refresh: bool = False,
        max_tool_iterations: int = 12,
        max_gen_attempts: int = 2,
    ):
        self.model = model
        self.gateway = gateway or LLMGateway(default_model=model)
        default_dir = Path(__file__).resolve().parent.parent.parent / "datasets" / "self_tests"
        self.cache_dir = Path(cache_dir) if cache_dir else default_dir
        self.swebench_python = swebench_python
        self.dataset_name = dataset_name
        self.docker_platform = docker_platform
        self.refresh = refresh
        self.max_tool_iterations = max(2, max_tool_iterations)
        self.max_gen_attempts = max(1, max_gen_attempts)

    def get_cache_paths(self, task: Task) -> Tuple[Path, Path]:
        repo_slug = (task.repo or "").strip().replace("/", "__") or "unknown_repo"
        task_dir = self.cache_dir / repo_slug / task.instance_id
        return task_dir / "self_test.java", task_dir / "self_test.meta.json"

    def load_cached(self, task: Task) -> Optional[SelfTestSpec]:
        java_path, meta_path = self.get_cache_paths(task)
        if not meta_path.is_file():
            return None
        try:
            meta = json.loads(meta_path.read_text(encoding="utf-8"))
        except Exception:
            return None

        if meta.get("schema_version") != self.SCHEMA_VERSION:
            return None
        if meta.get("task_id") != task.instance_id:
            return None
        if meta.get("base_commit") != task.base_commit:
            return None

        test_code = java_path.read_text(encoding="utf-8") if java_path.is_file() else ""
        expected_sha = hashlib.sha256(test_code.encode("utf-8")).hexdigest() if test_code else ""
        if meta.get("sha256") != expected_sha:
            return None

        return SelfTestSpec(
            schema_version=meta["schema_version"],
            task_id=meta["task_id"],
            repo=meta.get("repo", task.repo),
            base_commit=meta["base_commit"],
            build_system=meta.get("build_system", ""),
            test_rel_path=meta.get("test_rel_path", ""),
            test_class=meta.get("test_class", ""),
            test_code=test_code,
            test_module=meta.get("test_module", ""),
            rationale=meta.get("rationale", ""),
            valid=bool(meta.get("valid", False)),
            compiled_on_base=bool(meta.get("compiled_on_base", False)),
            failed_on_base=bool(meta.get("failed_on_base", False)),
            base_status=meta.get("base_status", ""),
            base_failure_kind=meta.get("base_failure_kind", ""),
            base_failure_summary=meta.get("base_failure_summary", ""),
            generation_attempts=int(meta.get("generation_attempts", 0)),
            token_usage=dict(meta.get("token_usage") or {}),
            latency_seconds=float(meta.get("latency_seconds", 0.0)),
            sha256=expected_sha,
            model=meta.get("model", ""),
            created_at_utc=meta.get("created_at_utc", ""),
            system_prompt=meta.get("system_prompt", ""),
        )

    def save_cached(self, task: Task, spec: SelfTestSpec) -> None:
        java_path, meta_path = self.get_cache_paths(task)
        java_path.parent.mkdir(parents=True, exist_ok=True)
        spec.sha256 = hashlib.sha256(spec.test_code.encode("utf-8")).hexdigest() if spec.test_code else ""
        java_path.write_text(spec.test_code, encoding="utf-8")
        meta_path.write_text(json.dumps(spec.to_meta_dict(), indent=2), encoding="utf-8")

    def generate_or_load(
        self,
        task: Task,
        repo_context: RepoContext,
        exec_fn=None,
    ) -> SelfTestSpec:
        """
        Returns the cached shared frozen self-test for `task`, or generates and validates one
        against unpatched `base_commit` inside Docker.
        """
        if not self.refresh:
            cached = self.load_cached(task)
            if cached is not None:
                status_lbl = "VALID (reproduces bug)" if cached.valid else f"INVALID ({cached.base_status})"
                print(
                    f"  -> [SelfTest] Reusing cached shared test for {task.instance_id}: "
                    f"{cached.test_class} [{status_lbl}]",
                    flush=True,
                )
                return cached

        t0 = time.time()
        total_tokens = {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}
        numeric_suffix = re.sub(r"[^A-Za-z0-9]", "", task.instance_id.split("-")[-1] or "Task")
        suggested_class_name = f"TestSelfRepro_{numeric_suffix}"

        # Strictly zero-oracle user prompt: ONLY repo, base_commit, build metadata, and problem_statement.
        user_prompt = (
            f"### Target Repository: {task.repo}\n"
            f"### Base Commit: {task.base_commit}\n"
            f"### Detected Build System: {repo_context.build_system or 'auto-detect'}\n"
            f"### JDK Version: {repo_context.jdk_version or 'auto-detect'}\n"
            f"### Suggested Unique Test Simple Name: `{suggested_class_name}`\n\n"
            f"### Issue Description:\n{task.problem_statement}\n\n"
            f"Explore the repository source and existing tests using the read-only tools, then write a single "
            f"minimal JUnit regression test (in a new file named `{suggested_class_name}.java` — MUST start with "
            f"`Test` so all build filters discover it) that sets up valid preconditions, compiles cleanly, and "
            f"FAILS on the unpatched `base_commit` because of the exact described bug, while PASSING once fixed.\n"
            f"Output your final answer as the metadata JSON block followed by the raw ```java code block."
        )
        messages: List[Dict[str, Any]] = [
            {"role": "system", "content": self.SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ]

        container_name: Optional[str] = None
        if exec_fn is None:
            image_name = SweBenchRunner.resolve_task_image(
                task.instance_id,
                task_image=task.image,
                dataset_name=self.dataset_name,
                swebench_python=self.swebench_python,
            )
            ok_img, msg_img = SweBenchRunner.ensure_docker_image(image_name, self.docker_platform)
            if not ok_img:
                spec = SelfTestSpec(
                    schema_version=self.SCHEMA_VERSION,
                    task_id=task.instance_id,
                    repo=task.repo,
                    base_commit=task.base_commit,
                    build_system=repo_context.build_system,
                    test_rel_path="",
                    test_class="",
                    test_code="",
                    valid=False,
                    base_status="infra_error",
                    base_failure_summary=f"Docker image pull failed: {msg_img}",
                    generation_attempts=0,
                    token_usage=total_tokens,
                    latency_seconds=time.time() - t0,
                    model=self.model,
                    created_at_utc=datetime.now(timezone.utc).isoformat(),
                    system_prompt=self.SYSTEM_PROMPT,
                )
                self.save_cached(task, spec)
                return spec
            container_name = f"llm_aug.selftest.{task.instance_id.lower()}.{int(time.time())}"
            ok_c, msg_c = SweBenchRunner.start_container(
                image_name=image_name,
                container_name=container_name,
                docker_platform=self.docker_platform,
            )
            if not ok_c:
                spec = SelfTestSpec(
                    schema_version=self.SCHEMA_VERSION,
                    task_id=task.instance_id,
                    repo=task.repo,
                    base_commit=task.base_commit,
                    build_system=repo_context.build_system,
                    test_rel_path="",
                    test_class="",
                    test_code="",
                    valid=False,
                    base_status="infra_error",
                    base_failure_summary=f"Failed to start self-test container: {msg_c}",
                    generation_attempts=0,
                    token_usage=total_tokens,
                    latency_seconds=time.time() - t0,
                    model=self.model,
                    created_at_utc=datetime.now(timezone.utc).isoformat(),
                    system_prompt=self.SYSTEM_PROMPT,
                )
                self.save_cached(task, spec)
                return spec

        last_spec: Optional[SelfTestSpec] = None
        last_exec: Optional[SelfTestExecutionResult] = None
        gen_attempts = 0
        try:
            for attempt in range(1, self.max_gen_attempts + 1):
                gen_attempts = attempt
                print(
                    f"  -> [SelfTest] Generating shared regression test for {task.instance_id} "
                    f"(attempt {attempt}/{self.max_gen_attempts})...",
                    flush=True,
                )
                raw_text = self._run_tool_loop(
                    messages=messages,
                    repo_path=repo_context.repo_path,
                    total_tokens=total_tokens,
                    max_iters=self.max_tool_iterations if attempt == 1 else 6,
                )
                parsed, err = self._parse_and_validate_spec(
                    raw_text=raw_text,
                    repo_path=repo_context.repo_path,
                    suggested_class_name=suggested_class_name,
                )
                if parsed is None:
                    snippet = (raw_text or "")[:300].replace("\n", "\\n")
                    last_exec = SelfTestExecutionResult(
                        status="compile_error",
                        failure_summary=f"Invalid self-test spec: {err} (raw_preview={snippet})",
                    )
                    if attempt < self.max_gen_attempts:
                        messages.append({
                            "role": "user",
                            "content": (
                                f"Your test specification could not be parsed: {err}\n"
                                "Return a small metadata ```json block (`test_rel_path`, `test_class`, "
                                "`test_module`, `rationale`) followed by a raw unescaped ```java code block "
                                "containing the complete compilable test class."
                            ),
                        })
                    continue

                test_rel_path, test_class, test_module, rationale, test_code = parsed
                if exec_fn is not None:
                    exec_res = exec_fn(test_rel_path, test_class, test_module, test_code)
                else:
                    assert container_name is not None
                    exec_res = self.run_self_test_in_container(
                        container_name=container_name,
                        base_commit=task.base_commit,
                        test_rel_path=test_rel_path,
                        test_class=test_class,
                        test_code=test_code,
                        test_module=test_module,
                        build_system=repo_context.build_system,
                        model_patch=None,
                    )
                last_exec = exec_res
                print(
                    f"  -> [SelfTest] Unpatched base_commit check ({test_class}): "
                    f"status={exec_res.status}, compiled={exec_res.compiled}, "
                    f"tests_run={exec_res.tests_run}, failed={exec_res.failed}",
                    flush=True,
                )

                # Valid reproduction test: compiled cleanly AND failed on unpatched base_commit.
                # Guard against accidental setup exceptions or environment-setup assertions
                # (e.g. EOFException on empty input, or "Lombok jar not found on classpath").
                failure_kind = self._classify_failure_kind(exec_res)
                is_env_setup_assert = (
                    exec_res.compiled
                    and exec_res.failed
                    and exec_res.status == "failed"
                    and self._is_env_setup_assertion(exec_res.failure_summary)
                )
                is_setup_exception = (
                    exec_res.compiled
                    and exec_res.failed
                    and exec_res.status == "failed"
                    and failure_kind == "exception"
                    and not self._issue_mentions_exception(task.problem_statement, exec_res.failure_summary)
                )
                is_valid = (
                    exec_res.compiled
                    and exec_res.failed
                    and exec_res.status == "failed"
                    and not is_setup_exception
                    and not is_env_setup_assert
                )
                last_spec = SelfTestSpec(
                    schema_version=self.SCHEMA_VERSION,
                    task_id=task.instance_id,
                    repo=task.repo,
                    base_commit=task.base_commit,
                    build_system=repo_context.build_system,
                    test_rel_path=test_rel_path,
                    test_class=test_class,
                    test_code=test_code,
                    test_module=test_module,
                    rationale=rationale,
                    valid=is_valid,
                    compiled_on_base=exec_res.compiled,
                    failed_on_base=exec_res.failed,
                    base_status="setup_exception" if (is_setup_exception or is_env_setup_assert) else exec_res.status,
                    base_failure_kind=failure_kind,
                    base_failure_summary=exec_res.failure_summary,
                    generation_attempts=attempt,
                    token_usage=dict(total_tokens),
                    latency_seconds=time.time() - t0,
                    model=self.model,
                    created_at_utc=datetime.now(timezone.utc).isoformat(),
                    system_prompt=self.SYSTEM_PROMPT,
                )
                if is_valid:
                    break

                if attempt < self.max_gen_attempts:
                    if is_env_setup_assert:
                        reason_msg = (
                            "Your test failed with a test-environment/classpath setup assertion rather than "
                            "exercising the reported bug.\n"
                            f"Failure output:\n```text\n{exec_res.failure_summary}\n```\n"
                            "Do NOT look for `lombok.jar` or external jars on `java.class.path`; compiled classes "
                            "are already on the classpath (under `build/` for Ant/Lombok). Invoke the repository "
                            "API or existing test helpers directly and assert the buggy behavior from the issue."
                        )
                    elif is_setup_exception:
                        reason_msg = (
                            "Your test compiled and failed on unpatched `base_commit`, BUT it failed with an "
                            "unexpected runtime exception rather than an assertion failure on the bug behavior "
                            "(and the Issue Description does not report that exception).\n"
                            f"Failure output:\n```text\n{exec_res.failure_summary}\n```\n"
                            "Check your test preconditions (e.g., pass valid non-empty input or properly initialized "
                            "objects) so the test reaches the buggy code path and fails with an assertion on the "
                            "wrong return value/state described in the issue (while passing cleanly on a clean fix "
                            "with no workaround hacks)."
                        )
                    elif exec_res.status == "passed":
                        reason_msg = (
                            "Your test COMPILED and PASSED on the UNPATCHED `base_commit`, so it did NOT "
                            "reproduce the bug! Revise the test input/scenario/assertions so that it strictly "
                            "reproduces the defect described in the Issue Description and FAILS on unpatched code "
                            "(while passing once fixed)."
                        )
                    elif exec_res.status == "compile_error":
                        reason_msg = (
                            "Your test FAILED TO COMPILE against the unpatched `base_commit`.\n"
                            f"Compiler output:\n```text\n{exec_res.failure_summary}\n```\n"
                            "Fix the imports, API signatures, Java language level, or test path and return the "
                            "metadata ```json block followed by the complete updated raw ```java code block."
                        )
                    else:
                        reason_msg = (
                            f"Running your test on unpatched `base_commit` did not cleanly execute a test "
                            f"(status: `{exec_res.status}`).\n"
                            f"Runner output:\n```text\n{exec_res.failure_summary}\n```\n"
                            "Fix the test directory path, package/class name, JUnit annotations/base class, "
                            "or runner configuration and return the metadata ```json block followed by the "
                            "complete updated raw ```java code block."
                        )
                    messages.append({"role": "user", "content": reason_msg})
        finally:
            SweBenchRunner.stop_container(container_name)

        if last_spec is None:
            last_spec = SelfTestSpec(
                schema_version=self.SCHEMA_VERSION,
                task_id=task.instance_id,
                repo=task.repo,
                base_commit=task.base_commit,
                build_system=repo_context.build_system,
                test_rel_path="",
                test_class="",
                test_code="",
                valid=False,
                compiled_on_base=False,
                failed_on_base=False,
                base_status=last_exec.status if last_exec else "infra_error",
                base_failure_summary=last_exec.failure_summary if last_exec else "No valid test produced",
                generation_attempts=gen_attempts,
                token_usage=dict(total_tokens),
                latency_seconds=time.time() - t0,
                model=self.model,
                created_at_utc=datetime.now(timezone.utc).isoformat(),
                system_prompt=self.SYSTEM_PROMPT,
            )
        else:
            last_spec.generation_attempts = gen_attempts
            last_spec.token_usage = dict(total_tokens)
            last_spec.latency_seconds = time.time() - t0

        self.save_cached(task, last_spec)
        return last_spec

    def _run_tool_loop(
        self,
        messages: List[Dict[str, Any]],
        repo_path: Path,
        total_tokens: Dict[str, int],
        max_iters: int,
    ) -> str:
        final_content = ""
        for _ in range(max_iters):
            resp = self.gateway.chat_completion(
                messages=messages,
                tools=SOURCE_TOOLS,
                model=self.model,
            )
            for k, v in resp.usage.items():
                total_tokens[k] = total_tokens.get(k, 0) + v

            if resp.tool_calls:
                messages.append({
                    "role": "assistant",
                    "content": resp.content or "",
                    "tool_calls": [
                        {
                            "id": tc.id,
                            "type": "function",
                            "function": {
                                "name": tc.name,
                                "arguments": json.dumps(tc.arguments),
                            },
                        }
                        for tc in resp.tool_calls
                    ],
                })
                for tc in resp.tool_calls:
                    result = SourceToolsExecutor.execute(tc.name, tc.arguments, repo_path)
                    messages.append({
                        "role": "tool",
                        "tool_call_id": tc.id,
                        "name": tc.name,
                        "content": result,
                    })
            else:
                final_content = resp.content or ""
                messages.append({"role": "assistant", "content": final_content})
                break

        if not final_content:
            messages.append({
                "role": "user",
                "content": (
                    "Stop exploring and output your final JUnit regression test RIGHT NOW as a small metadata "
                    "```json block (`test_rel_path`, `test_class`, `test_module`, `rationale`) followed by a "
                    "raw unescaped ```java code block containing the complete compilable test class."
                ),
            })
            synth = self.gateway.chat_completion(messages=messages, tools=None, model=self.model)
            for k, v in synth.usage.items():
                total_tokens[k] = total_tokens.get(k, 0) + v
            final_content = synth.content or ""
            messages.append({"role": "assistant", "content": final_content})

        return final_content

    @classmethod
    def _parse_and_validate_spec(
        cls,
        raw_text: str,
        repo_path: Path,
        suggested_class_name: str,
    ) -> Tuple[Optional[Tuple[str, str, str, str, str]], str]:
        if not raw_text or not raw_text.strip():
            return None, "Empty model response"

        # Preferred format: small metadata ```json block + raw unescaped ```java block.
        # Backward compatible with legacy single ```json block containing `test_code`.
        json_blocks = re.findall(r"```(?:json)?\s*(\{.*?\})\s*```", raw_text, re.DOTALL)
        java_blocks = re.findall(r"```java\s*\n(.*?)```", raw_text, re.DOTALL | re.IGNORECASE)
        candidates = list(reversed(json_blocks))
        if not candidates and "{" in raw_text and "}" in raw_text:
            candidates = [raw_text[raw_text.find("{") : raw_text.rfind("}") + 1]]

        parsed_obj: Optional[Dict[str, Any]] = None
        for cand in candidates:
            for attempt in (cand, re.sub(r",\s*([}\]])", r"\1", cand)):
                try:
                    obj = json.loads(attempt, strict=False)
                    if isinstance(obj, dict) and (obj.get("test_code") or obj.get("test_rel_path") or obj.get("test_class")):
                        parsed_obj = obj
                        break
                except Exception:
                    continue
            if parsed_obj is not None:
                break

        raw_java_code = java_blocks[-1].strip() if java_blocks else ""
        if parsed_obj is None and not raw_java_code:
            return None, "No JSON metadata or ```java code block found"

        if parsed_obj is None:
            parsed_obj = {}

        test_code = raw_java_code or str(parsed_obj.get("test_code", "")).strip()
        if not test_code:
            return None, "`test_code` / ```java block is empty"
        if "class " not in test_code:
            return None, "`test_code` does not declare a Java class"

        raw_rel_path = str(parsed_obj.get("test_rel_path", "")).strip().replace("\\", "/")
        if raw_rel_path.startswith("/") or ".." in Path(raw_rel_path).parts:
            return None, f"Unsafe test_rel_path '{raw_rel_path}'"
        test_rel_path = raw_rel_path
        while test_rel_path.startswith("./"):
            test_rel_path = test_rel_path[2:]
        test_class = str(parsed_obj.get("test_class", "")).strip()
        test_module = str(parsed_obj.get("test_module", "")).strip().strip("/").replace("\\", "/")
        rationale = str(parsed_obj.get("rationale", "")).strip()

        # Infer package and public class name from Java source to prevent subtle mismatches
        pkg_m = re.search(r"^\s*package\s+([A-Za-z_][A-Za-z0-9_.]*)\s*;", test_code, re.MULTILINE)
        cls_m = re.search(r"\bpublic\s+(?:final\s+)?class\s+([A-Za-z_][A-Za-z0-9_$]*)", test_code)
        if not cls_m:
            cls_m = re.search(r"\bclass\s+([A-Za-z_][A-Za-z0-9_$]*)", test_code)
        if cls_m:
            simple_name = cls_m.group(1)
            pkg = pkg_m.group(1) if pkg_m else ""
            derived_fqcn = f"{pkg}.{simple_name}" if pkg else simple_name
            if not test_class or not test_class.endswith(simple_name):
                test_class = derived_fqcn
        else:
            return None, "Could not identify Java class name inside `test_code`"

        if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_.$]*", test_class):
            return None, f"Invalid Java test_class '{test_class}'"

        if not test_rel_path:
            pkg_path = test_class.replace(".", "/")
            pkg_dir = pkg_path.rsplit("/", 1)[0] if "/" in pkg_path else ""
            resolved_dir = None
            if repo_path and pkg_dir:
                # Repo-agnostic fallback: match the EXACT package directory (not sub-packages)
                # inside real test source trees (skipping fixture/resource/extras directories).
                matches: List[Tuple[int, str]] = []
                seen_dirs = set()
                for cand in repo_path.rglob("*.java"):
                    if any(part in {".git", "target", "build", "node_modules", "test_sourcecode", "resource", "resources", "fixtures"} for part in cand.parts):
                        continue
                    rel_parent = cand.parent.relative_to(repo_path).as_posix()
                    if rel_parent in seen_dirs:
                        continue
                    parent_parts = set(rel_parent.split("/"))
                    if "test" not in parent_parts and "tests" not in parent_parts:
                        continue
                    if rel_parent == pkg_dir or rel_parent.endswith(f"/{pkg_dir}"):
                        seen_dirs.add(rel_parent)
                        # Prefer standard src/test/java and core/main modules ahead of extras/plugins
                        priority = (
                            0 if ("src/test/java" in rel_parent or "src/test" in rel_parent) else 1,
                            1 if rel_parent.startswith(("extras/", "examples/", "benchmark/")) else 0,
                            0 if "/core/" in f"/{rel_parent}/" else 1,
                            len(rel_parent),
                        )
                        matches.append((priority, rel_parent))
                if matches:
                    matches.sort()
                    resolved_dir = matches[0][1]
            if resolved_dir:
                test_rel_path = f"{resolved_dir}/{simple_name}.java"
            else:
                test_rel_path = f"src/test/java/{pkg_path}.java"

        # Path traversal & safety guards
        if (
            test_rel_path.startswith("/")
            or ".." in Path(test_rel_path).parts
            or not test_rel_path.endswith(".java")
        ):
            return None, f"Unsafe or non-Java test_rel_path '{test_rel_path}'"
        if "/src/main/" in f"/{test_rel_path}" or test_rel_path.startswith("src/main/"):
            return None, f"test_rel_path must not target production sources: '{test_rel_path}'"
        if Path(test_rel_path).stem != simple_name:
            test_rel_path = str(Path(test_rel_path).with_name(f"{simple_name}.java")).replace("\\", "/")

        # Refuse to overwrite an existing repository file (check original path before auto-prefixing too)
        if repo_path and (repo_path / test_rel_path).exists():
            return None, (
                f"test_rel_path '{test_rel_path}' collides with an existing repository file; "
                f"use a unique name such as '{suggested_class_name}.java'"
            )

        # Enforce leading `Test` prefix so Lucene (`**/Test*.class`), Gradle, and Maven Surefire all discover it.
        if not simple_name.startswith("Test"):
            new_simple = f"Test{simple_name}"
            test_code = re.sub(
                rf"\b(class\s+){re.escape(simple_name)}\b",
                rf"\g<1>{new_simple}",
                test_code,
                count=1,
            )
            test_code = re.sub(
                rf"\b{re.escape(simple_name)}(\s*(?:\(|\.class\b))",
                rf"{new_simple}\1",
                test_code,
            )
            simple_name = new_simple
            pkg = pkg_m.group(1) if pkg_m else ""
            test_class = f"{pkg}.{simple_name}" if pkg else simple_name
            test_rel_path = str(Path(test_rel_path).with_name(f"{simple_name}.java")).replace("\\", "/")

        # Refuse to overwrite an existing repository file at the prefixed path either
        if repo_path and (repo_path / test_rel_path).exists():
            return None, (
                f"test_rel_path '{test_rel_path}' collides with an existing repository file; "
                f"use a unique name such as '{suggested_class_name}.java'"
            )

        return (test_rel_path, test_class, test_module, rationale, test_code + "\n"), ""

    @classmethod
    def run_self_test_in_container(
        cls,
        container_name: str,
        base_commit: str,
        test_rel_path: str,
        test_class: str,
        test_code: str,
        test_module: str = "",
        build_system: str = "",
        model_patch: Optional[str] = None,
        timeout: int = 300,
    ) -> SelfTestExecutionResult:
        """
        Compiles and executes a frozen JUnit test inside `container_name`.
        - When `model_patch is None`: runs against clean unpatched `base_commit`.
        - When `model_patch` is provided: assumes `model_patch` is already applied and compiled
          in `/testbed` (e.g., right after `PatchSynthesizer._run_container_compile_check` passed),
          runs the test, and always deletes the temporary test file inside the container.
        """
        t0 = time.time()
        with tempfile.NamedTemporaryFile("w", suffix=".java", delete=False, encoding="utf-8") as tf:
            tf.write(test_code)
            test_tmp = Path(tf.name)
        try:
            subprocess.run(
                ["docker", "cp", str(test_tmp), f"{container_name}:/tmp/_selftest_input.java"],
                check=True,
                capture_output=True,
            )
        finally:
            test_tmp.unlink(missing_ok=True)

        simple_name = test_class.rsplit(".", 1)[-1]
        pkg_rel = test_class.replace(".", "/") + ".java"
        q_rel = shlex.quote(test_rel_path)
        q_cls = shlex.quote(test_class)
        q_simple = shlex.quote(simple_name)
        q_mod = shlex.quote(test_module)
        q_pkg_rel = shlex.quote(pkg_rel)
        q_build = shlex.quote((build_system or "").lower())
        prep_unpatched = "1" if model_patch is None else "0"

        script = (
            "set +e\n"
            "cd /testbed\n"
            f"TEST_REL={q_rel}\n"
            f"TEST_CLS={q_cls}\n"
            f"TEST_SIMPLE={q_simple}\n"
            f"TEST_MOD={q_mod}\n"
            f"PKG_REL={q_pkg_rel}\n"
            f"BUILD_SYS={q_build}\n"
            f"PREP_UNPATCHED={prep_unpatched}\n"
            "cleanup() {\n"
            "  rm -f \"/testbed/$TEST_REL\" /tmp/_selftest_input.java\n"
            "  rm -rf /tmp/_selftest_src /tmp/_selftest_classes\n"
            "  if [ -n \"${TEST_CLASS_GLOB:-}\" ]; then rm -f $TEST_CLASS_GLOB 2>/dev/null || true; fi\n"
            "}\n"
            "trap cleanup EXIT\n"
            "if [ \"$PREP_UNPATCHED\" = \"1\" ]; then\n"
            "  if [ ! -f /tmp/_container_env_saved ]; then\n"
            f"    if [ \"$(git rev-parse HEAD 2>/dev/null || true)\" = \"{base_commit}\" ]; then\n"
            "      git diff > /tmp/_container_env.patch 2>/dev/null || rm -f /tmp/_container_env.patch\n"
            "    fi\n"
            "    touch /tmp/_container_env_saved\n"
            "  fi\n"
            f"  git checkout -f {base_commit} >/dev/null 2>&1\n"
            "  git clean -fd >/dev/null 2>&1 || true\n"
            "  if [ -s /tmp/_container_env.patch ]; then\n"
            "    git apply /tmp/_container_env.patch >/dev/null 2>&1 || true\n"
            "  fi\n"
            "fi\n"
            "is_ant=0\n"
            "if [ \"$BUILD_SYS\" = \"ant\" ] || { [ -f build.xml ] && [ ! -f pom.xml ] && [ ! -f gradlew ] && [ ! -f mvnw ]; }; then\n"
            "  is_ant=1\n"
            "fi\n"
            "if [ \"$is_ant\" = \"1\" ]; then\n"
            "  rm -rf /tmp/_selftest_src /tmp/_selftest_classes\n"
            "  mkdir -p \"/tmp/_selftest_src/$(dirname \"$PKG_REL\")\" /tmp/_selftest_classes\n"
            "  cp /tmp/_selftest_input.java \"/tmp/_selftest_src/$PKG_REL\"\n"
            "  CP=\"\"\n"
            "  for d in build/lombok-transplants build/lombok-utils build/lombok-utils6 build/lombok-main build/lombok-main8 build/lombok-deps build/lombok-version build/stubs build/tests build/teststubs build/ant build/classes; do\n"
            "    [ -d \"$d\" ] && CP=\"${CP:+$CP:}$d\"\n"
            "  done\n"
            "  for j in lib/test/*.jar lib/stripe/*.jar; do\n"
            "    [ -f \"$j\" ] && CP=\"${CP:+$CP:}$j\"\n"
            "  done\n"
            "  for j in lib/build/junit*.jar lib/build/*hamcrest*.jar; do\n"
            "    [ -f \"$j\" ] && CP=\"${CP:+$CP:}$j\"\n"
            "  done\n"
            "  echo '=== SELFTEST_PHASE=compile ==='\n"
            "  javac -proc:none -encoding UTF-8 -d /tmp/_selftest_classes -cp \"$CP\" \"/tmp/_selftest_src/$PKG_REL\" > /tmp/_st_compile.log 2>&1\n"
            "  CRC=$?\n"
            "  cat /tmp/_st_compile.log\n"
            "  if [ $CRC -ne 0 ]; then\n"
            "    echo \"=== SELFTEST_COMPILE_RC=$CRC ===\"\n"
            "    exit $CRC\n"
            "  fi\n"
            "  echo '=== SELFTEST_COMPILE_RC=0 ==='\n"
            "  echo '=== SELFTEST_PHASE=run ==='\n"
            "  timeout 180 java -cp \"/tmp/_selftest_classes:$CP\" org.junit.runner.JUnitCore \"$TEST_CLS\" > /tmp/_st_run.log 2>&1\n"
            "  RRC=$?\n"
            "  cat /tmp/_st_run.log\n"
            "  echo \"=== SELFTEST_RUN_RC=$RRC ===\"\n"
            "  exit $RRC\n"
            "fi\n"
            "mkdir -p \"$(dirname \"/testbed/$TEST_REL\")\"\n"
            "cp /tmp/_selftest_input.java \"/testbed/$TEST_REL\"\n"
            "if [ -f mvnw ] || [ -f pom.xml ]; then\n"
            "  MOD=\"$TEST_MOD\"\n"
            "  if [ -z \"$MOD\" ]; then\n"
            "    d=\"$(dirname \"$TEST_REL\")\"\n"
            "    while [ \"$d\" != \".\" ] && [ \"$d\" != \"/\" ]; do\n"
            "      if [ -f \"$d/pom.xml\" ]; then MOD=\"$d\"; break; fi\n"
            "      d=\"$(dirname \"$d\")\"\n"
            "    done\n"
            "  fi\n"
            "  if [ -n \"$MOD\" ] && [ -f \"$MOD/target/test-classes\" ]; then :; fi\n"
            "  TEST_CLASS_GLOB=\"${MOD:+$MOD/}target/test-classes/$(dirname \"$PKG_REL\")/${TEST_SIMPLE}*.class\"\n"
            "  PL_FLAG=\"${MOD:+-pl $MOD}\"\n"
            "  SKIP_FLAGS=\"-Dcheckstyle.skip=true -Dspotless.check.skip=true -Dforbiddenapis.skip=true -Drat.skip=true -Denforcer.skip=true -Dlicense.skipCheckLicense=true -Dspotbugs.skip=true -Dpmd.skip=true -Danimal.sniffer.skip=true\"\n"
            "  run_mvn() {\n"
            "    local mode=\"$1\"; shift\n"
            "    if [ -f mvnw ]; then\n"
            "      chmod +x mvnw\n"
            "      ./mvnw $mode -B $PL_FLAG $SKIP_FLAGS \"$@\"\n"
            "    elif command -v mvnd >/dev/null 2>&1; then\n"
            "      mvnd $mode -B -T 1C $PL_FLAG $SKIP_FLAGS \"$@\"\n"
            "    else\n"
            "      mvn $mode -B $PL_FLAG $SKIP_FLAGS \"$@\"\n"
            "    fi\n"
            "  }\n"
            "  echo '=== SELFTEST_PHASE=compile ==='\n"
            "  MVN_MODE=\"-o\"\n"
            "  run_mvn \"-o\" test-compile > /tmp/_st_compile.log 2>&1\n"
            "  CRC=$?\n"
            "  if [ $CRC -ne 0 ] && grep -qiE \"Missing:|required artifact is missing|offline|not been downloaded|Could not find artifact|Could not resolve\" /tmp/_st_compile.log; then\n"
            "    MVN_MODE=\"\"\n"
            "    run_mvn \"\" test-compile > /tmp/_st_compile.log 2>&1\n"
            "    CRC=$?\n"
            "  fi\n"
            "  cat /tmp/_st_compile.log\n"
            "  if [ $CRC -ne 0 ]; then\n"
            "    echo \"=== SELFTEST_COMPILE_RC=$CRC ===\"\n"
            "    exit $CRC\n"
            "  fi\n"
            "  echo '=== SELFTEST_COMPILE_RC=0 ==='\n"
            "  echo '=== SELFTEST_PHASE=run ==='\n"
            "  if [ -f mvnw ]; then\n"
            "    timeout 180 ./mvnw $MVN_MODE -B $PL_FLAG $SKIP_FLAGS test -Dtest=\"$TEST_CLS\" -DfailIfNoTests=true > /tmp/_st_run.log 2>&1\n"
            "  elif command -v mvnd >/dev/null 2>&1; then\n"
            "    timeout 180 mvnd $MVN_MODE -B -T 1C $PL_FLAG $SKIP_FLAGS test -Dtest=\"$TEST_CLS\" -DfailIfNoTests=true > /tmp/_st_run.log 2>&1\n"
            "  else\n"
            "    timeout 180 mvn $MVN_MODE -B $PL_FLAG $SKIP_FLAGS test -Dtest=\"$TEST_CLS\" -DfailIfNoTests=true > /tmp/_st_run.log 2>&1\n"
            "  fi\n"
            "  RRC=$?\n"
            "  if [ $RRC -ne 0 ] && [ \"$MVN_MODE\" = \"-o\" ] && grep -qiE \"Missing:|required artifact is missing|offline|not been downloaded|Could not find artifact|Could not resolve|SurefireBooterForkException|org\\.apache\\.maven\\.surefire\" /tmp/_st_run.log; then\n"
            "    if [ -f mvnw ]; then\n"
            "      timeout 180 ./mvnw -B $PL_FLAG $SKIP_FLAGS test -Dtest=\"$TEST_CLS\" -DfailIfNoTests=true > /tmp/_st_run.log 2>&1\n"
            "    elif command -v mvnd >/dev/null 2>&1; then\n"
            "      timeout 180 mvnd -B -T 1C $PL_FLAG $SKIP_FLAGS test -Dtest=\"$TEST_CLS\" -DfailIfNoTests=true > /tmp/_st_run.log 2>&1\n"
            "    else\n"
            "      timeout 180 mvn -B $PL_FLAG $SKIP_FLAGS test -Dtest=\"$TEST_CLS\" -DfailIfNoTests=true > /tmp/_st_run.log 2>&1\n"
            "    fi\n"
            "    RRC=$?\n"
            "  fi\n"
            "  cat /tmp/_st_run.log\n"
            "  echo \"=== SELFTEST_RUN_RC=$RRC ===\"\n"
            "  exit $RRC\n"
            "fi\n"
            "if [ -f gradlew ]; then\n"
            "  chmod +x gradlew\n"
            "  SUBDIR=\"$TEST_MOD\"\n"
            "  if [ -z \"$SUBDIR\" ]; then\n"
            "    d=\"$(dirname \"$TEST_REL\")\"\n"
            "    while [ \"$d\" != \".\" ] && [ \"$d\" != \"/\" ]; do\n"
            "      if [ -f \"$d/build.gradle\" ] || [ -f \"$d/build.gradle.kts\" ]; then SUBDIR=\"$d\"; break; fi\n"
            "      d=\"$(dirname \"$d\")\"\n"
            "    done\n"
            "  fi\n"
            "  SUBPROJ=\"\"\n"
            "  [ -n \"$SUBDIR\" ] && SUBPROJ=\":${SUBDIR//\\//:}\"\n"
            "  echo '=== SELFTEST_PHASE=compile ==='\n"
            "  GRADLE_OFF=\"--offline\"\n"
            "  timeout 240 ./gradlew \"${SUBPROJ}:compileTestJava\" --no-daemon --no-watch-fs --offline > /tmp/_st_compile.log 2>&1\n"
            "  CRC=$?\n"
            "  if [ $CRC -ne 0 ] && grep -qiE \"offline|Could not resolve|cached version|not available\" /tmp/_st_compile.log; then\n"
            "    GRADLE_OFF=\"\"\n"
            "    timeout 240 ./gradlew \"${SUBPROJ}:compileTestJava\" --no-daemon --no-watch-fs > /tmp/_st_compile.log 2>&1\n"
            "    CRC=$?\n"
            "  fi\n"
            "  cat /tmp/_st_compile.log\n"
            "  if [ $CRC -ne 0 ]; then\n"
            "    echo \"=== SELFTEST_COMPILE_RC=$CRC ===\"\n"
            "    exit $CRC\n"
            "  fi\n"
            "  echo '=== SELFTEST_COMPILE_RC=0 ==='\n"
            "  echo '=== SELFTEST_PHASE=run ==='\n"
            "  timeout 180 ./gradlew \"${SUBPROJ}:test\" --no-daemon --no-watch-fs $GRADLE_OFF --tests \"$TEST_CLS\" > /tmp/_st_run.log 2>&1\n"
            "  RRC=$?\n"
            "  if [ $RRC -ne 0 ] && [ -n \"$GRADLE_OFF\" ] && grep -qiE \"offline|Could not resolve|cached version|not available\" /tmp/_st_run.log; then\n"
            "    timeout 180 ./gradlew \"${SUBPROJ}:test\" --no-daemon --no-watch-fs --tests \"$TEST_CLS\" > /tmp/_st_run.log 2>&1\n"
            "    RRC=$?\n"
            "  fi\n"
            "  cat /tmp/_st_run.log\n"
            "  echo \"=== SELFTEST_RUN_RC=$RRC ===\"\n"
            "  exit $RRC\n"
            "fi\n"
            "echo 'No supported build system found for self-test'\n"
            "exit 2\n"
        )

        try:
            res = subprocess.run(
                ["docker", "exec", container_name, "bash", "-lc", script],
                capture_output=True,
                text=True,
                timeout=timeout,
            )
            combined = (res.stdout or "") + "\n" + (res.stderr or "")
            return cls.classify_self_test_output(combined, res.returncode, time.time() - t0)
        except subprocess.TimeoutExpired:
            return SelfTestExecutionResult(
                status="infra_error",
                failure_summary=f"Self-test timed out after {timeout}s",
                exit_code=124,
                duration_seconds=time.time() - t0,
            )

    @classmethod
    def classify_self_test_output(
        cls,
        combined_output: str,
        exit_code: int,
        duration_seconds: float = 0.0,
    ) -> SelfTestExecutionResult:
        """
        Deterministically classifies Docker self-test output across JUnitCore (Ant),
        Maven Surefire, and Gradle Test into `passed`, `failed`, `compile_error`, or `infra_error`.
        """
        compile_rc_m = re.search(r"=== SELFTEST_COMPILE_RC=(\d+) ===", combined_output)
        run_rc_m = re.search(r"=== SELFTEST_RUN_RC=(\d+) ===", combined_output)
        compile_rc = int(compile_rc_m.group(1)) if compile_rc_m else None
        run_rc = int(run_rc_m.group(1)) if run_rc_m else None

        run_section = combined_output
        if "=== SELFTEST_PHASE=run ===" in combined_output:
            run_section = combined_output.split("=== SELFTEST_PHASE=run ===", 1)[1]
        compile_section = combined_output
        if "=== SELFTEST_PHASE=compile ===" in combined_output:
            compile_section = combined_output.split("=== SELFTEST_PHASE=compile ===", 1)[1]
            if "=== SELFTEST_COMPILE_RC=" in compile_section:
                compile_section = compile_section.split("=== SELFTEST_COMPILE_RC=", 1)[0]

        if compile_rc is not None and compile_rc != 0:
            summary = cls._extract_concise_lines(compile_section, limit=40)
            return SelfTestExecutionResult(
                status="compile_error",
                compiled=False,
                failure_summary=summary,
                raw_log_tail=summary,
                exit_code=compile_rc,
                duration_seconds=duration_seconds,
            )

        if compile_rc is None and "=== SELFTEST_PHASE=run ===" not in combined_output:
            summary = cls._extract_concise_lines(combined_output, limit=40)
            return SelfTestExecutionResult(
                status="infra_error",
                compiled=False,
                failure_summary=summary,
                raw_log_tail=summary,
                exit_code=exit_code,
                duration_seconds=duration_seconds,
            )

        # Compiled cleanly; inspect test execution section
        effective_rc = run_rc if run_rc is not None else exit_code
        summary = cls._extract_concise_lines(run_section, limit=45)

        if "No tests found for given includes" in run_section or "No tests were executed" in run_section:
            return SelfTestExecutionResult(
                status="infra_error",
                compiled=True,
                failure_summary=summary,
                raw_log_tail=summary,
                exit_code=effective_rc,
                duration_seconds=duration_seconds,
            )
        if "Could not find class:" in run_section or "ClassNotFoundException:" in run_section and "Tests run:" not in run_section:
            return SelfTestExecutionResult(
                status="infra_error",
                compiled=True,
                failure_summary=summary,
                raw_log_tail=summary,
                exit_code=effective_rc,
                duration_seconds=duration_seconds,
            )

        # Parse test counts across Maven Surefire, JUnitCore, and Gradle
        tests_run = 0
        failures = 0
        errors = 0

        # Maven Surefire summary (prefer final summary line)
        mvn_matches = re.findall(r"Tests run:\s*(\d+),\s*Failures:\s*(\d+),\s*Errors:\s*(\d+)", run_section)
        if mvn_matches:
            t_s, f_s, e_s = mvn_matches[-1]
            tests_run, failures, errors = int(t_s), int(f_s), int(e_s)
        else:
            # JUnitCore OK (N tests) or FAILURES!!! Tests run: X,  Failures: Y
            jc_ok = re.search(r"OK\s*\((\d+)\s+tests?\)", run_section)
            jc_fail = re.search(r"Tests run:\s*(\d+),\s*Failures:\s*(\d+)", run_section)
            gradle_summary = re.search(r"(\d+)\s+tests?\s+completed(?:,\s*(\d+)\s+failed)?", run_section)
            if jc_ok:
                tests_run = int(jc_ok.group(1))
            elif jc_fail:
                tests_run = int(jc_fail.group(1))
                failures = int(jc_fail.group(2))
            elif gradle_summary:
                tests_run = int(gradle_summary.group(1))
                failures = int(gradle_summary.group(2) or 0)

        has_failure_marker = bool(
            failures > 0
            or errors > 0
            or "FAILURES!!!" in run_section
            or "<<< FAILURE!" in run_section
            or "<<< ERROR!" in run_section
            or re.search(r">\s+\S+\s+FAILED\b", run_section)
        )

        if effective_rc == 0 and not has_failure_marker:
            # Gradle does not always print "N tests completed" on success; BUILD SUCCESSFUL with rc=0
            # and no "No tests found" confirms tests passed.
            if tests_run > 0 or "BUILD SUCCESSFUL" in run_section or "OK (" in run_section:
                return SelfTestExecutionResult(
                    status="passed",
                    compiled=True,
                    passed=True,
                    failed=False,
                    tests_run=max(tests_run, 1 if "BUILD SUCCESSFUL" in run_section else 0),
                    failure_summary="",
                    raw_log_tail=summary,
                    exit_code=0,
                    duration_seconds=duration_seconds,
                )

        if has_failure_marker and (tests_run > 0 or "FAILURES!!!" in run_section or "FAILED" in run_section):
            return SelfTestExecutionResult(
                status="failed",
                compiled=True,
                passed=False,
                failed=True,
                tests_run=max(tests_run, 1),
                failure_summary=summary,
                raw_log_tail=summary,
                exit_code=effective_rc,
                duration_seconds=duration_seconds,
            )

        return SelfTestExecutionResult(
            status="infra_error",
            compiled=True,
            failure_summary=summary,
            raw_log_tail=summary,
            exit_code=effective_rc,
            duration_seconds=duration_seconds,
        )

    @staticmethod
    def _classify_failure_kind(exec_res: SelfTestExecutionResult) -> str:
        if exec_res.status == "compile_error":
            return "compile_error"
        if exec_res.status == "infra_error":
            return "infra_error"
        if not exec_res.failed:
            return ""
        text = exec_res.failure_summary or exec_res.raw_log_tail or ""
        if re.search(r"\b(AssertionError|AssertionFailedError|ComparisonFailure|AssertionFailed)\b|expected:<|expected:", text):
            return "assertion"
        return "exception"

    @staticmethod
    def _is_env_setup_assertion(failure_summary: str) -> bool:
        """Detects false-positive assertions triggered by missing jars/classpath assumptions."""
        return bool(re.search(
            r"(?:jar|classpath|resource|fixture|file|binary|executable|tool)\s+(?:was\s+)?not\s+found"
            r"|not\s+found\s+on\s+(?:the\s+)?classpath"
            r"|lombok\.jar\s+(?:not|missing)",
            failure_summary or "",
            re.IGNORECASE,
        ))

    @staticmethod
    def _issue_mentions_exception(problem_statement: str, failure_summary: str) -> bool:
        ps = (problem_statement or "").lower()
        # Extract exception/error simple class names from the failure summary
        exc_names = set(re.findall(r"\b([A-Z][A-Za-z0-9_]*(?:Exception|Error))\b", failure_summary or ""))
        if not exc_names:
            return False
        if any(name.lower() in ps for name in exc_names):
            return True
        # Also allow generic exception-crash wording when issue describes throwing/crashing/NPE/AIOOBE/etc.
        if re.search(r"\b(npe|null\s*pointer|exception|throws?|crash(?:es|ing)?|fails?\s+with|error)\b", ps):
            # Specifically reject EOFException/FileNotFoundException/NoSuchMethodError unless named!
            unintended = {"EOFException", "NoSuchMethodError", "NoClassDefFoundError", "ClassCastException", "FileNotFoundException"}
            if exc_names.issubset(unintended):
                return False
            return True
        return False

    @staticmethod
    def _extract_concise_lines(text: str, limit: int = 40) -> str:
        lines = [
            ln.rstrip() for ln in (text or "").splitlines()
            if ln.strip()
            and not ln.strip().startswith("=== SELFTEST_")
            and "/opt/miniconda3/etc/profile.d/conda.sh" not in ln
        ]
        # Preserve multi-line compiler context (e.g., symbol:/location:/caret lines below javac errors).
        selected_indices = set()
        for idx, ln in enumerate(lines):
            if re.search(r"(\.java:\d+(?::\d+)?:\s*error:|^\s*(?:\[ERROR\]\s*)?\d+\.\s+ERROR\s+in\s+)", ln):
                for j in range(idx, min(len(lines), idx + 5)):
                    selected_indices.add(j)
            elif re.search(
                r"(error:|ERROR|FAILED|FAILURES!!!|FAILURE!|Tests run:|tests completed|"
                r"Assertion|Exception|Error|expected|but was|Caused by:|symbol:|location:|^\s*\d+\)\s)",
                ln,
            ):
                selected_indices.add(idx)
        chosen = [lines[i] for i in sorted(selected_indices)][-limit:] if len(selected_indices) >= 3 else lines[-limit:]
        return "\n".join(chosen)
