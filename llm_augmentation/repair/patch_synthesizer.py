import json
import re
import shlex
import subprocess
import tempfile
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Set, Tuple

from llm_augmentation.agents.base_agent import LocalizationResult
from llm_augmentation.agents.llm_gateway import LLMGateway
from llm_augmentation.benchmark.repo_manager import RepoContext
from llm_augmentation.benchmark.task import Task
from llm_augmentation.evaluation.swebench_runner import SweBenchResult, SweBenchRunner
from .self_test_generator import (
    SelfTestExecutionResult,
    SelfTestGenerator,
    SelfTestSpec,
)


@dataclass
class PatchSynthesisResult:
    """Outcome of Stage-2 scoped patch generation and optional container compile verification."""

    task_id: str
    condition: str
    model: str
    model_patch: str = ""
    edited_files: List[str] = field(default_factory=list)
    compile_checked: bool = False
    compile_passed: bool = False
    baseline_test_passed: Optional[bool] = None
    self_test_generated: bool = False
    self_test_valid: bool = False
    self_test_passed: Optional[bool] = None
    self_test_retries: int = 0
    self_test_tokens: int = 0
    self_test_latency_seconds: float = 0.0
    self_test_rel_path: str = ""
    self_test_class: str = ""
    self_test_error: str = ""
    repair_attempts: int = 1
    token_usage: Dict[str, int] = field(default_factory=lambda: {
        "prompt_tokens": 0,
        "completion_tokens": 0,
        "total_tokens": 0,
    })
    latency_seconds: float = 0.0
    warnings: List[str] = field(default_factory=list)
    compile_error: str = ""
    system_prompt: str = ""
    initial_user_prompt: str = ""
    attempts_history: List[Dict[str, Any]] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "task_id": self.task_id,
            "condition": self.condition,
            "model": self.model,
            "patch_size_bytes": len(self.model_patch),
            "edited_files": self.edited_files,
            "compile_checked": self.compile_checked,
            "compile_passed": self.compile_passed,
            "baseline_test_passed": self.baseline_test_passed,
            "self_test_generated": self.self_test_generated,
            "self_test_valid": self.self_test_valid,
            "self_test_passed": self.self_test_passed,
            "self_test_retries": self.self_test_retries,
            "self_test_tokens": self.self_test_tokens,
            "self_test_latency_seconds": round(self.self_test_latency_seconds, 2),
            "self_test_rel_path": self.self_test_rel_path,
            "self_test_class": self.self_test_class,
            "self_test_error": self.self_test_error,
            "repair_attempts": self.repair_attempts,
            "token_usage": self.token_usage,
            "latency_seconds": round(self.latency_seconds, 2),
            "warnings": self.warnings,
            "compile_error": self.compile_error,
            "system_prompt": self.system_prompt,
            "initial_user_prompt": self.initial_user_prompt,
            "attempts": self.attempts_history,
        }


@dataclass
class RepairSession:
    """Mutable conversation & cumulative metrics state shared across Stage-2 and Stage-3 retries."""

    task: Task
    repo_context: RepoContext
    loc_result: LocalizationResult
    orig_contents: Dict[str, str]
    initial_user_prompt: str
    messages: List[Dict[str, str]]
    total_tokens: Dict[str, int] = field(default_factory=lambda: {
        "prompt_tokens": 0,
        "completion_tokens": 0,
        "total_tokens": 0,
    })
    warnings: List[str] = field(default_factory=list)
    attempts_history: List[Dict[str, Any]] = field(default_factory=list)
    total_latency_seconds: float = 0.0
    compile_container_name: Optional[str] = None


@dataclass
class VerifiedRepairOutcome:
    """Consolidated outcome across Stage-2 repair synthesis and iterative Stage-3 SWE-bench verification."""

    synth_result: PatchSynthesisResult
    initial_swebench: SweBenchResult
    final_swebench: SweBenchResult
    verification_attempts: List[Dict[str, Any]] = field(default_factory=list)
    feedback_mode: str = "sanitized"
    verification_latency_seconds: float = 0.0


