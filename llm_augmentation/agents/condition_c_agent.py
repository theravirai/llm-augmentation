import json
import re
import time
from typing import Any, Dict, List, Optional, Set
from pathlib import Path

from llm_augmentation.benchmark.task import Task
from llm_augmentation.benchmark.repo_manager import RepoContext
from llm_augmentation.mcp.client import McpClient
from llm_augmentation.mcp.tool_schemas import SOOTUP_TOOLS
from llm_augmentation.tools.source_tools import SOURCE_TOOLS, SourceToolsExecutor
from .base_agent import BaseAgent, LocalizationResult
from .llm_gateway import LLMGateway

class ConditionCAgent(BaseAgent):
    """
    Condition C: Active On-Demand Tool Calling via MCP.
    The LLM operates as an autonomous agent in a ReAct loop, dynamically querying
    both repository source inspection tools and SootUp static analysis tools to
    validate hypotheses and uncover non-local defects.
    """

    SYSTEM_PROMPT = """You are an autonomous Java program analysis agent equipped with repository navigation tools and the SootUp static analysis tool suite.
Your goal is to pinpoint the exact root-cause bug locations across the Java repository for the issue described below.

You have access to two complementary tool suites:

1. Repository Source Navigation Tools:
- find_files: Finds files matching a glob pattern (e.g. '*Handler*.java', '*Adapter*.java').
- list_directory: Lists directory layout and packages (e.g. 'src/main/java' or empty for repository root).
- search_source_code: Searches for literal text (or regex when is_regex=true). Supports optional `path` prefix and `file_pattern`.
- read_source_file: Reads exact line ranges from Java source files (up to 250 lines per call).

2. SootUp Static Analysis Tools (Bytecode Analysis — accepts FQCN or simple class names, no target_dir needed):
- sootup_hierarchy: Discovers superclasses, subclasses, implementers, and anonymous inner classes grouped by declaring outer files. Pass optional target_method to focus on subclasses across declaring files that declare or override that method.
- sootup_inspect_method: Disassembles method bodies into Jimple IR with line numbers and outer enclosing class info. Set include_inner=true on an outer class to inspect all nested/anonymous ($*) inner class declarations of target_method in ONE call.
- sootup_find_allocations: Scans Jimple bodies for JNewExpr across all production files, grouped by outer container, to uncover factory instantiation sites of a class or its subtypes.
- sootup_find_invocations: Traces caller sites across all production files, grouped by outer container (with `Containers summary` and `Container sites overview` showing each file's calling methods & lines). Pass optional signature_filter (e.g. 'java.lang.Number' or a parameter type) to isolate overloads, target_class='*' for project-wide callers, or scope_class to inspect all matches in one container.
- sootup_callgraph: Builds interprocedural call graphs using CHA, RTA, or SPARK (`return_type` optional/auto-resolved; supports `max_depth` 1-3).

Systematic Multi-File Investigation Protocol:
1. Early Discovery + Immediate SootUp Consultation: Use search_source_code or find_files to find the first relevant class/method (1-2 calls), then invoke SootUp tools early BEFORE reading exhaustively through long files.
2. Cross-File Exploration via Static Analysis: Real-world Java bugs frequently span multiple non-local files across inheritance trees, factory-instantiated inner classes, or shared callee/utility pipelines. Whenever you identify a relevant abstraction, class, or method:
   - Run sootup_hierarchy (with target_method when a specific method/behavior is involved) on the base class or interface to discover ALL declaring outer files that implement or override it.
   - Run sootup_find_invocations (using target_class='*' or the callee library/application class, plus signature_filter if overloaded) on any helper/writer/callee API involved in the bug to see `Container sites overview` across EVERY outer file in a SINGLE query. When a callee has overloaded signatures (e.g., accepting both a boxed/base type and a String or primitive), also check unfiltered or sibling overloads so parallel callers using a different overload are not hidden.
   - Follow 1-hop pipeline callers: when `Container sites overview` reveals a utility/helper method in another file calling the problematic API, run `sootup_find_invocations(helper_class, helper_method)` to discover upstream callers (e.g. spec/builder/config classes) whose inputs need filtering or normalization too.
   - Run sootup_find_allocations on the base type or factory-created subtype to locate all factory registration/instantiation sites across other files.
   - AVOID SEQUENTIAL INNER-CLASS LOOPS: Never loop sootup_inspect_method over numbered anonymous subclasses ($1, $2, $3, ...) one by one. Pass `include_inner=true` on the outer class in a SINGLE call, or use `sootup_find_invocations` (with `scope_class` if needed) to scan all inner call sites at once.
   - CRITICAL CROSS-FILE CHECK: Whenever sootup_hierarchy (`Declaring outer files/classes:`), sootup_find_invocations (`Containers summary:` / `Container sites overview:`), or sootup_find_allocations reports companion outer files besides the first file you read, you MUST inspect those companion containers using `read_source_file` or `sootup_inspect_method`. In particular, do NOT dismiss a companion container listed under a matching `signature_filter` overload without verifying the actual reported line(s) / method body (e.g., via `sootup_inspect_method` with `include_inner=true` or `read_source_file` at the exact reported line). Do NOT stop after finding a defect in one file when other containers share the same faulty pattern. Do NOT exclude sibling or companion classes that repeat the same faulty pattern or invoke the same callee/API overload simply because the issue report only showed one example class or type; verify whether the actual argument or logic at the shared call truly differs before excluding them (for example, if a companion validates or converts a value locally yet still passes the original raw/unconverted value into the shared call, it is still affected). Conversely, exclude unrelated files once verified.
3. Verify Intended Semantics & Inspect Source: Use read_source_file to confirm exact line numbers across every affected file, and double-check whether the issue expects boundary/empty inputs to be excluded/rejected vs. included.
4. Conclude with your structured diagnosis JSON block containing ALL localized files:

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

    def __init__(
        self,
        model: str = "gpt-oss-120b",
        gateway: Optional[LLMGateway] = None,
        sootup_engine_dir: Optional[Path | str] = None,
        max_iterations: int = 8,
        token_budget: Optional[int] = None,
    ):
        super().__init__(model=model)
        self.gateway = gateway or LLMGateway(default_model=model)
        self.sootup_engine_dir = Path(sootup_engine_dir) if sootup_engine_dir else Path(__file__).resolve().parent.parent.parent / "sootup_engine"
        self.max_iterations = max_iterations
        self.token_budget = token_budget
        self.tools = SOOTUP_TOOLS + SOURCE_TOOLS

    def run(self, task: Task, repo_context: RepoContext) -> LocalizationResult:
        start_time = time.time()
        self._inv_audit_prompted = False
        self._companion_check_prompted = False
        self._subclass_check_prompted = False
        self._dead_end_hierarchy_prompted = False
        self._unread_localized_prompted = False
        self._forced_sootup_attempts = 0
        self._tools_unlocked_notified = False
        self._cross_file_grace_pending = False
        self._read_ranges: Dict[str, List[tuple]] = {}
        cross_file_tools = [t for t in SOOTUP_TOOLS if t["name"] != "sootup_inspect_method"]
        cross_file_names = {t["name"] for t in cross_file_tools}
        tool_traces: List[Dict[str, Any]] = []
        hierarchy_subclasses: List[str] = []
        seen_hierarchy_subclasses: Set[str] = set()
        hierarchy_dead_end = False
        typed_inv_alloc_containers: List[str] = []
        wildcard_inv_alloc_containers: List[str] = []
        seen_typed_inv_alloc: Set[str] = set()
        seen_wildcard_inv_alloc: Set[str] = set()
        checked_stems: Set[str] = set()
        source_checked_stems: Set[str] = set()
        source_checked_paths: Set[str] = set()
        total_tokens = {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}

        user_content = f"""### Target Repository: {task.repo}
