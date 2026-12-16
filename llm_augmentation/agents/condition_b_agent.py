import hashlib
import json
import re
import time
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Set, Tuple
from pathlib import Path

from llm_augmentation.benchmark.task import Task
from llm_augmentation.benchmark.repo_manager import RepoContext
from llm_augmentation.mcp.sootup_runner import SootUpContainerRunner
from llm_augmentation.tools.source_tools import SOURCE_TOOLS, SourceToolsExecutor
from .base_agent import BaseAgent, LocalizationResult
from .llm_gateway import LLMGateway

class ConditionBAgent(BaseAgent):
    """
    Condition B: Precomputed Static Injection (Ahead-of-Time).
    Queries SootUp beforehand and injects bytecode facts (hierarchy, Jimple IR, allocations)
    directly into the initial prompt context, and allows the model to inspect source code.
    """

    SYSTEM_PROMPT = """You are an expert Java program analysis and defect localization system.
You are provided with a real-world bug description AND deterministic static analysis facts extracted from the compiled Java bytecode using the SootUp framework.

You have access to repository source code inspection and navigation tools:
- find_files: Finds files matching a glob pattern (e.g. '*Handler*.java', '*Adapter*.java').
- list_directory: Lists directory layout and packages (e.g. 'src/main/java' or empty for repository root).
- search_source_code: Searches the codebase for keywords, classes, method names, or regex patterns.
- read_source_file: Reads line ranges from Java source files in the repository.

Pay close attention to the bytecode static analysis facts (e.g., class hierarchies, overriding subclasses across outer files, invocation containers, and allocation sites).
Do not ignore static evidence. Use the source code inspection tools to verify the exact faulty lines and methods.

CRITICAL MULTI-FILE INSTRUCTION:
Real-world Java defects frequently span multiple files (e.g., companion subclasses, overloaded/shared API callers, utility/helper methods and their upstream callers, or factory methods instantiating inner/anonymous classes in separate outer classes).
When the static bytecode facts indicate subclasses/implementations or matching invocation/allocation sites in OTHER declaring outer files/containers (`Declaring outer files/classes:`, `Containers summary:`, or `Container sites overview:`), you MUST inspect ALL relevant companion files, helper/utility files, and upstream callers shown in those summaries using read_source_file.
Pay special attention when the issue notes other places may share the same faulty API call (check all containers matching that callee in `Container sites overview:`—including anonymous/inner helpers annotated `(via ...)`—plus their callers). Do not assume single-file defects when inheritance links, parallel implementations, or utility/caller pipelines exist in other files.

Your final response MUST conclude with a JSON block in the following exact format:
```json
{
  "localized_files": ["path/to/FaultyFile1.java", "path/to/FaultyFile2.java"],
  "localized_classes": ["fully.qualified.ClassName1", "fully.qualified.ClassName2"],
  "localized_methods": ["fully.qualified.ClassName1.methodName1", "fully.qualified.ClassName2.methodName2"],
  "localized_lines": {
    "path/to/FaultyFile1.java": [123, 124],
    "path/to/FaultyFile2.java": [200, 205]
  },
  "root_cause_explanation": "Detailed explanation of the technical failure mechanism"
}
```
"""

    FACTS_CACHE_SCHEMA_VERSION = 3

    def __init__(
        self,
        model: str = "gpt-oss-120b",
        gateway: Optional[LLMGateway] = None,
        sootup_engine_dir: Optional[Path | str] = None,
        max_iterations: int = 5,
        refresh_facts: bool = False,
        precomputed_facts_dir: Optional[Path | str] = None,
    ):
        super().__init__(model=model)
        self.gateway = gateway or LLMGateway(default_model=model)
        self.sootup_engine_dir = Path(sootup_engine_dir) if sootup_engine_dir else Path(__file__).resolve().parent.parent.parent / "sootup_engine"
        self.max_iterations = max_iterations
        self.refresh_facts = refresh_facts
        default_facts_dir = Path(__file__).resolve().parent.parent.parent / "datasets" / "precomputed_facts"
        self.precomputed_facts_dir = Path(precomputed_facts_dir) if precomputed_facts_dir else default_facts_dir

    def run(self, task: Task, repo_context: RepoContext) -> LocalizationResult:
        start_time = time.time()
        tool_traces: List[Dict[str, Any]] = []
        total_tokens = {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}

        # 1. Extract Ahead-of-Time static facts using SootUp
        print("  -> [Condition B] Extracting precomputed SootUp static facts...", flush=True)
        static_facts = self._extract_aot_static_facts(task, repo_context)

        user_content = f"""### Target Repository: {task.repo}
### Base Commit: {task.base_commit}

### Problem Statement:
{task.problem_statement}

### Deterministic Static Analysis Facts (SootUp Bytecode Extractor):
{static_facts}

### Task Instructions:
Analyze the Java source code and the deterministic SootUp static analysis facts above.
Use the repository navigation and inspection tools (find_files, list_directory, search_source_code, read_source_file) to inspect the relevant classes, methods, and line ranges.
Identify all root-cause bug locations, including multi-file links, polymorphic dispatches, and anonymous classes.
Produce your localization diagnosis in the required JSON format.
"""

        messages: List[Dict[str, Any]] = [
            {"role": "system", "content": self.SYSTEM_PROMPT},
            {"role": "user", "content": user_content}
        ]

        final_content = ""
        iteration = 0

        while iteration < self.max_iterations:
            iteration += 1
            print(f"  -> [Condition B] Turn {iteration}/{self.max_iterations}: Consulting model...", flush=True)

            resp = self.gateway.chat_completion(
                messages=messages,
                tools=SOURCE_TOOLS,
                model=self.model
            )

            for k, v in resp.usage.items():
                total_tokens[k] = total_tokens.get(k, 0) + v

            if resp.tool_calls:
                tool_names = [tc.name for tc in resp.tool_calls]
                print(f"  -> [Condition B] Model requested {len(resp.tool_calls)} tool call(s): {tool_names}", flush=True)

                assistant_msg: Dict[str, Any] = {
                    "role": "assistant",
                    "content": resp.content or "",
                    "tool_calls": [
                        {
                            "id": tc.id,
                            "type": "function",
                            "function": {
                                "name": tc.name,
                                "arguments": json.dumps(tc.arguments)
                            }
                        }
                        for tc in resp.tool_calls
                    ]
                }
                messages.append(assistant_msg)

                for tc in resp.tool_calls:
                    t_call_start = time.time()
                    print(f"  -> [Condition B] Executing source tool '{tc.name}' with args {tc.arguments}...", flush=True)
                    tool_result = SourceToolsExecutor.execute(tc.name, tc.arguments, repo_context.repo_path)
                    t_duration = time.time() - t_call_start

                    tool_traces.append({
                        "iteration": iteration,
                        "tool": tc.name,
                        "arguments": tc.arguments,
                        "result_snippet": tool_result[:500] if tool_result else "",
                        "duration_seconds": round(t_duration, 3)
                    })

                    messages.append({
                        "role": "tool",
                        "tool_call_id": tc.id,
                        "name": tc.name,
                        "content": tool_result
                    })
            else:
                final_content = resp.content or ""
                print(f"  -> [Condition B] Model produced final diagnosis.", flush=True)
                break

        if not final_content:
            print(f"  -> [Condition B] Synthesizing final diagnosis JSON...", flush=True)
            messages.append({
                "role": "user",
                "content": (
                    "All tool iterations are exhausted. You cannot make any more tool calls. "
                    "You MUST output your final structured diagnosis JSON right now in the required format:\n"
                    "```json\n"
                    "{\n"
                    '  "localized_files": ["path/to/FaultyFile.java"],\n'
                    '  "localized_classes": ["fully.qualified.ClassName"],\n'
                    '  "localized_methods": ["fully.qualified.ClassName.methodName"],\n'
                    '  "localized_lines": {\n'
                    '    "path/to/FaultyFile.java": [123, 124]\n'
                    '  },\n'
                    '  "root_cause_explanation": "Detailed explanation of the technical failure mechanism"\n'
                    "}\n"
                    "```"
                )
            })
            synth_resp = self.gateway.chat_completion(
                messages=messages,
                tools=None,
                model=self.model
            )
            for k, v in synth_resp.usage.items():
                total_tokens[k] = total_tokens.get(k, 0) + v
            final_content = synth_resp.content or ""

        duration = time.time() - start_time
        parsed_json = self.extract_json_diagnosis(final_content)

        return LocalizationResult(
            task_id=task.instance_id,
            condition="B",
            model=self.model,
            predicted_files=parsed_json.get("localized_files", []),
            predicted_classes=parsed_json.get("localized_classes", []),
            predicted_methods=parsed_json.get("localized_methods", []),
            predicted_lines=parsed_json.get("localized_lines", {}),
            root_cause_explanation=parsed_json.get("root_cause_explanation", ""),
            raw_output=final_content,
            system_prompt=self.SYSTEM_PROMPT,
            initial_user_prompt=user_content,
            tool_calls_count=len(tool_traces),
            tool_calls_trace=tool_traces,
            token_usage=total_tokens,
            latency_seconds=duration
        )

    @staticmethod
    def _compute_manifest_sha256(repo_context: RepoContext) -> Optional[str]:
        if repo_context.manifest_path and Path(repo_context.manifest_path).is_file():
            return hashlib.sha256(Path(repo_context.manifest_path).read_bytes()).hexdigest()
        return None

    def _validate_cached_facts(
        self,
        precomputed_file: Path,
        meta_file: Path,
        task: Task,
        repo_context: RepoContext,
        manifest_sha256: Optional[str],
    ) -> Tuple[Optional[str], str]:
        """
        Validates cached Condition B facts against task.base_commit, compilation manifest,
        and content digest. Returns `(content, reason)` where `content` is None if invalid.
        """
        if not precomputed_file.is_file():
            return None, "cache missing"
        if not meta_file.is_file():
            return None, "missing sidecar metadata"

        try:
            meta = json.loads(meta_file.read_text(encoding="utf-8"))
            content = precomputed_file.read_text(encoding="utf-8").strip()
        except Exception as e:
            return None, f"unreadable cache ({e})"

        if not content or content.startswith("[No") or content.startswith("[Error"):
            return None, "empty or error facts content"
        if meta.get("schema_version") != self.FACTS_CACHE_SCHEMA_VERSION:
            return None, "schema_version mismatch"
        if meta.get("task_id") != task.instance_id:
            return None, "task_id mismatch"
        if meta.get("base_commit") != task.base_commit:
            return None, "base_commit mismatch"
        if repo_context.current_commit and meta.get("verified_head_commit") not in ("", None, repo_context.current_commit):
            return None, "verified_head_commit mismatch"
        if manifest_sha256 is not None:
            if meta.get("manifest_sha256") != manifest_sha256:
                return None, "compilation manifest_sha256 mismatch"
        else:
            if meta.get("manifest_sha256") is not None or meta.get("target_classes_arg") != repo_context.target_classes_arg:
                return None, "target_classes_arg mismatch"

        expected_sha = hashlib.sha256(content.encode("utf-8")).hexdigest()
        if meta.get("facts_sha256") != expected_sha:
            return None, "facts_sha256 mismatch"

        return content, "ok"

    def get_facts_paths(self, task: Task) -> Tuple[Path, Path]:
        """
        Returns `(facts_txt_path, meta_json_path)` grouped inside `{precomputed_facts_dir}/{repo_slug}/`.
        """
        repo_slug = (task.repo or "").strip().replace("/", "__")
        target_dir = (self.precomputed_facts_dir / repo_slug) if repo_slug else self.precomputed_facts_dir
        return (
            target_dir / f"{task.instance_id}.txt",
            target_dir / f"{task.instance_id}.meta.json",
        )

    def _extract_aot_static_facts(self, task: Task, repo_context: RepoContext) -> str:
        """
        Loads precomputed Ahead-of-Time (AOT) static analysis facts for Condition B.
        Validates cached facts in datasets/precomputed_facts/{repo_slug}/{task_id}.txt + .meta.json
        against `task.base_commit` and `repo_context.manifest_path`.
        Never reuses unvalidated or failed-build caches.
        """
        if not repo_context.is_compilable or not repo_context.target_classes_dirs:
            return "[No compiled bytecode target/classes available for static fact extraction.]"

        precomputed_file, meta_file = self.get_facts_paths(task)
        manifest_sha256 = self._compute_manifest_sha256(repo_context)

        if not self.refresh_facts:
            cached_content, reason = self._validate_cached_facts(
                precomputed_file, meta_file, task, repo_context, manifest_sha256
            )
            if cached_content is not None:
                return cached_content
            if precomputed_file.exists():
                print(
                    f"  -> [Condition B] Invalidating stale/unverified facts for {task.instance_id} ({reason}); regenerating...",
                    flush=True,
                )
        else:
            print(f"  -> [Condition B] Force-refreshing static facts for {task.instance_id} via SootUp...", flush=True)

        facts = (self._run_offline_sootup_extractor(task, repo_context) or "").strip()
        if facts and not facts.startswith("["):
            try:
                precomputed_file.parent.mkdir(parents=True, exist_ok=True)
                runner = SootUpContainerRunner(self.sootup_engine_dir.resolve())
                meta_payload = {
                    "schema_version": self.FACTS_CACHE_SCHEMA_VERSION,
                    "task_id": task.instance_id,
                    "base_commit": task.base_commit,
                    "verified_head_commit": repo_context.current_commit or task.base_commit,
                    "manifest_sha256": manifest_sha256,
                    "build_system": repo_context.build_system,
                    "jdk_version": repo_context.jdk_version,
                    "sootup_docker_image": runner.docker_image,
                    "target_classes_arg": repo_context.target_classes_arg,
                    "facts_sha256": hashlib.sha256(facts.encode("utf-8")).hexdigest(),
                    "created_at_utc": datetime.now(timezone.utc).isoformat(),
                }
                precomputed_file.write_text(facts, encoding="utf-8")
                meta_file.write_text(json.dumps(meta_payload, indent=2), encoding="utf-8")
                print(f"  -> [Condition B] Successfully saved verified facts + metadata to {precomputed_file.name}", flush=True)
            except Exception as e:
                print(f"  -> [Condition B] Warning: Failed to write refreshed facts to disk: {e}", flush=True)
        elif meta_file.exists():
            meta_file.unlink(missing_ok=True)

        return facts if facts else "[No matching static facts extracted for identified types.]"

    def _run_offline_sootup_extractor(self, task: Task, repo_context: RepoContext) -> str:
        """
        Invokes the standalone Java SootUpAnalyzer CLI in batch mode inside a Java 17 Docker
        container to extract static facts (completely decoupled from MCP / JSON-RPC).
        Uses a tiered section budget so hierarchies, subclass summaries, and cross-file
        invocations are never truncated by verbose Jimple bodies.
        """
        engine_dir = self.sootup_engine_dir.resolve()
        runner = SootUpContainerRunner(engine_dir)

        try:
            runner.ensure_ready()
            mounts, mapped_target_dir, mapped_libs, mapped_runtime = runner.prepare_mounts_and_paths(
                target_dirs=repo_context.target_classes_dirs,
                library_paths=repo_context.dependency_jars,
                runtime_paths=repo_context.runtime_artifacts,
                cache_dir=repo_context.cache_dir,
                runtime_dir=repo_context.runtime_dir,
            )
            if not mapped_target_dir:
                return "[No compiled bytecode target/classes available for static fact extraction.]"

            prod_classes = (
                self._map_production_classes(repo_context.repo_path)
                if repo_context.repo_path and repo_context.repo_path.exists()
                else {}
            )
            all_prod_fqdns = {fq for fqs in prod_classes.values() for fq in fqs}

            (
                classes_to_query,
                methods_to_query,
                explicit_call_specs,
            ) = self._identify_target_elements(task, repo_context, prod_classes)

            hierarchy_facts: List[str] = []
            invocation_facts: List[str] = []
            allocation_facts: List[str] = []
            method_facts: List[str] = []

            seen_hierarchy_targets: Set[str] = set()
            seen_inv_queries: Set[Tuple[str, str, str]] = set()
            discovered_inner_subclasses: List[str] = []
            extra_base_classes: List[str] = []

            primary_method = methods_to_query[0] if methods_to_query else ""

            with runner.open_batch_session(
                mounts=mounts,
                mapped_target_dir=mapped_target_dir,
                mapped_library_paths=mapped_libs,
                mapped_runtime_paths=mapped_runtime,
            ) as session:
                def _query_hierarchy_and_collect(target_cls: str) -> None:
                    if target_cls in seen_hierarchy_targets:
                        return
                    seen_hierarchy_targets.add(target_cls)
                    clean_h = session.query("hierarchy", target_cls, primary_method)
                    if "Class not found in view" in clean_h:
                        return
                    if "Subclasses:" in clean_h or "Superclasses:" in clean_h or "Implementing Classes:" in clean_h:
                        # Avoid duplicating singular base-class hierarchy if already collected
                        if target_cls.endswith("s") and any(
                            f"Subclasses of base class '{seen}'" in clean_h
                            for seen in seen_hierarchy_targets
                        ):
                            pass
                        else:
                            hierarchy_facts.append(self._cap_block_lines(clean_h, max_lines=28))

                        for sc in re.findall(r"^\s+-\s+([a-zA-Z0-9_$.]+)", clean_h, flags=re.MULTILINE):
                            if "$" in sc and not sc.endswith("$*") and sc not in discovered_inner_subclasses:
                                discovered_inner_subclasses.append(sc)
                            elif (
                                sc in all_prod_fqdns
                                and sc not in classes_to_query
                                and sc not in seen_hierarchy_targets
                                and sc not in extra_base_classes
                            ):
                                # Capture project-local superclass/interface names
                                if "Superclasses:" in clean_h or "Implemented Interfaces:" in clean_h:
                                    extra_base_classes.append(sc)

                # 1. Hierarchies for primary candidates
                for cls in classes_to_query:
                    _query_hierarchy_and_collect(cls)

                # Also query project-local superclasses/interfaces discovered via SootUp
                for base_cls in extra_base_classes[:2]:
                    _query_hierarchy_and_collect(base_cls)

                # 2. Explicit Class.method[(ArgType)] invocations mentioned in the problem statement
                for call_cls, call_meth, sig_filter in explicit_call_specs:
                    key = (call_cls, call_meth, sig_filter)
                    if key in seen_inv_queries:
                        continue
                    seen_inv_queries.add(key)
                    clean_inv = session.query("find-invocations", call_cls, call_meth, "", sig_filter)
                    if "Match Found:" in clean_inv and "No invocation sites" not in clean_inv:
                        invocation_facts.append(self._cap_block_lines(clean_inv, max_lines=36))

                # Global invocations for candidate methods across the repository
                for meth in methods_to_query:
                    key = ("*", meth, "")
                    if key in seen_inv_queries:
                        continue
                    seen_inv_queries.add(key)
                    clean_inv = session.query("find-invocations", "*", meth)
                    if "Match Found:" in clean_inv and "No invocation sites" not in clean_inv:
                        invocation_facts.append(self._cap_block_lines(clean_inv, max_lines=36))

                # 2b. 1-hop (+ intra-class wrapper) caller expansion on helper/utility classes discovered in Container sites overview
                hop_targets = self._extract_followup_caller_targets(
                    invocation_facts, classes_to_query=classes_to_query, max_targets=3
                )
                for idx_hop, (hop_cls, hop_meth) in enumerate(hop_targets):
                    key = (hop_cls, hop_meth, "")
                    if key not in seen_inv_queries:
                        seen_inv_queries.add(key)
                        clean_hop = session.query("find-invocations", hop_cls, hop_meth)
                        if "Match Found:" in clean_hop and "No invocation sites" not in clean_hop:
                            invocation_facts.append(self._cap_block_lines(clean_hop, max_lines=30))

                    # If a helper's callers are purely internal wrapper methods in the same outer class
                    # (e.g. fooIterator called by foo), follow 1 intra-class step immediately to surface external callers.
                    if idx_hop < 2:
                        wrapper_targets = self._extract_intraclass_wrappers(invocation_facts, hop_cls, hop_meth)
                        for wrap_cls, wrap_meth in wrapper_targets[:2]:
                            wkey = (wrap_cls, wrap_meth, "")
                            if wkey in seen_inv_queries:
                                continue
                            seen_inv_queries.add(wkey)
                            clean_wrap = session.query("find-invocations", wrap_cls, wrap_meth)
                            if "Match Found:" in clean_wrap and "No invocation sites" not in clean_wrap:
                                invocation_facts.append(self._cap_block_lines(clean_wrap, max_lines=30))

                # 3. Allocations for top classes + discovered base abstractions
                alloc_targets = list(dict.fromkeys(classes_to_query + extra_base_classes[:2]))
                for cls in alloc_targets[:3]:
                    clean_a = session.query("find-allocations", cls)
                    if "Match Found:" in clean_a:
                        allocation_facts.append(self._cap_block_lines(clean_a, max_lines=18))

                # 4. Targeted method inspection (keep concise Jimple slices)
                inspected_count = 0
                for cls in classes_to_query:
                    for meth in methods_to_query:
                        if inspected_count >= 4:
                            break
                        clean_m = session.query("inspect-method", cls, meth)
                        if "Jimple Body:" in clean_m:
                            method_facts.append(self._cap_block_lines(clean_m, max_lines=16))
                            inspected_count += 1

                for sub in discovered_inner_subclasses[:4]:
                    for meth in methods_to_query[:2]:
                        if inspected_count >= 7:
                            break
                        clean_sub_m = session.query("inspect-method", sub, meth)
                        if "Jimple Body:" in clean_sub_m:
                            method_facts.append(self._cap_block_lines(clean_sub_m, max_lines=16))
                            inspected_count += 1

            # Compose final fact sheet with reserved quotas per tier so hierarchy,
            # cross-file invocations, allocations, and Jimple method bodies are all preserved
            sections: List[str] = []
            for block in hierarchy_facts[:3]:
                sections.append(block)
            for block in invocation_facts[:8]:
                sections.append(block)
            for block in allocation_facts[:2]:
                sections.append(block)
            for block in method_facts[:4]:
                sections.append(block)

            combined = "\n\n".join(sections)
            lines = combined.splitlines()
            if len(lines) > 400:
                combined = "\n".join(lines[:400])
            return combined
        except Exception as e:
            return f"[Error extracting static facts via Dockerized SootUp: {e}]"

    @staticmethod
    def _extract_followup_caller_targets(
        invocation_blocks: List[str],
        classes_to_query: List[str],
        max_targets: int = 2,
    ) -> List[Tuple[str, str]]:
        """
        Extracts 1-hop helper/utility `(ContainerClass, enclosingMethod)` targets from
        SootUp's `Container sites overview:` so callers of affected utility methods can
        be discovered repository-agnostically. Handles both direct methods and inner
        sites annotated `innerMethod (via outerFactoryMethod):line`.
        """
        primary_set = set(classes_to_query)
        skip_methods = {
            "<init>", "<clinit>", "toString", "equals", "hashCode",
            "compareTo", "apply", "test", "run", "call", "accept", "get", "next", "hasNext",
        }
        utility_markers = ("util", "utils", "helper", "helpers", "support", "common")
        prioritized: List[Tuple[int, str, str]] = []
        seen: Set[Tuple[str, str]] = set()

        for block in invocation_blocks:
            in_overview = False
            for line in block.splitlines():
                if line.strip() == "Container sites overview:":
                    in_overview = True
                    continue
                if in_overview:
                    m = re.match(r"^\s*-\s+([A-Za-z0-9_$.]+):\s+([^[]+?)(?:\s*\[.*\])?\s*$", line)
                    if not m:
                        if line.strip() and not line.strip().startswith("-"):
                            in_overview = False
                        continue
                    container_cls = m.group(1).strip()
                    if container_cls in primary_set:
                        continue
                    simple_lower = container_cls.rsplit(".", 1)[-1].lower()
                    is_util = any(marker in simple_lower for marker in utility_markers)
                    sites_raw = m.group(2).split(",")
                    for site in sites_raw:
                        site_head = site.strip().rsplit(":", 1)[0].strip()
                        via_match = re.search(r"\(via\s+([A-Za-z0-9_$]+)\)", site_head)
                        candidate_meths = []
                        if via_match:
                            candidate_meths.append(via_match.group(1).strip())
                        direct_meth = re.sub(r"\s*\(via\s+[^)]+\)", "", site_head).strip()
                        if direct_meth:
                            candidate_meths.append(direct_meth)

                        for meth in candidate_meths:
                            if (
                                not meth
                                or meth == "..."
                                or meth in skip_methods
                                or meth.startswith("lambda$")
                                or "$" in meth
                            ):
                                continue
                            pair = (container_cls, meth)
                            if pair in seen:
                                continue
                            seen.add(pair)
                            # Prioritize `(via outerFactory)` helper sites slightly ahead of plain utility methods
                            via_bonus = 0 if via_match and meth == via_match.group(1).strip() else 1
                            priority = (0 if is_util else 2) + via_bonus
                            prioritized.append((priority, container_cls, meth))

        prioritized.sort(key=lambda item: (item[0], item[1]))
        return [(cls, meth) for _, cls, meth in prioritized[:max_targets]]

    @staticmethod
    def _extract_intraclass_wrappers(
        invocation_blocks: List[str],
        outer_cls: str,
        helper_meth: str,
    ) -> List[Tuple[str, str]]:
        """
        Detects when `outer_cls.helper_meth` is called by another non-skipped wrapper
        method inside the same `outer_cls`, so callers of that wrapper across other files
        can also be surfaced.
        """
        wrappers: List[Tuple[str, str]] = []
        skip_methods = {"<init>", "<clinit>", "toString", "equals", "hashCode"}
        target_header = f"Target Method: {outer_cls}.{helper_meth}"
        for block in invocation_blocks:
            if target_header not in block:
                continue
            in_overview = False
            for line in block.splitlines():
                if line.strip() == "Container sites overview:":
                    in_overview = True
                    continue
                if in_overview:
                    m = re.match(r"^\s*-\s+([A-Za-z0-9_$.]+):\s+([^[]+?)(?:\s*\[.*\])?\s*$", line)
                    if not m:
                        if line.strip() and not line.strip().startswith("-"):
                            in_overview = False
                        continue
                    if m.group(1).strip() != outer_cls:
                        continue
                    for site in m.group(2).split(","):
                        site_head = re.sub(r"\s*\(via\s+[^)]+\)", "", site.strip().rsplit(":", 1)[0]).strip()
                        if (
                            site_head
                            and site_head != "..."
                            and site_head != helper_meth
                            and site_head not in skip_methods
                            and not site_head.startswith("lambda$")
                            and "$" not in site_head
                            and (outer_cls, site_head) not in wrappers
                        ):
                            wrappers.append((outer_cls, site_head))
        return wrappers

    @staticmethod
    def _cap_block_lines(text: str, max_lines: int) -> str:
        lines = text.splitlines()
        if len(lines) <= max_lines:
            return text
        return "\n".join(lines[:max_lines]) + "\n  ... (truncated for conciseness)"

    def _identify_target_elements(
        self,
        task: Task,
        repo_context: RepoContext,
        prod_classes: Optional[Dict[str, List[str]]] = None,
    ) -> Tuple[List[str], List[str], List[Tuple[str, str, str]]]:
        """
        Repository-agnostic extractor of candidate classes, methods, and explicit
        Class.method[(ParamHint)] invocation targets from the task problem statement.
        """
        candidate_scores: Dict[str, int] = {}
        method_scores: Dict[str, int] = {}
        explicit_call_specs: List[Tuple[str, str, str]] = []

        if prod_classes is None and repo_context.repo_path and repo_context.repo_path.exists():
            prod_classes = self._map_production_classes(repo_context.repo_path)
        prod_classes = prod_classes or {}

        ps = task.problem_statement or ""
        ps_lower = ps.lower()

        def _add_candidate(fqcn: str, score: int) -> None:
            candidate_scores[fqcn] = candidate_scores.get(fqcn, 0) + score

        def _resolve_stem_fqcns(stem: str) -> List[str]:
            if stem in prod_classes:
                return prod_classes[stem]
            if stem.endswith("s") and len(stem) > 3 and stem[:-1] in prod_classes:
                return prod_classes[stem[:-1]]
            return []

        all_prod_fqdns = {fq for fqs in prod_classes.values() for fq in fqs}

        # 1. Explicit FQCN mentions (e.g. com.example.Foo) and annotation imports (e.g. pkg.annotation -> HandleAnnotation / AnnotationHandler)
        for pkg, cls_name in re.findall(r"\b([a-z_][a-z0-9_]*(?:\.[a-z_][a-z0-9_]*)+)\.([A-Z][A-Za-z0-9_$]*)\b", ps):
            fq = f"{pkg}.{cls_name}"
            _add_candidate(fq, 20)

        handler_tokens: Set[str] = set()
        for tok in re.findall(r"@([A-Za-z_][A-Za-z0-9_]{1,})", ps):
            handler_tokens.add(tok)
        for _, sym in re.findall(r"\b([a-z_][a-z0-9_]*(?:\.[a-z_][a-z0-9_]*)+)\.([a-z][A-Za-z0-9_]{1,})\b", ps):
            handler_tokens.add(sym)
        for raw_tok in handler_tokens:
            cap = raw_tok[0].upper() + raw_tok[1:]
            for stem in (cap, f"Handle{cap}", f"{cap}Handler"):
                for fq in _resolve_stem_fqcns(stem):
                    _add_candidate(fq, 22)

        # 2. Explicit ClassName.methodName[(Param)] or ClassName#methodName patterns
        call_pattern = r"\b([A-Z][A-Za-z0-9_$]{1,})\s*(?:\.|#)\s*([a-z][A-Za-z0-9_]{1,})(?:\s*\(([^()\n]{0,60})\))?"
        for cls_tok, meth_tok, arg_hint in re.findall(call_pattern, ps):
            method_scores[meth_tok] = method_scores.get(meth_tok, 0) + 15
            resolved = _resolve_stem_fqcns(cls_tok)
            for fq in resolved[:2]:
                _add_candidate(fq, 18)
                sig_filter = ""
                if arg_hint:
                    # Extract single type token like Number, String, int if present in parens
                    type_tokens = re.findall(r"\b([A-Za-z_][A-Za-z0-9_$.]*)\b", arg_hint)
                    if len(type_tokens) == 1 and type_tokens[0] not in {"null", "true", "false", "this"}:
                        sig_filter = type_tokens[0]
                explicit_call_specs.append((fq, meth_tok, sig_filter))

        # 3. Direct CamelCase class-token matches & CamelCase space-separated phrase matches
        text_words = re.findall(r"\b[A-Z][A-Za-z0-9_$]{2,}\b", ps)
        for word in text_words:
            for fq in _resolve_stem_fqcns(word):
                _add_candidate(fq, 12)

        for stem, fqcns in prod_classes.items():
            if len(stem) < 4:
                continue
            # Split CamelCase: "TypeAdapter" -> "type adapter"
            spaced = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", stem).lower()
            words = spaced.split()
            if len(words) >= 2:
                phrase_pat = r"\b" + r"\s+".join(re.escape(w) for w in words[:-1]) + r"\s+" + re.escape(words[-1]) + r"s?\b"
                if re.search(phrase_pat, ps_lower):
                    for fq in fqcns:
                        _add_candidate(fq, 9)
            elif len(stem) >= 5:
                if re.search(r"\b" + re.escape(stem.lower()) + r"s?\b", ps_lower):
                    for fq in fqcns:
                        _add_candidate(fq, 5)

        # 4. General Java method token extraction (backticks, method(), .method, CamelCase verbs)
        reserved = {
            "if", "while", "for", "switch", "catch", "println", "print",
            "assert", "assertEquals", "assertTrue", "assertFalse", "fail",
            "try", "new", "return", "throw", "throws", "equals", "hashCode", "toString",
        }
        m_patterns = [
            r"\.([a-z][A-Za-z0-9_]{2,})\s*\(",
            r"#([a-z][A-Za-z0-9_]{2,})",
            r"\b([a-z][A-Za-z0-9_]{2,})\s*\(",
            r"`([a-z][a-z0-9]+[A-Z][A-Za-z0-9_]*)`",
        ]
        for idx, pat in enumerate(m_patterns):
            weight = 8 - idx
            for m in re.findall(pat, ps):
                if m not in reserved and len(m) >= 3:
                    method_scores[m] = method_scores.get(m, 0) + max(weight, 2)

        # Sort candidates preferring repository-local production classes over external JDK classes, then score descending
        ordered_candidates = [
            fq for fq, _ in sorted(
                candidate_scores.items(),
                key=lambda kv: (0 if (not all_prod_fqdns or kv[0] in all_prod_fqdns) else 1, -kv[1], kv[0].count("."), len(kv[0]), kv[0]),
            )
        ]
        trivial_accessors = re.compile(r"^(?:get|set|is|has)[A-Z]")
        ordered_methods = [
            m for m, _ in sorted(
                method_scores.items(),
                key=lambda kv: (1 if trivial_accessors.match(kv[0]) else 0, -kv[1], kv[0]),
            )
        ]

        return ordered_candidates[:4], ordered_methods[:4], explicit_call_specs[:4]

    @staticmethod
    def _map_production_classes(repo_path: Path) -> Dict[str, List[str]]:
        """Maps simple class name -> list of FQCNs for non-test Java files."""
        class_map: Dict[str, List[str]] = {}
        for p in repo_path.rglob("*.java"):
            if any(part in ["test", "tests", "target", "build", ".git", "benchmark", "examples"] for part in p.parts):
                continue
            pkg = ""
            try:
                with open(p, "r", encoding="utf-8", errors="ignore") as f:
                    for line in f:
                        line = line.strip()
                        if line.startswith("package ") and line.endswith(";"):
                            pkg = line[8:-1].strip()
                            break
            except Exception:
                pass
            fqcn = f"{pkg}.{p.stem}" if pkg else p.stem
            bucket = class_map.setdefault(p.stem, [])
            if fqcn not in bucket:
                bucket.append(fqcn)
        return class_map