class PatchSynthesizer:
    """
    Stage-2 patch generator strictly scoped to the files localized by a condition in Stage 1.
    Supports optional bounded container compile/checkstyle verification without accessing test_patch.
    """

    SYSTEM_PROMPT = (
        "You are an expert Java developer generating a minimal, clean, compilable bug-fix patch.\n"
        "You MUST ONLY edit the localized Java files provided below. Do NOT assume or invent other files.\n"
        "Review EVERY localized file, method, and line hint provided: if multiple localized files share "
        "the same root-cause pattern (e.g., companion subclasses or parallel helper/factory implementations), "
        "apply the fix consistently across ALL affected localized files rather than patching only one file.\n"
        "Preserve null checks (e.g., guard null inputs before unboxing/dereferencing when replacing a "
        "null-safe callee), numeric/type precision, and existing exception contracts. "
        "When guarding equality or comparison logic with `instanceof` checks on two operands, "
        "also handle asymmetric mixed-type pairs where only one operand is that subtype.\n"
        "When converting a value for a specific typed handler, field, or adapter (e.g., byte, short, int, "
        "long, float, double), narrow/convert to THAT handler's exact target type (e.g., `byteValue()`, "
        "`shortValue()`, `floatValue()`) rather than widening to a broader callee overload parameter type "
        "(e.g., `longValue()`, `doubleValue()`). Do NOT alter sibling methods that already use a different "
        "call/formatting pattern than the reported defect.\n"
        "Before emitting JSON, verify every localized file and line anchor listed above: patch every "
        "anchor that actually exhibits the defect, and leave clean or unrelated files/methods untouched.\n"
        "Carefully verify the expected behavior in the Issue Description (e.g. whether boundary/empty/zero-length "
        "inputs should return empty / be filtered out / throw vs. match) so the edit implements the exact intended semantics.\n"
        "Use exact APIs, types, imports, and code style/formatting conventions already used in the repository.\n"
        "In each `search` field, copy existing lines VERBATIM with exact whitespace and indentation "
        "(do NOT include `// --- Lines ... ---` headers).\n"
        "Return STRICT JSON in this exact format:\n"
        "```json\n"
        "{\n"
        "  \"edits\": [\n"
        "    {\n"
        "      \"file\": \"exact/relative/path.java\",\n"
        "      \"search\": \"exact verbatim existing code snippet from the file\",\n"
        "      \"replace\": \"exact replacement code snippet\"\n"
        "    }\n"
        "  ]\n"
        "}\n"
        "```"
    )

    def __init__(
        self,
        model: str = "gpt-oss-120b",
        gateway: Optional[LLMGateway] = None,
        max_compile_retries: int = 0,
        max_self_test_retries: int = 2,
        swebench_python: Optional[str] = None,
        dataset_name: str = "SWE-bench/SWE-bench_Multilingual",
        docker_platform: str = "linux/amd64",
    ):
        self.model = model
        self.gateway = gateway or LLMGateway(default_model=model)
        self.max_compile_retries = max(0, max_compile_retries)
        self.max_self_test_retries = max(0, max_self_test_retries)
        self.swebench_python = swebench_python
        self.dataset_name = dataset_name
        self.docker_platform = docker_platform

    def create_session(
        self,
        task: Task,
        repo_context: RepoContext,
        loc_result: LocalizationResult,
    ) -> Tuple[Optional[RepairSession], Optional[PatchSynthesisResult]]:
        """Initializes a Stage-2/3 repair conversation strictly scoped to `loc_result.predicted_files`."""
        t0 = time.time()
        orig_contents = self._load_localized_sources(
            repo_context.repo_path, task.base_commit, loc_result.predicted_files
        )
        if not orig_contents:
            empty_res = PatchSynthesisResult(
                task_id=task.instance_id,
                condition=loc_result.condition,
                model=self.model,
                latency_seconds=time.time() - t0,
                warnings=["No readable localized_files resolved from base_commit"],
            )
            return None, empty_res

        code_sections = []
        for rel, content in orig_contents.items():
            focus = self._lookup_focus_lines(loc_result.predicted_lines, rel)
            line_refs = self._format_line_references(content, focus)
            snippet = self._read_raw_window(content, focus, pad=110)
            ref_block = f"Localized line anchors:\n{line_refs}\n" if line_refs else ""
            code_sections.append(
                f"### File: `{rel}` (localized lines: {focus or 'full top window'})\n"
                f"{ref_block}"
                f"```java\n{snippet}\n```"
            )

        user_prompt = (
            f"### Target Repository: {task.repo}\n"
            f"### Issue Description:\n{task.problem_statement}\n\n"
            f"### Stage-1 Fault Localization (Condition {loc_result.condition}):\n"
            f"- Localized files: {list(orig_contents.keys())}\n"
            f"- Localized methods: {loc_result.predicted_methods}\n"
            f"- Diagnosis summary: {loc_result.root_cause_explanation}\n\n"
            f"### Source Code (strictly scoped to localized files):\n"
            + "\n\n".join(code_sections)
            + "\n\nGenerate minimal, compilable, style-compliant search/replace edits fixing the bug across "
              "ALL genuinely affected localized files and methods (preserving null handling and precision)."
        )

        messages: List[Dict[str, str]] = [
            {"role": "system", "content": self.SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ]
        session = RepairSession(
            task=task,
            repo_context=repo_context,
            loc_result=loc_result,
            orig_contents=orig_contents,
            initial_user_prompt=user_prompt,
            messages=messages,
        )
        return session, None

    def run_round(
        self,
        session: RepairSession,
        followup_user_prompt: Optional[str] = None,
        verification_attempt: int = 1,
        keep_container_open: bool = False,
        self_test_spec: Optional[SelfTestSpec] = None,
        self_test_fn: Optional[Callable[[str, SelfTestSpec], SelfTestExecutionResult]] = None,
    ) -> PatchSynthesisResult:
        """
        Executes one bounded Stage-2 patch generation + compile/Checkstyle (+ optional frozen
        self-generated regression test) loop within `session`.
        When `followup_user_prompt` is provided (Stage-3 feedback retry), appends it to the ongoing conversation.
        """
        t0 = time.time()
        task = session.task
        repo_context = session.repo_context
        loc_result = session.loc_result

        if followup_user_prompt is not None:
            session.messages.append({"role": "user", "content": followup_user_prompt})
            pending_user_prompt = followup_user_prompt
        else:
            pending_user_prompt = session.initial_user_prompt

        compile_checked = False
        compile_passed = False
        baseline_test_passed: Optional[bool] = None
        self_test_generated = self_test_spec is not None
        self_test_valid = bool(self_test_spec.valid) if self_test_spec else False
        self_test_passed: Optional[bool] = None
        self_test_retries_used = 0
        self_test_err = ""
        last_compile_err = ""
        current_patch = ""
        edited_paths: List[str] = []
        round_attempts = 0
        round_warnings: List[str] = []
        round_tokens = {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}

        try:
            max_compile_attempts = 1 + self.max_compile_retries
            max_format_retries = 2
            compile_attempts_used = 0
            format_retries_used = 0
            round_idx = 0
            while True:
                round_idx += 1
                round_attempts = round_idx
                global_attempt = len(session.attempts_history) + 1
                attempt_t0 = time.time()
                attempt_warnings: List[str] = []
                attempt_record: Dict[str, Any] = {
                    "attempt": global_attempt,
                    "round_attempt": round_idx,
                    "verification_attempt": verification_attempt,
                    "user_prompt": pending_user_prompt,
                    "raw_response": "",
                    "parsed_edits": None,
                    "edited_files": [],
                    "model_patch": "",
                    "compile_checked": False,
                    "compile_passed": None,
                    "compile_error": "",
                    "self_test_status": "",
                    "self_test_passed": None,
                    "self_test_error": "",
                    "warnings": attempt_warnings,
                    "token_usage": {},
                    "latency_seconds": 0.0,
                    "status": "started",
                }
                try:
                    resp = self.gateway.chat_completion(messages=session.messages, model=self.model)
                    for k, v in resp.usage.items():
                        session.total_tokens[k] = session.total_tokens.get(k, 0) + v
                        round_tokens[k] = round_tokens.get(k, 0) + v
                    attempt_record["token_usage"] = dict(resp.usage)

                    assistant_text = resp.content or ""
                    attempt_record["raw_response"] = assistant_text
                    session.messages.append({"role": "assistant", "content": assistant_text})

                    try:
                        edits = self.extract_edits_json(assistant_text)
                    except Exception as e:
                        err_msg = f"Invalid JSON edits response: {e}"
                        session.warnings.append(err_msg)
                        round_warnings.append(err_msg)
                        attempt_warnings.append(err_msg)
                        attempt_record["status"] = "invalid_json"
                        if format_retries_used < max_format_retries:
                            format_retries_used += 1
                            pending_user_prompt = f"{err_msg}. Return ONLY valid JSON with an `edits` list."
                            session.messages.append({"role": "user", "content": pending_user_prompt})
                            continue
                        break

                    attempt_record["parsed_edits"] = edits
                    edited_map, edit_warnings = self.apply_search_replace_edits(session.orig_contents, edits)
                    session.warnings.extend(edit_warnings)
                    round_warnings.extend(edit_warnings)
                    attempt_warnings.extend(edit_warnings)

                    unmatched_warnings = [w for w in edit_warnings if "Search block not matched" in w]
                    if not edited_map or (unmatched_warnings and format_retries_used < max_format_retries):
                        attempt_record["status"] = "no_search_match" if not edited_map else "partial_search_match"
                        if format_retries_used < max_format_retries:
                            format_retries_used += 1
                            warn_detail = (
                                f" Unmatched edit warnings: {'; '.join(unmatched_warnings)}."
                                if unmatched_warnings
                                else ""
                            )
                            pending_user_prompt = (
                                f"One or more of your `search` blocks did not match verbatim.{warn_detail} "
                                "Every `search` block MUST match verbatim against the ORIGINAL unpatched `base_commit` "
                                "file contents provided above (NOT against your previous patches). "
                                "Return a complete updated JSON `edits` list."
                            )
                            session.messages.append({"role": "user", "content": pending_user_prompt})
                            continue
                        break

                    current_patch = self.build_git_diff(repo_context.repo_path, task.base_commit, edited_map)
                    edited_paths = sorted(edited_map.keys())
                    attempt_record["model_patch"] = current_patch
                    attempt_record["edited_files"] = list(edited_paths)

                    has_valid_self_test = self_test_spec is not None and self_test_spec.valid

                    # No container check requested
                    if self.max_compile_retries <= 0 and not (has_valid_self_test and self_test_fn is not None):
                        attempt_record["status"] = "generated_no_compile_check"
                        break

                    if self.max_compile_retries > 0:
                        compile_attempts_used += 1

                        # Lazy start container (reused across retries when keep_container_open=True)
                        if session.compile_container_name is None:
                            try:
                                image_name = SweBenchRunner.resolve_task_image(
                                    task.instance_id,
                                    task_image=task.image,
                                    dataset_name=self.dataset_name,
                                    swebench_python=self.swebench_python,
                                )
                            except Exception as e:
                                msg = f"Skipping container compile check: {e}"
                                session.warnings.append(msg)
                                round_warnings.append(msg)
                                attempt_warnings.append(msg)
                                attempt_record["status"] = "compile_check_skipped"
                                break
                            ok_img, msg_img = SweBenchRunner.ensure_docker_image(image_name, self.docker_platform)
                            if not ok_img:
                                msg = f"Skipping container compile check: {msg_img}"
                                session.warnings.append(msg)
                                round_warnings.append(msg)
                                attempt_warnings.append(msg)
                                attempt_record["status"] = "compile_check_skipped"
                                break
                            session.compile_container_name = self._start_compile_container(
                                image_name, task.instance_id, loc_result.condition
                            )
                            if not session.compile_container_name:
                                msg = "Failed to start compile verification container"
                                session.warnings.append(msg)
                                round_warnings.append(msg)
                                attempt_warnings.append(msg)
                                attempt_record["status"] = "compile_check_skipped"
                                break

                        compile_checked = True
                        attempt_record["compile_checked"] = True
                        ok_build, build_err = self._run_container_compile_check(
                            session.compile_container_name, task.base_commit, current_patch, edited_paths
                        )
                        is_baseline_regression = (
                            not ok_build
                            and "Newly introduced baseline test failure(s):" in (build_err or "")
                        )
                        if not ok_build:
                            if is_baseline_regression:
                                # Compilation/Checkstyle succeeded; only the Stage-2 baseline smoke test failed.
                                compile_passed = True
                                baseline_test_passed = False
                                self_test_passed = None
                                attempt_record["compile_passed"] = True
                                attempt_record["baseline_test_passed"] = False
                                attempt_record["compile_error"] = build_err
                                last_compile_err = build_err
                                attempt_record["status"] = "baseline_test_failed"
                                if compile_attempts_used < max_compile_attempts:
                                    pending_user_prompt = (
                                        "Your patch compiled cleanly, but failed an existing baseline unit test inside the target build environment.\n"
                                        "Baseline test output:\n```text\n"
                                        f"{build_err}\n"
                                        "```\n"
                                        "Fix the regression while editing ONLY the localized files, "
                                        "and return a complete updated JSON `edits` list against the original unpatched file contents."
                                    )
                                    session.messages.append({"role": "user", "content": pending_user_prompt})
                                    continue
                                break

                            compile_passed = False
                            baseline_test_passed = None
                            self_test_passed = None
                            attempt_record["compile_passed"] = False
                            attempt_record["baseline_test_passed"] = None
                            attempt_record["compile_error"] = build_err
                            last_compile_err = build_err
                            attempt_record["status"] = "compile_failed"
                            if compile_attempts_used < max_compile_attempts:
                                pending_user_prompt = (
                                    "Your patch failed repository compilation / Checkstyle verification inside the target build environment.\n"
                                    "Build error output:\n```text\n"
                                    f"{build_err}\n"
                                    "```\n"
                                    "Fix all compiler, API, and Checkstyle issues while editing ONLY the localized files, "
                                    "and return a complete updated JSON `edits` list against the original unpatched file contents."
                                )
                                session.messages.append({"role": "user", "content": pending_user_prompt})
                                continue
                            break

                        compile_passed = True
                        baseline_test_passed = True
                        attempt_record["compile_passed"] = True
                        attempt_record["baseline_test_passed"] = True
                        attempt_record["compile_error"] = ""
                        last_compile_err = ""
                        attempt_record["status"] = "compile_passed"

                    if not has_valid_self_test:
                        break

                    # Stage-2 zero-oracle verification with frozen shared self-generated regression test.
                    assert self_test_spec is not None
                    print(
                        f"  -> [Stage 2 SelfTest] Running frozen test {self_test_spec.test_class} on patched code...",
                        flush=True,
                    )
                    if self_test_fn is not None:
                        st_res = self_test_fn(current_patch, self_test_spec)
                    else:
                        assert session.compile_container_name is not None
                        st_res = SelfTestGenerator.run_self_test_in_container(
                            container_name=session.compile_container_name,
                            base_commit=task.base_commit,
                            test_rel_path=self_test_spec.test_rel_path,
                            test_class=self_test_spec.test_class,
                            test_code=self_test_spec.test_code,
                            test_module=self_test_spec.test_module,
                            build_system=repo_context.build_system,
                            model_patch=current_patch,
                        )
                    attempt_record["self_test_status"] = st_res.status
                    attempt_record["self_test_passed"] = st_res.passed
                    attempt_record["self_test_error"] = st_res.failure_summary

                    if st_res.passed:
                        self_test_passed = True
                        self_test_err = ""
                        attempt_record["status"] = "self_test_passed"
                        print(
                            f"     -> [Stage 2 SelfTest] PASSED ({self_test_spec.test_class})!",
                            flush=True,
                        )
                        break

                    if st_res.status == "infra_error":
                        self_test_passed = False
                        self_test_err = st_res.failure_summary
                        msg = f"Frozen self-test hit infra error: {st_res.failure_summary[:200]}"
                        session.warnings.append(msg)
                        round_warnings.append(msg)
                        attempt_warnings.append(msg)
                        attempt_record["status"] = "self_test_infra_error"
                        break

                    self_test_passed = False
                    self_test_err = st_res.failure_summary
                    attempt_record["status"] = "self_test_failed"
                    print(
                        f"     -> [Stage 2 SelfTest] FAILED ({st_res.status}; retries used {self_test_retries_used}/{self.max_self_test_retries}).",
                        flush=True,
                    )
                    if self_test_retries_used < self.max_self_test_retries:
                        self_test_retries_used += 1
                        pending_user_prompt = (
                            "Your patch compiled and passed existing baseline tests, but FAILED the frozen "
                            "independent reproduction test (generated strictly from the Issue Description; "
                            "you MUST keep the test frozen and revise ONLY the localized production files).\n"
                            f"Frozen test class: `{self_test_spec.test_class}` (`{self_test_spec.test_rel_path}`)\n"
                            f"```java\n{self_test_spec.test_code.strip()}\n```\n"
                            f"Failure output (status: `{st_res.status}`):\n```text\n"
                            f"{st_res.failure_summary}\n"
                            "```\n"
                            "Diagnose why your implementation patch still fails the issue scenario, revise the "
                            "implementation strictly within the localized production files, and return a COMPLETE "
                            "updated JSON `edits` list whose `search` blocks match verbatim against the ORIGINAL "
                            "unpatched `base_commit` file contents."
                        )
                        session.messages.append({"role": "user", "content": pending_user_prompt})
                        continue
                    break
                finally:
                    attempt_record["latency_seconds"] = round(time.time() - attempt_t0, 2)
                    session.attempts_history.append(attempt_record)
        finally:
            if not keep_container_open:
                SweBenchRunner.stop_container(session.compile_container_name)
                session.compile_container_name = None

        round_elapsed = time.time() - t0
        session.total_latency_seconds += round_elapsed
        return PatchSynthesisResult(
            task_id=task.instance_id,
            condition=loc_result.condition,
            model=self.model,
            model_patch=current_patch,
            edited_files=edited_paths,
            compile_checked=compile_checked,
            compile_passed=compile_passed,
            baseline_test_passed=baseline_test_passed,
            self_test_generated=self_test_generated,
            self_test_valid=self_test_valid,
            self_test_passed=self_test_passed,
            self_test_retries=self_test_retries_used,
            self_test_tokens=self_test_spec.token_usage.get("total_tokens", 0) if self_test_spec else 0,
            self_test_latency_seconds=self_test_spec.latency_seconds if self_test_spec else 0.0,
            self_test_rel_path=self_test_spec.test_rel_path if self_test_spec else "",
            self_test_class=self_test_spec.test_class if self_test_spec else "",
            self_test_error=self_test_err,
            repair_attempts=round_attempts,
            token_usage=round_tokens,
            latency_seconds=round_elapsed,
            warnings=round_warnings,
            compile_error=last_compile_err,
            system_prompt=self.SYSTEM_PROMPT,
            initial_user_prompt=session.initial_user_prompt,
            attempts_history=list(session.attempts_history),
        )

    def synthesize(
        self,
        task: Task,
        repo_context: RepoContext,
        loc_result: LocalizationResult,
        self_test_spec: Optional[SelfTestSpec] = None,
        self_test_fn: Optional[Callable[[str, SelfTestSpec], SelfTestExecutionResult]] = None,
    ) -> PatchSynthesisResult:
        """
        Generates a unified git diff strictly scoped to `loc_result.predicted_files`.
        Optionally verifies compilation/checkstyle and a frozen self-generated regression test
        inside the task's SWE-bench Docker container.
        """
        session, empty_res = self.create_session(task, repo_context, loc_result)
        if session is None:
            return empty_res
        return self.run_round(
            session,
            verification_attempt=1,
            self_test_spec=self_test_spec,
            self_test_fn=self_test_fn,
        )

    def synthesize_with_verification(
        self,
        task: Task,
        repo_context: RepoContext,
        loc_result: LocalizationResult,
        model_label: str,
        work_dir: Path,
        max_verification_retries: int = 0,
        feedback_mode: str = "sanitized",
        timeout: int = 900,
        max_workers: int = 1,
        eval_fn: Optional[Callable[[str, int], SweBenchResult]] = None,
        self_test_spec: Optional[SelfTestSpec] = None,
        self_test_fn: Optional[Callable[[str, SelfTestSpec], SelfTestExecutionResult]] = None,
    ) -> VerifiedRepairOutcome:
        """
        Runs Stage-2 patch synthesis followed by bounded Stage-3 SWE-bench Docker verification retries.
        Attempt 1 has zero visibility into `test_patch` (`initial_swebench` captures clean Pass@1).
        Subsequent attempts (when `max_verification_retries > 0`) receive Stage-3 verification feedback
        in `feedback_mode` (`sanitized` or `full`) while keeping edits strictly scoped to Stage-1 files.
        """
        norm_mode = (feedback_mode or "sanitized").strip().lower()
        if norm_mode not in {"sanitized", "full"}:
            norm_mode = "sanitized"
        max_v_retries = max(0, max_verification_retries)

        def _default_eval(patch_text: str, v_attempt: int) -> SweBenchResult:
            suffix = "" if v_attempt == 1 else f"_v{v_attempt}"
            run_id = f"{task.instance_id}_cond_{loc_result.condition}{suffix}_{int(time.time())}"
            return SweBenchRunner.run_evaluation(
                instance_id=task.instance_id,
                model_patch=patch_text,
                model_name_or_path=model_label,
                work_dir=work_dir,
                run_id=run_id,
                dataset_name=self.dataset_name,
                swebench_python=self.swebench_python,
                docker_platform=self.docker_platform,
                timeout=timeout,
                max_workers=max_workers,
                task_image=task.image,
            )

        run_eval = eval_fn or _default_eval

        def _record_verification(
            v_attempt: int,
            round_res: PatchSynthesisResult,
            sb_res: SweBenchResult,
            feedback_prompt: str = "",
            feedback_summary: str = "",
        ) -> Dict[str, Any]:
            return {
                "verification_attempt": v_attempt,
                "feedback_mode": norm_mode if v_attempt > 1 else "none (zero-oracle)",
                "feedback_prompt": feedback_prompt,
                "feedback_summary": feedback_summary,
                "repair_attempts_in_round": round_res.repair_attempts,
                "repair_tokens_in_round": dict(round_res.token_usage),
                "repair_latency_seconds": round(round_res.latency_seconds, 2),
                "compile_checked": round_res.compile_checked,
                "compile_passed": round_res.compile_passed,
                "compile_error": round_res.compile_error,
                "model_patch": round_res.model_patch,
                "edited_files": list(round_res.edited_files),
                "patch_generated": sb_res.patch_generated,
                "patch_applied": sb_res.patch_applied,
                "f2p_passed": sb_res.f2p_passed,
                "f2p_total": sb_res.f2p_total,
                "p2p_passed": sb_res.p2p_passed,
                "p2p_total": sb_res.p2p_total,
                "resolved": sb_res.resolved,
                "eval_duration_seconds": round(sb_res.eval_duration_seconds, 2),
                "failure_reason": sb_res.failure_reason,
                "report_path": sb_res.report_path,
            }

        session, empty_res = self.create_session(task, repo_context, loc_result)
        if session is None:
            assert empty_res is not None
            sb_empty = run_eval("", 1)
            v_rec = _record_verification(1, empty_res, sb_empty)
            return VerifiedRepairOutcome(
                synth_result=empty_res,
                initial_swebench=sb_empty,
                final_swebench=sb_empty,
                verification_attempts=[v_rec],
                feedback_mode=norm_mode,
                verification_latency_seconds=sb_empty.eval_duration_seconds,
            )

        keep_open = max_v_retries > 0
        try:
            print(f"  -> [Stage 2] Synthesizing scoped patch for {task.instance_id} Condition {loc_result.condition} (compile_retries={self.max_compile_retries})...", flush=True)
            round_res = self.run_round(
                session,
                verification_attempt=1,
                keep_container_open=keep_open,
                self_test_spec=self_test_spec,
                self_test_fn=self_test_fn,
            )
            print(f"  -> [Stage 3] Running SWE-bench Docker verification (Attempt 1/{1 + max_v_retries}) for Condition {loc_result.condition}...", flush=True)
            sb_res = run_eval(round_res.model_patch, 1)

            initial_sb = sb_res
            latest_valid_round = round_res
            latest_eval_sb = sb_res
            total_eval_latency = sb_res.eval_duration_seconds
            verification_history: List[Dict[str, Any]] = [
                _record_verification(1, round_res, sb_res)
            ]

            infra_unrecoverable = (
                sb_res.failure_reason.startswith("swebench Python environment not found")
                or sb_res.failure_reason.startswith("Docker image pull failed")
                or sb_res.failure_reason.startswith("Image preparation error")
            )

            if not sb_res.resolved and round_res.model_patch.strip() and not infra_unrecoverable:
                for v_attempt in range(2, 1 + max_v_retries + 1):
                    feedback = SweBenchRunner.build_verification_feedback(latest_eval_sb, mode=norm_mode)
                    followup_prompt = (
                        "Your previous patch failed Stage-3 SWE-bench verification tests.\n"
                        f"Previous patch that was evaluated:\n```diff\n"
                        f"{latest_valid_round.model_patch.strip()}\n"
                        "```\n"
                        f"Verification feedback ({norm_mode}):\n```text\n"
                        f"{feedback}\n"
                        "```\n"
                        "Carefully re-read the Issue Description and diagnose why your previous patch failed these tests.\n"
                        "Keep any edits from your previous patch that are still required, add/revise edits for the remaining issue, "
                        "and return a COMPLETE updated JSON `edits` list whose `search` blocks match verbatim against the "
                        "ORIGINAL unpatched `base_commit` file contents (NOT against your previous patch)."
                    )
                    print(
                        f"  -> [Stage 3 -> Retry {v_attempt}/{1 + max_v_retries}] Regenerating patch with {norm_mode} verification feedback...",
                        flush=True,
                    )
                    next_round = self.run_round(
                        session,
                        followup_user_prompt=followup_prompt,
                        verification_attempt=v_attempt,
                        keep_container_open=keep_open and (v_attempt < 1 + max_v_retries),
                    )
                    if not next_round.model_patch.strip():
                        failed_sb = SweBenchResult(
                            instance_id=task.instance_id,
                            model_name_or_path=model_label,
                            patch_generated=False,
                            failure_reason="No valid patch produced after verification feedback",
                        )
                        verification_history.append(
                            _record_verification(v_attempt, next_round, failed_sb, followup_prompt, feedback)
                        )
                        break

                    print(
                        f"  -> [Stage 3] Running SWE-bench Docker verification (Attempt {v_attempt}/{1 + max_v_retries}) for Condition {loc_result.condition}...",
                        flush=True,
                    )
                    next_sb = run_eval(next_round.model_patch, v_attempt)
                    total_eval_latency += next_sb.eval_duration_seconds
                    latest_valid_round = next_round
                    latest_eval_sb = next_sb
                    verification_history.append(
                        _record_verification(v_attempt, next_round, next_sb, followup_prompt, feedback)
                    )
                    if next_sb.resolved:
                        break
        finally:
            SweBenchRunner.stop_container(session.compile_container_name)
            session.compile_container_name = None

        consolidated = PatchSynthesisResult(
            task_id=task.instance_id,
            condition=loc_result.condition,
            model=self.model,
            model_patch=latest_valid_round.model_patch,
            edited_files=latest_valid_round.edited_files,
            compile_checked=latest_valid_round.compile_checked,
            compile_passed=latest_valid_round.compile_passed,
            baseline_test_passed=latest_valid_round.baseline_test_passed,
            self_test_generated=latest_valid_round.self_test_generated,
            self_test_valid=latest_valid_round.self_test_valid,
            self_test_passed=latest_valid_round.self_test_passed,
            self_test_retries=latest_valid_round.self_test_retries,
            self_test_tokens=latest_valid_round.self_test_tokens,
            self_test_latency_seconds=latest_valid_round.self_test_latency_seconds,
            self_test_rel_path=latest_valid_round.self_test_rel_path,
            self_test_class=latest_valid_round.self_test_class,
            self_test_error=latest_valid_round.self_test_error,
            repair_attempts=len(session.attempts_history),
            token_usage=dict(session.total_tokens),
            latency_seconds=session.total_latency_seconds,
            warnings=list(session.warnings),
            compile_error=latest_valid_round.compile_error,
            system_prompt=self.SYSTEM_PROMPT,
            initial_user_prompt=session.initial_user_prompt,
            attempts_history=list(session.attempts_history),
        )
        return VerifiedRepairOutcome(
            synth_result=consolidated,
            initial_swebench=initial_sb,
            final_swebench=latest_eval_sb,
            verification_attempts=verification_history,
            feedback_mode=norm_mode,
            verification_latency_seconds=total_eval_latency,
        )

    @staticmethod
    def _read_base_file_bytes(repo_path: Path, base_commit: str, rel_path: str) -> bytes:
        """
        Reads exact base_commit file bytes either via `git show` (for git clones) or directly
        from an immutable `src/` cache directory exported from `base_commit`.
        """
        if (repo_path / ".git").exists():
            return subprocess.check_output(
                ["git", "show", f"{base_commit}:{rel_path}"],
                cwd=repo_path,
                stderr=subprocess.DEVNULL,
            )
        resolved_root = repo_path.resolve()
        candidate = (resolved_root / rel_path).resolve()
        candidate.relative_to(resolved_root)
        if not candidate.is_file():
            raise FileNotFoundError(f"{rel_path} not found in {repo_path}")
        return candidate.read_bytes()

    @classmethod
    def _load_localized_sources(cls, repo_path: Path, base_commit: str, predicted_files: List[str]) -> Dict[str, str]:
        sources: Dict[str, str] = {}
        seen = set()
        for raw_rel in predicted_files:
            rel = raw_rel.strip().lstrip("./")
            if not rel or rel in seen:
                continue
            seen.add(rel)
            try:
                content = cls._read_base_file_bytes(repo_path, base_commit, rel).decode("utf-8", errors="replace")
                sources[rel] = content
            except Exception:
                # Try resolving by basename if LLM omitted module prefix
                matches = [
                    m for m in repo_path.glob(f"**/{Path(rel).name}")
                    if m.is_file() and ".git" not in m.parts
                ]
                if len(matches) == 1:
                    rel_resolved = str(matches[0].relative_to(repo_path))
                    try:
                        content = cls._read_base_file_bytes(repo_path, base_commit, rel_resolved).decode(
                            "utf-8", errors="replace"
                        )
                        sources[rel_resolved] = content
                    except Exception:
                        pass
        return sources

    @staticmethod
    def _lookup_focus_lines(predicted_lines: Dict[str, List[int]], rel_path: str) -> List[int]:
        if rel_path in predicted_lines:
            return predicted_lines[rel_path]
        base = Path(rel_path).name
        for k, v in predicted_lines.items():
            if Path(k).name == base:
                return v
        return []

    @staticmethod
    def _format_line_references(content: str, focus_lines: List[int]) -> str:
        """Summarizes Stage-1 localized line numbers and their enclosing declaration/line text."""
        if not focus_lines:
            return ""
        lines = content.splitlines()
        refs: List[str] = []
        for ln in sorted(set(focus_lines)):
            if 1 <= ln <= len(lines):
                text = lines[ln - 1].strip()
                # Also look back briefly for nearest signature/field declaration to disambiguate anonymous classes
                context_hint = ""
                for back in range(ln - 2, max(-1, ln - 35), -1):
                    cand = lines[back].strip()
                    if (
                        "public static final" in cand
                        or "private " in cand
                        or "protected " in cand
                        or "public " in cand
                    ) and ("class " in cand or "(" in cand or "=" in cand):
                        context_hint = f" [in `{cand[:90]}`]"
                        break
                refs.append(f"- Line {ln}: `{text}`{context_hint}")
        return "\n".join(refs[:25])

    @staticmethod
    def _read_raw_window(content: str, focus_lines: List[int], pad: int = 110) -> str:
        lines = content.splitlines()
        if not focus_lines:
            end = min(len(lines), 450)
            return f"// --- Lines 1-{end} ---\n" + "\n".join(lines[:end])

        intervals = [(1, min(len(lines), 45))]
        for ln in sorted(set(focus_lines)):
            intervals.append((max(1, ln - pad), min(len(lines), ln + pad)))
        intervals.sort()
        merged: List[Tuple[int, int]] = []
        for s, e in intervals:
            if merged and s <= merged[-1][1] + 10:
                merged[-1] = (merged[-1][0], max(merged[-1][1], e))
            else:
                merged.append((s, e))
        return "\n\n".join(
            f"// --- Lines {s}-{e} ---\n" + "\n".join(lines[s - 1 : e])
            for s, e in merged
        )

    @staticmethod
    def extract_edits_json(text: str) -> List[Dict[str, str]]:
        blocks = re.findall(r"```(?:json)?\s*(\{.*?\})\s*```", text, re.DOTALL)
        candidates = list(reversed(blocks)) if blocks else [text[text.find("{") : text.rfind("}") + 1]]
        for cand in candidates:
            for attempt in (cand, re.sub(r",\s*([}\]])", r"\1", cand)):
                try:
                    parsed = json.loads(attempt)
                    if isinstance(parsed.get("edits"), list):
                        return parsed["edits"]
                except Exception:
                    pass
        raise ValueError("No valid JSON `edits` list found in synthesis output")

    @classmethod
    def apply_search_replace_edits(
        cls,
        orig_contents: Dict[str, str],
        edits: List[Dict[str, str]],
    ) -> Tuple[Dict[str, str], List[str]]:
        """Applies exact or indentation-normalized search/replace edits to file copies."""
        edited: Dict[str, str] = {}
        warnings: List[str] = []

        for ed in edits:
            rel = str(ed.get("file", "")).strip().lstrip("./")
            if rel not in orig_contents:
                # Attempt basename resolution strictly within already-localized orig_contents
                base_matches = [k for k in orig_contents if Path(k).name == Path(rel).name]
                if len(base_matches) == 1:
                    rel = base_matches[0]
                else:
                    warnings.append(f"Skipped edit targeting non-localized file: {rel}")
                    continue

            cur = edited.get(rel, orig_contents[rel])
            search = ed.get("search", "")
            replace = ed.get("replace", "")
            if not search:
                continue

            if search in cur:
                edited[rel] = cur.replace(search, replace, 1)
                continue

            # Whitespace-stripped line-sequence fallback for minor indentation drift
            matched = cls._replace_stripped_lines(cur, search, replace)
            if matched is not None:
                edited[rel] = matched
            else:
                warnings.append(f"Search block not matched in {rel}")

        return edited, warnings

    @staticmethod
    def _replace_stripped_lines(content: str, search: str, replace: str) -> Optional[str]:
        c_lines = content.splitlines(keepends=True)
        s_lines = [ln.strip() for ln in search.splitlines()]
        if not s_lines or all(ln == "" for ln in s_lines):
            return None

        n = len(s_lines)
        for idx in range(len(c_lines) - n + 1):
            window = [c_lines[idx + k].strip() for k in range(n)]
            if window == s_lines:
                # Re-indent replacement lines minimally using matched first line indent if replace looks unindented
                before = "".join(c_lines[:idx])
                after = "".join(c_lines[idx + n :])
                rep_block = replace if replace.endswith("\n") or not after else replace + "\n"
                return before + rep_block + after
        return None

    @classmethod
    def build_git_diff(cls, repo_path: Path, base_commit: str, edited_files: Dict[str, str]) -> str:
        """Builds a clean unified diff against exact base_commit blobs without mutating workspace."""
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
            for rel_path in edited_files:
                orig = cls._read_base_file_bytes(repo_path, base_commit, rel_path)
                dst = tmp_path / rel_path
                dst.parent.mkdir(parents=True, exist_ok=True)
                dst.write_bytes(orig)
            subprocess.run(["git", "add", "-A"], cwd=tmp_path, check=True)
            subprocess.run(
                ["git", "-c", "user.name=tmp", "-c", "user.email=tmp@example.com", "commit", "-q", "-m", "base"],
                cwd=tmp_path,
                check=True,
            )
            for rel_path, new_content in edited_files.items():
                (tmp_path / rel_path).write_text(new_content, encoding="utf-8")
            return subprocess.check_output(["git", "diff"], cwd=tmp_path, text=True)

    def _start_compile_container(self, image_name: str, instance_id: str, condition: str) -> Optional[str]:
        cname = f"llm_aug.compile.{instance_id.lower()}.{condition.lower()}.{int(time.time())}"
        ok, _ = SweBenchRunner.start_container(
            image_name=image_name,
            container_name=cname,
            docker_platform=self.docker_platform,
        )
        return cname if ok else None

    @staticmethod
    def _run_container_compile_check(
        container_name: str,
        base_commit: str,
        model_patch: str,
        edited_paths: List[str],
    ) -> Tuple[bool, str]:
        """Applies candidate patch in container /testbed and executes build-system compile/existing baseline smoke tests."""
        # Infer candidate top-level directories for Maven (-pl) and Gradle subprojects (:a:b)
        cand_dirs = sorted({p.split("/")[0] for p in edited_paths if "/" in p})
        cand_dirs_str = " ".join(cand_dirs)
        edited_paths_str = " ".join(shlex.quote(p) for p in edited_paths)
        edited_stems = sorted({Path(p).stem for p in edited_paths if p.endswith(".java") and re.fullmatch(r"[A-Za-z0-9_$]+", Path(p).stem)})
        stems_list_str = " ".join(edited_stems)
        per_stem_limit = 4 if len(edited_stems) <= 1 else 3

        with tempfile.NamedTemporaryFile("w", suffix=".patch", delete=False, encoding="utf-8") as pf:
            pf.write(model_patch)
            patch_tmp = Path(pf.name)

        try:
            subprocess.run(["docker", "cp", str(patch_tmp), f"{container_name}:/tmp/candidate.patch"], check=True)
        finally:
            patch_tmp.unlink(missing_ok=True)

        compile_script = (
            "set -e\n"
            "cd /testbed\n"
            "if [ ! -f /tmp/_container_env_saved ]; then\n"
            f"  if [ \"$(git rev-parse HEAD 2>/dev/null || true)\" = \"{base_commit}\" ]; then\n"
            "    git diff > /tmp/_container_env.patch 2>/dev/null || rm -f /tmp/_container_env.patch\n"
            "  fi\n"
            "  touch /tmp/_container_env_saved\n"
            "fi\n"
            f"git checkout -f {base_commit} >/dev/null 2>&1\n"
            "git clean -fd >/dev/null 2>&1 || true\n"
            "if [ -s /tmp/_container_env.patch ]; then\n"
            "  git apply /tmp/_container_env.patch >/dev/null 2>&1 || true\n"
            "fi\n"
            "git apply --verbose /tmp/candidate.patch\n"
            "MODULES=\"\"\n"
            f"for d in {cand_dirs_str}; do\n"
            "  if [ -f \"$d/pom.xml\" ]; then\n"
            "    MODULES=\"${MODULES:+$MODULES,}$d\"\n"
            "  fi\n"
            "done\n"
            "PL_FLAG=\"${MODULES:+-pl $MODULES}\"\n"
            "MVN_MODE=\"\"\n"
            "if [ -f mvnw ]; then\n"
            "  chmod +x mvnw\n"
            "  if ./mvnw test-compile -o -B $PL_FLAG; then\n"
            "    MVN_MODE=\"-o\"\n"
            "  elif ./mvnw test-compile -o -B $PL_FLAG -am; then\n"
            "    MVN_MODE=\"-o\"\n"
            "  else\n"
            "    ./mvnw test-compile -B $PL_FLAG\n"
            "  fi\n"
            "elif command -v mvnd >/dev/null 2>&1 && [ -f pom.xml ]; then\n"
            "  if mvnd test-compile -o -B -T 1C $PL_FLAG; then\n"
            "    MVN_MODE=\"-o\"\n"
            "  elif mvnd test-compile -o -B -T 1C $PL_FLAG -am; then\n"
            "    MVN_MODE=\"-o\"\n"
            "  else\n"
            "    mvnd test-compile -B -T 1C $PL_FLAG\n"
            "  fi\n"
            "elif [ -f pom.xml ]; then\n"
            "  if mvn test-compile -o -B $PL_FLAG; then\n"
            "    MVN_MODE=\"-o\"\n"
            "  elif mvn test-compile -o -B $PL_FLAG -am; then\n"
            "    MVN_MODE=\"-o\"\n"
            "  else\n"
            "    mvn test-compile -B $PL_FLAG\n"
            "  fi\n"
            "elif [ -f gradlew ]; then\n"
            "  chmod +x gradlew\n"
            f"  GRADLE_EDITED=({edited_paths_str})\n"
            f"  EDITED_STEMS={shlex.quote(stems_list_str)}\n"
            f"  PER_STEM_LIMIT={per_stem_limit}\n"
            "  GRADLE_SUBPROJ=\"\"\n"
            "  GRADLE_SUBDIR=\"\"\n"
            "  for gp in \"${GRADLE_EDITED[@]}\"; do\n"
            "    d=$(dirname \"$gp\")\n"
            "    while [ \"$d\" != \".\" ] && [ \"$d\" != \"/\" ]; do\n"
            "      if [ -f \"$d/build.gradle\" ] || [ -f \"$d/build.gradle.kts\" ]; then\n"
            "        GRADLE_SUBDIR=\"$d\"\n"
            "        GRADLE_SUBPROJ=\":${d//\\//:}\"\n"
            "        break 2\n"
            "      fi\n"
            "      d=$(dirname \"$d\")\n"
            "    done\n"
            "  done\n"
            "  if [ -n \"$GRADLE_SUBPROJ\" ]; then\n"
            "    ./gradlew \"${GRADLE_SUBPROJ}:testClasses\" --no-daemon\n"
            "  else\n"
            "    ./gradlew testClasses --no-daemon\n"
            "  fi\n"
            "  if [ -n \"$GRADLE_SUBPROJ\" ] && [ -n \"$EDITED_STEMS\" ]; then\n"
            "    ALL_TESTS=$(find \"$GRADLE_SUBDIR\" -path '*/test/*' -not -path '*/build/*' -type f \\( -name '*Test.java' -o -name 'Test*.java' \\) 2>/dev/null || true)\n"
            "    GRADLE_TEST_ARGS=\"\"\n"
            "    TEST_KEY=\"\"\n"
            "    if [ -n \"$ALL_TESTS\" ]; then\n"
            "      SEEN_CLASSES=\",\"\n"
            "      COUNT=0\n"
            "      for STEM in $EDITED_STEMS; do\n"
            "        MATCHED_FOR_STEM=$(printf '%s\\n' \"$ALL_TESTS\" | awk -v s=\"$STEM\" -F/ '{b=$NF; if (index(b, s) > 0) print length(b) \"\\t\" b \"\\t\" $0}' | sort -t$'\\t' -n -k1,1 -k2,2 | cut -f3- | head -n \"$PER_STEM_LIMIT\")\n"
            "        for tf in $MATCHED_FOR_STEM; do\n"
            "          cls=$(basename \"$tf\" .java)\n"
            "          case \"$SEEN_CLASSES\" in\n"
            "            *\",$cls,\"*) continue ;;\n"
            "          esac\n"
            "          SEEN_CLASSES=\"${SEEN_CLASSES}${cls},\"\n"
            "          GRADLE_TEST_ARGS=\"${GRADLE_TEST_ARGS} --tests *${cls}\"\n"
            "          TEST_KEY=\"${TEST_KEY:+$TEST_KEY,}$cls\"\n"
            "          COUNT=$((COUNT + 1))\n"
            "          [ \"$COUNT\" -ge 6 ] && break 2\n"
            "        done\n"
            "      done\n"
            "    fi\n"
            "    if [ -n \"$GRADLE_TEST_ARGS\" ]; then\n"
            "      run_gradle_baseline() {\n"
            "        local off_flag=\"$1\"\n"
            "        timeout 180 ./gradlew \"${GRADLE_SUBPROJ}:test\" --no-daemon $off_flag $GRADLE_TEST_ARGS\n"
            "      }\n"
            "      set +e\n"
            "      run_gradle_baseline \"--offline\" > /tmp/_baseline_test.log 2>&1\n"
            "      RC=$?\n"
            "      if [ $RC -ne 0 ] && grep -qiE \"offline|Could not resolve|cached version|not available\" /tmp/_baseline_test.log; then\n"
            "        run_gradle_baseline \"\" > /tmp/_baseline_test.log 2>&1\n"
            "        RC=$?\n"
            "      fi\n"
            "      cat /tmp/_baseline_test.log\n"
            "      if [ $RC -ne 0 ] && [ $RC -ne 124 ]; then\n"
            "        CACHE_KEY=\"gradle|${GRADLE_SUBPROJ}|${TEST_KEY}\"\n"
            "        if [ ! -f /tmp/_unpatched_key ] || [ \"$(cat /tmp/_unpatched_key 2>/dev/null || true)\" != \"$CACHE_KEY\" ]; then\n"
            f"          git checkout -f {base_commit} >/dev/null 2>&1\n"
            "          git clean -fd >/dev/null 2>&1 || true\n"
            "          if [ -s /tmp/_container_env.patch ]; then\n"
            "            git apply /tmp/_container_env.patch >/dev/null 2>&1 || true\n"
            "          fi\n"
            "          run_gradle_baseline \"--offline\" > /tmp/_unpatched_baseline.log 2>&1\n"
            "          UNPATCHED_RC=$?\n"
            "          if [ $UNPATCHED_RC -ne 0 ] && grep -qiE \"offline|Could not resolve|cached version|not available\" /tmp/_unpatched_baseline.log; then\n"
            "            run_gradle_baseline \"\" > /tmp/_unpatched_baseline.log 2>&1\n"
            "            UNPATCHED_RC=$?\n"
            "          fi\n"
            "          printf '%s' \"$CACHE_KEY\" > /tmp/_unpatched_key\n"
            "          printf '%s' \"$UNPATCHED_RC\" > /tmp/_unpatched_rc\n"
            "        fi\n"
            "        echo '=== PATCHED_BASELINE_START ==='\n"
            "        cat /tmp/_baseline_test.log\n"
            "        echo '=== PATCHED_BASELINE_END ==='\n"
            "        echo \"=== UNPATCHED_BASELINE_RC=$(cat /tmp/_unpatched_rc 2>/dev/null || echo 1) ===\"\n"
            "        echo '=== UNPATCHED_BASELINE_START ==='\n"
            "        cat /tmp/_unpatched_baseline.log 2>/dev/null || true\n"
            "        echo '=== UNPATCHED_BASELINE_END ==='\n"
            "        exit 99\n"
            "      fi\n"
            "      set -e\n"
            "    fi\n"
            "  fi\n"
            "elif [ -f build.xml ]; then\n"
            "  ant compile\n"
            "else\n"
            "  echo 'No supported build tool detected'; exit 0\n"
            "fi\n"
            "# Run targeted existing baseline tests per edited file stem (strictly from base_commit, never test_patch)\n"
            f"EDITED_STEMS={shlex.quote(stems_list_str)}\n"
            f"PER_STEM_LIMIT={per_stem_limit}\n"
            "if [ -n \"$EDITED_STEMS\" ] && { command -v mvnd >/dev/null 2>&1 || [ -f pom.xml ] || [ -f mvnw ]; }; then\n"
            "  TEST_CLASSES=\"\"\n"
            "  SEARCH_ROOTS=\"${MODULES//,/ }\"\n"
            "  [ -z \"$SEARCH_ROOTS\" ] && SEARCH_ROOTS=\".\"\n"
            "  ALL_TESTS=$(find $SEARCH_ROOTS -path '*/test/*' -not -path '*/target/*' -type f \\( -name '*Test.java' -o -name 'Test*.java' \\) 2>/dev/null || true)\n"
            "  if [ -n \"$ALL_TESTS\" ]; then\n"
            "    SEEN_CLASSES=\",\"\n"
            "    COUNT=0\n"
            "    for STEM in $EDITED_STEMS; do\n"
            "      MATCHED_FOR_STEM=$(printf '%s\\n' \"$ALL_TESTS\" | awk -v s=\"$STEM\" -F/ '{b=$NF; if (index(b, s) > 0) print length(b) \"\\t\" b \"\\t\" $0}' | sort -t$'\\t' -n -k1,1 -k2,2 | cut -f3- | head -n \"$PER_STEM_LIMIT\")\n"
            "      for tf in $MATCHED_FOR_STEM; do\n"
            "        cls=$(basename \"$tf\" .java)\n"
            "        case \"$SEEN_CLASSES\" in\n"
            "          *\",$cls,\"*) continue ;;\n"
            "        esac\n"
            "        SEEN_CLASSES=\"${SEEN_CLASSES}${cls},\"\n"
            "        TEST_CLASSES=\"${TEST_CLASSES:+$TEST_CLASSES,}$cls\"\n"
            "        COUNT=$((COUNT + 1))\n"
            "        [ \"$COUNT\" -ge 6 ] && break 2\n"
            "      done\n"
            "    done\n"
            "  fi\n"
            "  if [ -n \"$TEST_CLASSES\" ]; then\n"
            "    run_baseline_test() {\n"
            "      local mode_flag=\"$1\"\n"
            "      if [ -f mvnw ]; then\n"
            "        timeout 180 ./mvnw test $mode_flag -B $PL_FLAG -Dtest=\"$TEST_CLASSES\" -DfailIfNoTests=false\n"
            "      elif command -v mvnd >/dev/null 2>&1; then\n"
            "        timeout 180 mvnd test $mode_flag -B -T 1C $PL_FLAG -Dtest=\"$TEST_CLASSES\" -DfailIfNoTests=false\n"
            "      else\n"
            "        timeout 180 mvn test $mode_flag -B $PL_FLAG -Dtest=\"$TEST_CLASSES\" -DfailIfNoTests=false\n"
            "      fi\n"
            "    }\n"
            "    set +e\n"
            "    run_baseline_test \"$MVN_MODE\" > /tmp/_baseline_test.log 2>&1\n"
            "    RC=$?\n"
            "    if [ $RC -ne 0 ] && [ \"$MVN_MODE\" = \"-o\" ] && grep -qE \"Missing:|offline|not been downloaded|Could not find artifact|Could not resolve|SurefireBooterForkException|org\\.apache\\.maven\\.surefire\" /tmp/_baseline_test.log; then\n"
            "      echo '[Info] Retrying baseline test online due to missing offline test-plugin artifact...'\n"
            "      run_baseline_test \"\" > /tmp/_baseline_test.log 2>&1\n"
            "      RC=$?\n"
            "    fi\n"
            "    cat /tmp/_baseline_test.log\n"
            "    if [ $RC -ne 0 ] && [ $RC -ne 124 ]; then\n"
            "      CACHE_KEY=\"${MODULES}|${TEST_CLASSES}\"\n"
            "      if [ ! -f /tmp/_unpatched_key ] || [ \"$(cat /tmp/_unpatched_key 2>/dev/null || true)\" != \"$CACHE_KEY\" ]; then\n"
            f"        git checkout -f {base_commit} >/dev/null 2>&1\n"
            "        git clean -fd >/dev/null 2>&1 || true\n"
            "        if [ -s /tmp/_container_env.patch ]; then\n"
            "          git apply /tmp/_container_env.patch >/dev/null 2>&1 || true\n"
            "        fi\n"
            "        run_baseline_test \"$MVN_MODE\" > /tmp/_unpatched_baseline.log 2>&1\n"
            "        UNPATCHED_RC=$?\n"
            "        if [ $UNPATCHED_RC -ne 0 ] && [ \"$MVN_MODE\" = \"-o\" ] && grep -qE \"Missing:|offline|not been downloaded|Could not find artifact|Could not resolve|SurefireBooterForkException|org\\.apache\\.maven\\.surefire\" /tmp/_unpatched_baseline.log; then\n"
            "          run_baseline_test \"\" > /tmp/_unpatched_baseline.log 2>&1\n"
            "          UNPATCHED_RC=$?\n"
            "        fi\n"
            "        printf '%s' \"$CACHE_KEY\" > /tmp/_unpatched_key\n"
            "        printf '%s' \"$UNPATCHED_RC\" > /tmp/_unpatched_rc\n"
            "      fi\n"
            "      echo '=== PATCHED_BASELINE_START ==='\n"
            "      cat /tmp/_baseline_test.log\n"
            "      echo '=== PATCHED_BASELINE_END ==='\n"
            "      echo \"=== UNPATCHED_BASELINE_RC=$(cat /tmp/_unpatched_rc 2>/dev/null || echo 1) ===\"\n"
            "      echo '=== UNPATCHED_BASELINE_START ==='\n"
            "      cat /tmp/_unpatched_baseline.log 2>/dev/null || true\n"
            "      echo '=== UNPATCHED_BASELINE_END ==='\n"
            "      exit 99\n"
            "    fi\n"
            "    set -e\n"
            "  fi\n"
            "fi\n"
        )
        res = subprocess.run(
            ["docker", "exec", container_name, "bash", "-lc", compile_script],
            capture_output=True,
            text=True,
            timeout=600,
        )
        if res.returncode == 0:
            return True, ""

        if res.returncode == 99:
            patched_log = PatchSynthesizer._extract_marker_block(
                res.stdout, "=== PATCHED_BASELINE_START ===", "=== PATCHED_BASELINE_END ==="
            )
            unpatched_log = PatchSynthesizer._extract_marker_block(
                res.stdout, "=== UNPATCHED_BASELINE_START ===", "=== UNPATCHED_BASELINE_END ==="
            )
            rc_m = re.search(r"=== UNPATCHED_BASELINE_RC=(\d+) ===", res.stdout)
            unpatched_rc = int(rc_m.group(1)) if rc_m else 1
            has_new, new_failures = PatchSynthesizer._has_new_baseline_regressions(
                patched_log, unpatched_log, unpatched_rc
            )
            if not has_new:
                return True, ""
            p_lines = patched_log.splitlines()
            tail = PatchSynthesizer._format_compile_error_lines(p_lines, limit=40)
            prefix = (
                f"Newly introduced baseline test failure(s): {', '.join(new_failures)}\n"
                if new_failures
                else ""
            )
            return False, prefix + "\n".join(tail)

        combined = (res.stdout + "\n" + res.stderr).splitlines()
        tail = PatchSynthesizer._format_compile_error_lines(combined, limit=50)
        return False, "\n".join(tail)

    @staticmethod
    def _format_compile_error_lines(lines: List[str], limit: int = 50) -> List[str]:
        """
        Extracts compiler diagnostic blocks with surrounding context across Maven (`[ERROR]`),
        javac (`Foo.java:12: error:`), ECJ/Ant (`1. ERROR in ...` / `Compile errors:`),
        and Gradle (`> Compilation failed` / `Task :... FAILED`), keeping multi-line
        type-mismatch explanations intact rather than collapsing to `BUILD FAILED`.
        """
        ecj_re = re.compile(r"^\s*(?:\[[^\]]+\]\s*)?\d+\.\s+ERROR\s+in\s+")
        javac_re = re.compile(r"(?:\.java|\.kt):\d+(?::\d+)?:\s*error:")
        gradle_re = re.compile(r"^\s*(?:>?\s*Task\s+:\S+\s+FAILED|>\s*Compilation failed)")
        maven_boilerplate_re = re.compile(
            r"^\s*\[ERROR\]\s*(?:$|To see the full stack trace|Re-run Maven using|For more information about the errors|Please refer to |\[Help \d+\]|-> \[Help \d+\])"
        )

        selected_indices: Set[int] = set()
        for idx, ln in enumerate(lines):
            stripped = ln.strip()
            if maven_boilerplate_re.match(ln):
                continue
            is_compiler_header = (
                stripped == "Compile errors:"
                or bool(ecj_re.match(ln))
                or bool(javac_re.search(ln))
                or ln.lstrip().startswith("error:")
            )
            if is_compiler_header:
                for j in range(max(0, idx - 1), min(len(lines), idx + 6)):
                    if not maven_boilerplate_re.match(lines[j]):
                        selected_indices.add(j)
            elif "[ERROR]" in ln or gradle_re.match(ln):
                selected_indices.add(idx)

        if selected_indices:
            extracted = [lines[i] for i in sorted(selected_indices)]
            return extracted[-limit:]

        failed_lines = [ln for ln in lines if "FAILED" in ln or "error:" in ln.lower()]
        if failed_lines:
            return failed_lines[-limit:]
        return lines[-limit:]

    @staticmethod
    def _extract_marker_block(text: str, start_marker: str, end_marker: str) -> str:
        lines = text.splitlines()
        start_idx: Optional[int] = None
        for idx, ln in enumerate(lines):
            if ln.strip() == start_marker:
                start_idx = idx + 1
            elif start_idx is not None and ln.strip() == end_marker:
                return "\n".join(lines[start_idx:idx])
        return ""

    @staticmethod
    def _extract_failing_test_ids(maven_log: str) -> Tuple[List[str], bool]:
        """Extracts normalized `ClassName.methodName` failing test IDs across Maven Surefire and Gradle."""
        tests_executed = (
            "Tests run:" in maven_log
            or "tests completed" in maven_log
            or bool(re.search(r">\s+\S+\s+FAILED\b", maven_log))
        )
        failures: set[str] = set()
        summary_re = re.compile(
            r"^\[ERROR\]\s+(?:Run\s+\d+:\s+)?(?:[a-z_][a-z0-9_]*\.)*([A-Z][A-Za-z0-9_$]*\.[A-Za-z0-9_$]+)(?:\[[^\]]+\])?(?::\d+)?(?:\s|->|$|»)"
        )
        detail_re = re.compile(
            r"^\[ERROR\]\s+(?:[a-z_][a-z0-9_]*\.)*([A-Z][A-Za-z0-9_$]*\.[A-Za-z0-9_$]+)(?:\[[^\]]+\])?\s+Time elapsed:.*<<<\s*(?:FAILURE|ERROR)!"
        )
        gradle_re = re.compile(
            r"^(?:[a-z_][a-z0-9_]*\.)*([A-Z][A-Za-z0-9_$]*)\s*>\s*([A-Za-z0-9_$]+)(?:\([^\)]*\)|\[[^\]]*\])?\s+FAILED$"
        )
        for raw_ln in maven_log.splitlines():
            ln = raw_ln.strip()
            dm = detail_re.match(ln)
            if dm:
                failures.add(dm.group(1))
                continue
            sm = summary_re.match(ln)
            if sm:
                failures.add(sm.group(1))
                continue
            gm = gradle_re.match(ln)
            if gm:
                failures.add(f"{gm.group(1)}.{gm.group(2)}")
        return sorted(failures), tests_executed

    @classmethod
    def _has_new_baseline_regressions(
        cls,
        patched_log: str,
        unpatched_log: str,
        unpatched_rc: int,
    ) -> Tuple[bool, List[str]]:
        """
        Compares patched vs unpatched `base_commit` baseline test output so pre-existing
        environment/JDK test failures or missing test-runner plugins do not trigger false Stage-2 retries.
        """
        patched_failures, patched_ran = cls._extract_failing_test_ids(patched_log)
        if unpatched_rc == 0:
            return True, patched_failures

        unpatched_failures, unpatched_ran = cls._extract_failing_test_ids(unpatched_log)
        runner_crash_re = re.compile(
            r"SurefireBooterForkException|ClassNotFoundException:\s+org\.apache\.maven\.surefire\."
        )
        both_runner_crashed = (
            not patched_failures
            and not unpatched_failures
            and bool(runner_crash_re.search(patched_log))
            and bool(runner_crash_re.search(unpatched_log))
        )
        if both_runner_crashed or (not patched_ran and not unpatched_ran):
            # Test runner itself (e.g. missing offline surefire plugin/provider on base_commit) failed identically;
            # `test-compile` + Checkstyle already passed above.
            return False, []
        if patched_ran and not unpatched_ran:
            return True, patched_failures
        if not patched_failures:
            return True, []

        new_failures = sorted(set(patched_failures) - set(unpatched_failures))
        return bool(new_failures), new_failures