### Base Commit: {task.base_commit}
### Bytecode Analysis Scope: Pre-loaded in active SootUp MCP session (all application modules & dependencies ready; pass FQCN or simple class names directly)

### Problem Statement:
{task.problem_statement}

### Task Instructions:
Follow the Systematic Multi-File Investigation Protocol using SootUp MCP static analysis tools alongside source inspection:
1. Locate your initial candidate class/method (1-2 source lookups), then invoke SootUp tools early instead of deferring static analysis to the end:
   - sootup_hierarchy (with optional target_method): Discover base types, subclasses, and anonymous inner classes across ALL declaring outer files/containers.
   - sootup_find_invocations (with optional target_class='*' and signature_filter): Trace every declaring container/file invoking a shared or problematic method overload.
   - sootup_find_allocations: Locate factory instantiation sites creating subtypes or anonymous classes across other files.
   - sootup_inspect_method: Disassemble candidate or inner-class method bodies into Jimple IR with source line numbers.
2. Verify whether parallel implementations, companion subclasses, or other callers in separate files shown in SootUp's container summaries share the same root cause. Include all genuinely affected files (and exclude unrelated files) in localized_files.
3. Use read_source_file to confirm exact code lines across all affected files.
4. Output your diagnosis in the required JSON format.
"""

        messages: List[Dict[str, Any]] = [
            {"role": "system", "content": self.SYSTEM_PROMPT},
            {"role": "user", "content": user_content}
        ]

        final_content = ""

        # Open live MCP client connection to Java 17 SootUp engine in Docker
        with McpClient(sootup_engine_dir=self.sootup_engine_dir, repo_context=repo_context) as mcp_client:
            iteration = 0
            while iteration < self.max_iterations:
                cross_file_called_yet = any(t["tool"] in cross_file_names for t in tool_traces)
                source_used_yet = sum(1 for t in tool_traces if not t["tool"].startswith("sootup_"))
                budget_hit = self.token_budget is not None and total_tokens.get("total_tokens", 0) >= self.token_budget
                soft_budget_hit = (
                    self.token_budget is not None
                    and total_tokens.get("total_tokens", 0) >= int(0.65 * self.token_budget)
                )

                # Never let token_budget exit before a cross-file SootUp tool has been consulted at least once,
                # nor immediately after a cross-file verification prompt instructed the model to inspect a file.
                force_sootup_this_turn = (
                    not cross_file_called_yet
                    and self._forced_sootup_attempts < 2
                    and ((iteration >= 3 and source_used_yet >= 4) or soft_budget_hit or budget_hit)
                )
                allow_grace_turn = self._cross_file_grace_pending
                self._cross_file_grace_pending = False
                if budget_hit and not force_sootup_this_turn and not allow_grace_turn:
                    print(
                        f"  -> [Condition C] Token budget ({self.token_budget}) reached at {total_tokens['total_tokens']} tokens; synthesizing final diagnosis.",
                        flush=True,
                    )
                    break

                iteration += 1
                active_tools = self.tools
                if force_sootup_this_turn:
                    self._forced_sootup_attempts += 1
                    active_tools = cross_file_tools
                    print(
                        f"  -> [Condition C] Turn {iteration}/{self.max_iterations}: Restricting tools to cross-file SootUp MCP (attempt {self._forced_sootup_attempts}/2)...",
                        flush=True,
                    )
                    messages.append({
                        "role": "user",
                        "content": (
                            "REQUIRED CROSS-FILE STATIC ANALYSIS STEP: You have not invoked any cross-file SootUp MCP tool yet. "
                            "For this turn, ONLY cross-file SootUp tools are enabled (source tools and single-class inspection are temporarily paused for this single turn only and will be re-enabled immediately after you make one cross-file SootUp call). "
                            "Call `sootup_hierarchy`, `sootup_find_invocations` (optionally with `signature_filter`), "
                            "`sootup_find_allocations`, or `sootup_callgraph` on the key class/method "
                            "you discovered so far to map all companion files in one step."
                        ),
                    })
                else:
                    print(f"  -> [Condition C] Turn {iteration}/{self.max_iterations}: Consulting model...", flush=True)

                resp = self.gateway.chat_completion(
                    messages=messages,
                    tools=active_tools,
                    model=self.model
                )

                # Track token usage
                for k, v in resp.usage.items():
                    total_tokens[k] = total_tokens.get(k, 0) + v

                # Check if model wants to call tools
                if resp.tool_calls:
                    tool_names = [tc.name for tc in resp.tool_calls]
                    print(f"  -> [Condition C] Model requested {len(resp.tool_calls)} tool call(s): {tool_names}", flush=True)

                    # Append assistant's tool-call message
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

                    # Execute each tool call
                    for tc in resp.tool_calls:
                        t_call_start = time.time()
                        call_args = dict(tc.arguments)
                        raw_tool_name = tc.name.strip()
                        tool_name = re.sub(r"^so+th?_?up_", "sootup_", raw_tool_name, flags=re.IGNORECASE)
                        if tool_name != raw_tool_name:
                            print(
                                f"  -> [Condition C] Normalized tool name typo '{raw_tool_name}' -> '{tool_name}'.",
                                flush=True,
                            )

                        if force_sootup_this_turn and tool_name not in cross_file_names:
                            print(
                                f"  -> [Condition C] Blocked '{tool_name}' during cross-file SootUp-only turn.",
                                flush=True,
                            )
                            tool_result = (
                                f"BLOCKED: '{tool_name}' is disabled on this turn because you have not called a cross-file SootUp tool yet. "
                                "Call one of: sootup_hierarchy, sootup_find_invocations, sootup_find_allocations, sootup_callgraph."
                            )
                        elif tool_name in SourceToolsExecutor.TOOL_NAMES:
                            print(f"  -> [Condition C] Executing source tool '{tool_name}' with args {call_args}...", flush=True)
                            skip_dup = False
                            if tool_name == "read_source_file":
                                fp = str(call_args.get("file_path", "") or "").strip()
                                s_ln = max(1, int(call_args.get("start_line", 1) or 1))
                                e_ln = max(s_ln, int(call_args.get("end_line", 120) or 120))
                                norm_key = fp.lstrip("./")
                                if norm_key and self._is_range_covered(norm_key, s_ln, e_ln):
                                    skip_dup = True
                                    tool_result = (
                                        f"Already read lines {s_ln}-{e_ln} of '{fp}' earlier in this conversation. "
                                        "Refer to the previous read_source_file output above instead of re-reading those lines."
                                    )
                            if not skip_dup:
                                try:
                                    tool_result = SourceToolsExecutor.execute(tool_name, call_args, repo_context.repo_path)
                                except Exception as e:
                                    tool_result = f"Error executing source tool {tool_name}: {e}"
                                if tool_name == "read_source_file" and tool_result and not tool_result.startswith("Error:"):
                                    fp = str(call_args.get("file_path", "") or "").strip()
                                    if fp:
                                        norm_fp = fp.lstrip("./").replace("\\", "/")
                                        stem = Path(fp).stem
                                        checked_stems.add(stem)
                                        source_checked_stems.add(stem)
                                        source_checked_paths.add(norm_fp)
                                        m_hdr = re.search(r"=== File: (.+?) \(Lines (\d+)-(\d+) of \d+\) ===", tool_result)
                                        if m_hdr:
                                            hdr_fp = m_hdr.group(1).strip().lstrip("./").replace("\\", "/")
                                            source_checked_paths.add(hdr_fp)
                                            self._record_read_range(m_hdr.group(1).strip(), int(m_hdr.group(2)), int(m_hdr.group(3)))
                        elif not tool_name.startswith("sootup_"):
                            print(f"  -> [Condition C] Unknown non-SootUp tool '{tool_name}' requested; returning tool-name hint...", flush=True)
                            tool_result = (
                                f"Unknown tool '{tool_name}'. Available source tools are: "
                                "search_source_code, read_source_file, find_files, list_directory. "
                                "Available SootUp tools are: sootup_hierarchy, sootup_inspect_method, "
                                "sootup_find_allocations, sootup_find_invocations, sootup_callgraph."
                            )
                        else:
                            print(f"  -> [Condition C] Executing SootUp MCP tool '{tool_name}' with args {call_args}...", flush=True)
                            try:
                                tool_result = mcp_client.call_tool(tool_name, call_args)
                            except Exception as e:
                                tool_result = f"Error executing SootUp tool {tool_name}: {e}"
                            if tool_name in cross_file_names and self._forced_sootup_attempts > 0 and not self._tools_unlocked_notified:
                                self._tools_unlocked_notified = True
                                tool_result = (tool_result or "") + (
                                    "\n\n[Tools unlocked: All source navigation tools "
                                    "(read_source_file, search_source_code, find_files, list_directory) "
                                    "and sootup_inspect_method are now re-enabled. Use read_source_file "
                                    "to verify exact source code and line numbers before finalizing.]"
                                )
                            if tool_name == "sootup_hierarchy" and tool_result:
                                extracted_subs = self._extract_hierarchy_subclass_stems(tool_result)
                                for sub_stem in extracted_subs:
                                    if sub_stem not in seen_hierarchy_subclasses:
                                        seen_hierarchy_subclasses.add(sub_stem)
                                        hierarchy_subclasses.append(sub_stem)
                                has_no_subtypes = bool(
                                    re.search(r"(?:Subclasses|Implementing Classes):\s*\(None\)", tool_result)
                                )
                                has_call_or_alloc = any(
                                    t["tool"] in {"sootup_find_invocations", "sootup_find_allocations", "sootup_callgraph"}
                                    for t in tool_traces
                                )
                                if has_no_subtypes and not hierarchy_subclasses:
                                    hierarchy_dead_end = True
                                    if not has_call_or_alloc:
                                        tool_result += (
                                            "\n\n[Analysis Tip: This hierarchy query found no subclasses/implementers. "
                                            "Follow up with `sootup_find_invocations` or `sootup_callgraph` on the key "
                                            "helper/callee methods inside this class to discover cross-file collaborators "
                                            "and utility classes involved in the bug.]"
                                        )
                            if tool_name in {"sootup_find_invocations", "sootup_find_allocations"} and tool_result:
                                tc_arg = str(call_args.get("target_class", "") or "").strip()
                                is_wildcard = tool_name == "sootup_find_invocations" and (not tc_arg or tc_arg == "*")
                                target_list = wildcard_inv_alloc_containers if is_wildcard else typed_inv_alloc_containers
                                seen_set = seen_wildcard_inv_alloc if is_wildcard else seen_typed_inv_alloc
                                for c_stem in self._extract_surfaced_container_stems(tool_result):
                                    if c_stem not in seen_set:
                                        seen_set.add(c_stem)
                                        target_list.append(c_stem)
                            if tool_name == "sootup_inspect_method" and tool_result and not tool_result.startswith("Error:"):
                                tc_arg = str(call_args.get("target_class", "") or "").strip()
                                outer_simple = tc_arg.rsplit(".", 1)[-1].split("$", 1)[0]
                                if outer_simple:
                                    checked_stems.add(outer_simple)
                            if tool_name == "sootup_inspect_method" and "$" in str(call_args.get("target_class", "")):
                                outer_cls = str(call_args.get("target_class", "")).split("$", 1)[0]
                                prior_inner_inspections = sum(
                                    1 for t in tool_traces
                                    if t["tool"] == "sootup_inspect_method"
                                    and str(t.get("arguments", {}).get("target_class", "")).startswith(outer_cls + "$")
                                )
                                has_inv = any(t["tool"] == "sootup_find_invocations" for t in tool_traces)
                                if prior_inner_inspections >= 1:
                                    if not has_inv:
                                        tool_result += (
                                            "\n\n[Analysis Tip: Instead of inspecting inner classes one by one with "
                                            "sootup_inspect_method, call sootup_inspect_method with include_inner=true on "
                                            f"'{outer_cls}' or call sootup_find_invocations (with signature_filter if overloaded) "
                                            "to view ALL matching sites across ALL inner classes and ALL other files at once.]"
                                        )
                                    else:
                                        tool_result += (
                                            f"\n\n[Analysis Tip: Stop probing inner classes of '{outer_cls}' one by one. "
                                            f"Pass include_inner=true on '{outer_cls}' (or scope_class='{outer_cls}' in "
                                            "sootup_find_invocations) to see all inner implementations together, and make sure "
                                            "you inspect the OTHER companion outer containers surfaced in `Containers summary`.]"
                                        )

                        t_duration = time.time() - t_call_start

                        tool_traces.append({
                            "iteration": iteration,
                            "tool": tool_name,
                            "arguments": call_args,
                            "result_snippet": tool_result[:500] if tool_result else "",
                            "duration_seconds": round(t_duration, 3)
                        })

                        # Append tool response
                        messages.append({
                            "role": "tool",
                            "tool_call_id": tc.id,
                            "name": tc.name,
                            "content": tool_result
                        })
                else:
                    # Model provided text without tool calls
                    sootup_called = any(t["tool"].startswith("sootup_") for t in tool_traces)
                    if not sootup_called and iteration < self.max_iterations:
                        print(f"  -> [Condition C] Model attempted to conclude without calling SootUp MCP tools. Enforcing SootUp query...", flush=True)
                        messages.append({"role": "assistant", "content": resp.content or ""})
                        messages.append({
                            "role": "user",
                            "content": (
                                "MANDATORY: To accurately find defect locations across this codebase, you MUST follow the Systematic Multi-File Investigation Protocol using SootUp MCP static analysis tools:\n"
                                "1. sootup_hierarchy (pass target_method if investigating a specific method): Explore class hierarchy (superclasses, subclasses, anonymous inner classes) to check whether companion subclasses in other declaring files override or implement this behavior.\n"
                                "2. sootup_find_invocations (pass signature_filter if overloaded): ONE call finds all caller containers/files for a shared or problematic callee method across the entire codebase.\n"
                                "3. sootup_find_allocations: Find where base types, subtypes, or anonymous inner classes are instantiated across factory classes in other files.\n"
                                "4. sootup_inspect_method: Disassemble at most 1-2 specific representative methods (never iterate $1, $2, $3... one by one—use sootup_find_invocations instead).\n"
                                "5. sootup_callgraph: Construct interprocedural call graphs.\n"
                                "Please invoke sootup_find_invocations or sootup_hierarchy now based on your investigation."
                            )
                        })
                        continue
                    else:
                        parsed_diagnosis = self.extract_json_diagnosis(resp.content or "")
                        localized_files = parsed_diagnosis.get("localized_files", [])
                        single_file = len(localized_files) <= 1
                        loc_stems = {Path(lf).stem for lf in localized_files if lf}
                        has_cross_file_query = any(
                            t["tool"] in {"sootup_find_invocations", "sootup_find_allocations"}
                            for t in tool_traces
                        )
                        used_narrow_sig_filter = any(
                            t["tool"] == "sootup_find_invocations"
                            and bool(str(t.get("arguments", {}).get("signature_filter", "") or "").strip())
                            for t in tool_traces
                        )
                        unchecked_subclasses = [
                            c for c in hierarchy_subclasses
                            if c not in loc_stems and c not in source_checked_stems and c != "*"
                        ]
                        need_subclass_check = (
                            bool(unchecked_subclasses)
                            and len(hierarchy_subclasses) <= 8
                            and not self._subclass_check_prompted
                            and single_file
                        )
                        inv_alloc_containers = typed_inv_alloc_containers or wildcard_inv_alloc_containers
                        unchecked_typed = [
                            c for c in typed_inv_alloc_containers
                            if c not in loc_stems and c not in checked_stems and c != "*"
                        ]
                        unchecked_wildcard = [
                            c for c in wildcard_inv_alloc_containers
                            if c not in loc_stems and c not in checked_stems and c != "*"
                        ]
                        # Prefer containers from typed (non-wildcard) SootUp queries so generic
                        # `target_class='*'` matches do not drown out specific callee/subtype queries.
                        unchecked_companions = unchecked_typed if typed_inv_alloc_containers else unchecked_wildcard
                        if not unchecked_companions and typed_inv_alloc_containers and single_file and len(wildcard_inv_alloc_containers) <= 8:
                            unchecked_companions = unchecked_wildcard
                        need_companion_check = (
                            bool(unchecked_companions)
                            and not self._companion_check_prompted
                            and (single_file or (1 < len(inv_alloc_containers) <= 8))
                        )
                        has_call_or_alloc_query = any(
                            t["tool"] in {"sootup_find_invocations", "sootup_find_allocations", "sootup_callgraph"}
                            for t in tool_traces
                        )
                        need_dead_end_followup = (
                            hierarchy_dead_end
                            and not hierarchy_subclasses
                            and not has_call_or_alloc_query
                            and not self._dead_end_hierarchy_prompted
                        )
                        need_inv_query = (
                            single_file
                            and not has_cross_file_query
                            and not self._inv_audit_prompted
                        )
                        unread_existing_localized = []
                        if repo_context.repo_path and not self._unread_localized_prompted:
                            for lf in localized_files:
                                if not lf:
                                    continue
                                norm_lf = str(lf).strip().lstrip("./").replace("\\", "/")
                                if not norm_lf:
                                    continue
                                is_read = norm_lf in source_checked_paths or any(
                                    p.endswith("/" + norm_lf) or norm_lf.endswith("/" + p)
                                    for p in source_checked_paths
                                )
                                if not is_read and (Path(repo_context.repo_path) / norm_lf).is_file():
                                    unread_existing_localized.append(norm_lf)
                        need_source_verify = (
                            bool(unread_existing_localized)
                            and not self._unread_localized_prompted
                        )

                        if (need_subclass_check or need_companion_check or need_dead_end_followup or need_inv_query or need_source_verify) and iteration < self.max_iterations:
                            if need_subclass_check:
                                self._subclass_check_prompted = True
                                preview_subs = ", ".join(unchecked_subclasses[:6])
                                loc_desc = ", ".join(sorted(loc_stems)) or "none"
                                print(
                                    f"  -> [Condition C] Diagnosis skipped source read of subclass(es) [{preview_subs}]. Prompting source verification...",
                                    flush=True,
                                )
                                prompt_msg = (
                                    f"CROSS-FILE VERIFICATION STEP (SUBCLASS PRIORITY): `sootup_hierarchy` surfaced subclass/implementation "
                                    f"container(s) [{preview_subs}] outside your currently localized file(s) ({loc_desc}), "
                                    f"and you have not yet verified their Java source via `read_source_file`.\n"
                                    f"Before finalizing your diagnosis:\n"
                                    f"1. Read the corresponding method(s) in {preview_subs} using `read_source_file` "
                                    f"(do NOT dismiss overriding subclasses from Jimple IR alone, since Jimple snippets omit source branch target labels).\n"
                                    f"2. Confirm whether each subclass shares the exact same defect mechanism—include ALL genuinely affected files and EXCLUDE any clean/unrelated files."
                                )
                            elif need_companion_check:
                                self._companion_check_prompted = True
                                preview_companions = ", ".join(unchecked_companions[:6])
                                loc_desc = ", ".join(sorted(loc_stems)) or "none"
                                overload_hint = (
                                    " Also consider running `sootup_find_invocations` without an overly narrow `signature_filter` "
                                    "so parallel callers invoking a sibling overload are not missed."
                                    if used_narrow_sig_filter
                                    else ""
                                )
                                print(
                                    f"  -> [Condition C] Diagnosis skipped surfaced companion container(s) [{preview_companions}]. Prompting cross-file check...",
                                    flush=True,
                                )
                                prompt_msg = (
                                    f"CROSS-FILE VERIFICATION STEP: SootUp surfaced companion container(s) [{preview_companions}] "
                                    f"outside your currently localized file(s) ({loc_desc}), yet you have not read or inspected them.\n"
                                    f"Before finalizing your diagnosis:\n"
                                    f"1. Use `read_source_file` or `sootup_inspect_method` (with `include_inner=true` if anonymous classes exist) "
                                    f"to inspect the reported call/implementation sites in {preview_companions}.{overload_hint}\n"
                                    f"2. Confirm whether each inspected file actually matches the issue's buggy type/mechanism—include ALL genuinely affected files and EXCLUDE any unrelated/generic files."
                                )
                            elif need_dead_end_followup:
                                self._dead_end_hierarchy_prompted = True
                                self._inv_audit_prompted = True
                                print(
                                    "  -> [Condition C] Hierarchy returned no subtypes and no call/allocation query ran yet. Prompting follow-up SootUp analysis...",
                                    flush=True,
                                )
                                prompt_msg = (
                                    "CROSS-FILE VERIFICATION STEP: Your `sootup_hierarchy` query found no subclasses/implementers, "
                                    "and you have not yet used `sootup_find_invocations`, `sootup_find_allocations`, or `sootup_callgraph`.\n"
                                    "Before finalizing your diagnosis:\n"
                                    "1. Run `sootup_find_invocations` or `sootup_callgraph` on the key helper/utility method(s) "
                                    "called inside your localized class(es) to trace cross-file collaborators (e.g., shared utility classes, "
                                    "AST/model helpers, or upstream callers) that may hold the actual root cause.\n"
                                    "2. Inspect any relevant companion files via `read_source_file` before deciding the final `localized_files`."
                                )
                            elif need_inv_query:
                                self._inv_audit_prompted = True
                                print(f"  -> [Condition C] Single-file diagnosis without cross-file invocation/allocation audit. Prompting verification...", flush=True)
                                prompt_msg = (
                                    "CROSS-FILE VERIFICATION STEP: Before finalizing this single-file diagnosis, confirm with SootUp whether any external containers share the same root cause:\n"
                                    "1. Call `sootup_find_invocations` (with `target_class='*'` or the callee/API class, checking sibling overloads if needed) on the buggy call pattern inside your localized file to inspect `Container sites overview` across other production files.\n"
                                    "2. If `sootup_hierarchy` or `sootup_find_invocations` surfaces companion containers, inspect them via `sootup_inspect_method` or `read_source_file`.\n"
                                    "If verified evidence confirms the bug is isolated to a single file, keep ONLY that single file in `localized_files`; otherwise include all affected files."
                                )
                            else:
                                self._unread_localized_prompted = True
                                preview_unread = ", ".join(unread_existing_localized[:6])
                                print(
                                    f"  -> [Condition C] Localized file(s) [{preview_unread}] were never read via read_source_file. Prompting source verification...",
                                    flush=True,
                                )
                                prompt_msg = (
                                    f"SOURCE VERIFICATION STEP: Before finalizing, you listed [{preview_unread}] in `localized_files` "
                                    f"without reading those exact Java source file(s) via `read_source_file` (note: source tools are enabled).\n"
                                    f"Read the relevant section(s) of {preview_unread} now to confirm the exact root cause and line numbers "
                                    f"(drop any file that does not actually contain the bug, and include any companion file you discover)."
                                )
                            messages.append({"role": "assistant", "content": resp.content or ""})
                            messages.append({"role": "user", "content": prompt_msg})
                            self._cross_file_grace_pending = True
                            continue

                        final_content = resp.content or ""
                        print(f"  -> [Condition C] Model produced final diagnosis.", flush=True)
                        break

            # If iterations exhausted without final text, prompt for final synthesis
            if not final_content:
                print(f"  -> [Condition C] Synthesizing final diagnosis JSON...", flush=True)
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
            condition="C",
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

    def _record_read_range(self, file_key: str, start_line: int, end_line: int) -> None:
        intervals = self._read_ranges.setdefault(file_key, [])
        intervals.append((start_line, end_line))
        intervals.sort()
        merged: List[tuple] = []
        for s, e in intervals:
            if merged and s <= merged[-1][1] + 1:
                merged[-1] = (merged[-1][0], max(merged[-1][1], e))
            else:
                merged.append((s, e))
        self._read_ranges[file_key] = merged

    def _is_range_covered(self, file_key: str, start_line: int, end_line: int) -> bool:
        candidates = self._read_ranges.get(file_key)
        if candidates is None:
            # Match by unique suffix only when caller passed a basename/partial path
            suffix_hits = [v for k, v in self._read_ranges.items() if k == file_key or k.endswith("/" + file_key)]
            if len(suffix_hits) != 1:
                return False
            candidates = suffix_hits[0]
        for s, e in candidates:
            if s <= start_line and end_line <= e:
                return True
        return False

    @staticmethod
    def _extract_surfaced_container_stems(tool_output: str) -> List[str]:
        """
        Extracts unique outer simple class names from SootUp's `Containers summary:`
        or `Container sites overview:` sections so Condition C can track whether
        surfaced companion containers were actually inspected before concluding.
        """
        stems: List[str] = []
        seen: Set[str] = set()
        in_overview = False

        for line in (tool_output or "").splitlines():
            stripped = line.strip()
            if stripped.startswith("Containers summary:"):
                in_overview = False
                body = stripped.split(":", 1)[1]
                for cls_fqn in re.findall(r"([A-Za-z0-9_$.]+)\s*\(\d+\)", body):
                    simple = cls_fqn.rsplit(".", 1)[-1].split("$", 1)[0]
                    if simple and simple not in seen:
                        seen.add(simple)
                        stems.append(simple)
            elif stripped == "Container sites overview:":
                in_overview = True
            elif in_overview:
                m = re.match(r"^-\s+([A-Za-z0-9_$.]+):\s+", stripped)
                if m:
                    simple = m.group(1).rsplit(".", 1)[-1].split("$", 1)[0]
                    if simple and simple not in seen:
                        seen.add(simple)
                        stems.append(simple)
                elif stripped and not stripped.startswith("-"):
                    in_overview = False
        return stems

    @staticmethod
    def _extract_hierarchy_subclass_stems(tool_output: str) -> List[str]:
        """
        Extracts unique outer simple class names from SootUp's `Subclasses:` /
        `Implementing Classes:` `Declaring outer files/classes:` summary line.
        """
        stems: List[str] = []
        seen: Set[str] = set()
        in_sub_section = False
        for line in (tool_output or "").splitlines():
            stripped = line.strip()
            if stripped.startswith(("Subclasses:", "Implementing Classes:")):
                in_sub_section = True
            elif stripped.startswith(("Superclasses:", "Implemented Interfaces:")):
                in_sub_section = False
            elif in_sub_section and stripped.startswith("Declaring outer files/classes:"):
                body = re.sub(r"\([^)]*\)", "", stripped.split(":", 1)[1])
                for cls_fqn in re.findall(r"([A-Za-z_][A-Za-z0-9_$.]*)", body):
                    if cls_fqn in {"and", "more", "omitted"}:
                        continue
                    simple = cls_fqn.rsplit(".", 1)[-1].split("$", 1)[0]
                    if simple and simple not in seen:
                        seen.add(simple)
                        stems.append(simple)
                in_sub_section = False
        return stems
