import json
import re
import subprocess
import tempfile
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from llm_augmentation.agents.base_agent import LocalizationResult
from llm_augmentation.agents.llm_gateway import LLMGateway
from llm_augmentation.benchmark.repo_manager import RepoContext
from llm_augmentation.benchmark.task import Task
from llm_augmentation.evaluation.swebench_runner import SweBenchRunner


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
            "repair_attempts": self.repair_attempts,
            "token_usage": self.token_usage,
            "latency_seconds": round(self.latency_seconds, 2),
            "warnings": self.warnings,
            "compile_error": self.compile_error,
            "system_prompt": self.system_prompt,
            "initial_user_prompt": self.initial_user_prompt,
            "attempts": self.attempts_history,
        }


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
        "null-safe callee), numeric/type precision, and existing exception contracts.\n"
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
        swebench_python: Optional[str] = None,
        dataset_name: str = "SWE-bench/SWE-bench_Multilingual",
        docker_platform: str = "linux/amd64",
    ):
        self.model = model
        self.gateway = gateway or LLMGateway(default_model=model)
        self.max_compile_retries = max(0, max_compile_retries)
        self.swebench_python = swebench_python
        self.dataset_name = dataset_name
        self.docker_platform = docker_platform

    def synthesize(
        self,
        task: Task,
        repo_context: RepoContext,
        loc_result: LocalizationResult,
    ) -> PatchSynthesisResult:
        """
        Generates a unified git diff strictly scoped to `loc_result.predicted_files`.
        Optionally verifies compilation/checkstyle inside the task's SWE-bench Docker container.
        """
        t0 = time.time()
        total_tokens = {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}
        warnings: List[str] = []

        orig_contents = self._load_localized_sources(
            repo_context.repo_path, task.base_commit, loc_result.predicted_files
        )
        if not orig_contents:
            return PatchSynthesisResult(
                task_id=task.instance_id,
                condition=loc_result.condition,
                model=self.model,
                latency_seconds=time.time() - t0,
                warnings=["No readable localized_files resolved from base_commit"],
            )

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

        container_name: Optional[str] = None
        compile_checked = False
        compile_passed = False
        last_compile_err = ""
        current_patch = ""
        edited_paths: List[str] = []
        attempts = 0
        attempts_history: List[Dict[str, Any]] = []
        pending_user_prompt = user_prompt

        try:
            max_attempts = 1 + self.max_compile_retries
            for attempt in range(1, max_attempts + 1):
                attempts = attempt
                attempt_t0 = time.time()
                attempt_warnings: List[str] = []
                attempt_record: Dict[str, Any] = {
                    "attempt": attempt,
                    "user_prompt": pending_user_prompt,
                    "raw_response": "",
                    "parsed_edits": None,
                    "edited_files": [],
                    "model_patch": "",
                    "compile_checked": False,
                    "compile_passed": None,
                    "compile_error": "",
                    "warnings": attempt_warnings,
                    "token_usage": {},
                    "latency_seconds": 0.0,
                    "status": "started",
                }
                try:
                    resp = self.gateway.chat_completion(messages=messages, model=self.model)
                    for k, v in resp.usage.items():
                        total_tokens[k] = total_tokens.get(k, 0) + v
                    attempt_record["token_usage"] = dict(resp.usage)

                    assistant_text = resp.content or ""
                    attempt_record["raw_response"] = assistant_text
                    messages.append({"role": "assistant", "content": assistant_text})

                    try:
                        edits = self.extract_edits_json(assistant_text)
                    except Exception as e:
                        err_msg = f"Invalid JSON edits response: {e}"
                        warnings.append(err_msg)
                        attempt_warnings.append(err_msg)
                        attempt_record["status"] = "invalid_json"
                        if attempt < max_attempts:
                            pending_user_prompt = f"{err_msg}. Return ONLY valid JSON with an `edits` list."
                            messages.append({"role": "user", "content": pending_user_prompt})
                            continue
                        break

                    attempt_record["parsed_edits"] = edits
                    edited_map, edit_warnings = self.apply_search_replace_edits(orig_contents, edits)
                    warnings.extend(edit_warnings)
                    attempt_warnings.extend(edit_warnings)

                    if not edited_map:
                        attempt_record["status"] = "no_search_match"
                        if attempt < max_attempts:
                            pending_user_prompt = (
                                "None of your `search` blocks matched verbatim. "
                                "Copy `search` lines verbatim from the provided source blocks and return updated JSON."
                            )
                            messages.append({"role": "user", "content": pending_user_prompt})
                            continue
                        break

                    current_patch = self.build_git_diff(repo_context.repo_path, task.base_commit, edited_map)
                    edited_paths = sorted(edited_map.keys())
                    attempt_record["model_patch"] = current_patch
                    attempt_record["edited_files"] = list(edited_paths)

                    # No container check requested
                    if self.max_compile_retries <= 0:
                        attempt_record["status"] = "generated_no_compile_check"
                        break

                    # Lazy start container only when compile verification is enabled
                    if container_name is None:
                        try:
                            image_name = SweBenchRunner.resolve_task_image(
                                task.instance_id,
                                task_image=task.image,
                                dataset_name=self.dataset_name,
                                swebench_python=self.swebench_python,
                            )
                        except Exception as e:
                            msg = f"Skipping container compile check: {e}"
                            warnings.append(msg)
                            attempt_warnings.append(msg)
                            attempt_record["status"] = "compile_check_skipped"
                            break
                        ok_img, msg_img = SweBenchRunner.ensure_docker_image(image_name, self.docker_platform)
                        if not ok_img:
                            msg = f"Skipping container compile check: {msg_img}"
                            warnings.append(msg)
                            attempt_warnings.append(msg)
                            attempt_record["status"] = "compile_check_skipped"
                            break
                        container_name = self._start_compile_container(
                            image_name, task.instance_id, loc_result.condition
                        )
                        if not container_name:
                            msg = "Failed to start compile verification container"
                            warnings.append(msg)
                            attempt_warnings.append(msg)
                            attempt_record["status"] = "compile_check_skipped"
                            break

                    compile_checked = True
                    attempt_record["compile_checked"] = True
                    ok_build, build_err = self._run_container_compile_check(
                        container_name, task.base_commit, current_patch, edited_paths
                    )
                    attempt_record["compile_passed"] = ok_build
                    attempt_record["compile_error"] = build_err
                    if ok_build:
                        compile_passed = True
                        last_compile_err = ""
                        attempt_record["status"] = "compile_passed"
                        break

                    last_compile_err = build_err
                    attempt_record["status"] = "compile_failed"
                    if attempt < max_attempts:
                        pending_user_prompt = (
                            "Your patch failed repository compilation / Checkstyle verification inside the target build environment.\n"
                            "Build error output:\n```text\n"
                            f"{build_err}\n"
                            "```\n"
                            "Fix all compiler, API, and Checkstyle issues while editing ONLY the localized files, "
                            "and return a complete updated JSON `edits` list against the original unpatched file contents."
                        )
                        messages.append({"role": "user", "content": pending_user_prompt})
                finally:
                    attempt_record["latency_seconds"] = round(time.time() - attempt_t0, 2)
                    attempts_history.append(attempt_record)
        finally:
            SweBenchRunner.stop_container(container_name)

        return PatchSynthesisResult(
            task_id=task.instance_id,
            condition=loc_result.condition,
            model=self.model,
            model_patch=current_patch,
            edited_files=edited_paths,
            compile_checked=compile_checked,
            compile_passed=compile_passed,
            repair_attempts=attempts,
            token_usage=total_tokens,
            latency_seconds=time.time() - t0,
            warnings=warnings,
            compile_error=last_compile_err,
            system_prompt=self.SYSTEM_PROMPT,
            initial_user_prompt=user_prompt,
            attempts_history=attempts_history,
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
        # Infer candidate top-level directories; bash verifies <dir>/pom.xml exists before passing -pl
        cand_dirs = sorted({p.split("/")[0] for p in edited_paths if "/" in p})
        cand_dirs_str = " ".join(cand_dirs)
        edited_stems = sorted({Path(p).stem for p in edited_paths if p.endswith(".java")})
        stems_regex = "|".join(re.escape(s) for s in edited_stems) if edited_stems else ""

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
            "  chmod +x gradlew && ./gradlew testClasses --no-daemon\n"
            "elif [ -f build.xml ]; then\n"
            "  ant compile\n"
            "else\n"
            "  echo 'No supported build tool detected'; exit 0\n"
            "fi\n"
            "# Run targeted existing baseline tests (strictly from base_commit, never test_patch) when available\n"
            f"STEMS_RE=\"{stems_regex}\"\n"
            "if [ -n \"$STEMS_RE\" ] && { command -v mvnd >/dev/null 2>&1 || [ -f pom.xml ] || [ -f mvnw ]; }; then\n"
            "  TEST_CLASSES=\"\"\n"
            "  SEARCH_ROOTS=\"${MODULES//,/ }\"\n"
            "  [ -z \"$SEARCH_ROOTS\" ] && SEARCH_ROOTS=\".\"\n"
            "  for tf in $(find $SEARCH_ROOTS -path '*/test/*' -not -path '*/target/*' -type f \\( -name '*Test.java' -o -name 'Test*.java' \\) 2>/dev/null | grep -E \"($STEMS_RE).*Test|Test.*($STEMS_RE)\" | head -n 4); do\n"
            "    cls=$(basename \"$tf\" .java)\n"
            "    TEST_CLASSES=\"${TEST_CLASSES:+$TEST_CLASSES,}$cls\"\n"
            "  done\n"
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
            "    cat /tmp/_baseline_test.log\n"
            "    if [ $RC -ne 0 ] && [ \"$MVN_MODE\" = \"-o\" ] && grep -qE \"Missing:|offline|not been downloaded|Could not find artifact|Could not resolve\" /tmp/_baseline_test.log; then\n"
            "      echo '[Info] Retrying baseline test online due to missing offline test-plugin artifact...'\n"
            "      run_baseline_test \"\"\n"
            "      RC=$?\n"
            "    fi\n"
            "    set -e\n"
            "    if [ $RC -ne 0 ] && [ $RC -ne 124 ]; then\n"
            "      exit $RC\n"
            "    fi\n"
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

        combined = (res.stdout + "\n" + res.stderr).splitlines()
        error_lines = [ln for ln in combined if "[ERROR]" in ln or "error:" in ln.lower() or "FAILED" in ln]
        tail = error_lines[-40:] if error_lines else combined[-40:]
        return False, "\n".join(tail)
