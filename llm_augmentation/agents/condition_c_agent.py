import json
import time
from typing import Any, Dict, List, Optional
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
- search_source_code: Searches the codebase for keywords, classes, method names, or regex patterns.
- read_source_file: Reads exact line ranges from Java source files.

2. SootUp Static Analysis Tools (Bytecode Analysis):
- sootup_hierarchy: Discovers superclasses, subclasses, implementers, and anonymous inner classes grouped by declaring outer files. Pass optional target_method to flag which subclasses across which files declare or override that method.
- sootup_inspect_method: Disassembles method bodies into Jimple IR with line numbers and outer enclosing class info.
- sootup_find_allocations: Scans Jimple bodies for JNewExpr across all production files, grouped by outer container, to uncover factory instantiation sites of a class or its subtypes.
- sootup_find_invocations: Traces caller sites across all production files, grouped by outer container (with `Containers summary` and `Container sites overview` showing each file's calling methods & lines). Pass optional signature_filter (e.g. 'java.lang.Number' or a parameter type) to isolate overloads, or target_class='*' to find callers of library/API methods across the whole project.
- sootup_callgraph: Builds interprocedural call graphs using CHA, RTA, or SPARK.

Systematic Multi-File Investigation Protocol:
1. Initial Discovery: Use search_source_code or find_files to locate initial candidate classes or methods matching the failure symptoms.
2. Cross-File Exploration via Static Analysis: Real-world Java bugs frequently span multiple non-local files across inheritance trees, factory-instantiated inner classes, or shared callee/utility pipelines. Whenever you identify a relevant abstraction, class, or method:
   - Run sootup_hierarchy (with target_method when a specific method/behavior is involved) on the base class or interface to discover ALL declaring outer files that implement or override it.
   - Run sootup_find_invocations (using target_class='*' or the callee library/application class, plus signature_filter if overloaded) on any helper/writer/callee API involved in the bug to see `Container sites overview` across EVERY outer file in a SINGLE query.
   - Follow 1-hop pipeline callers: when `Container sites overview` reveals a utility/helper method in another file calling the problematic API, run `sootup_find_invocations(helper_class, helper_method)` to discover upstream callers (e.g. spec/builder/config classes) whose inputs need filtering or normalization too.
   - Run sootup_find_allocations on the base type or factory-created subtype to locate all factory registration/instantiation sites across other files.
   - AVOID SEQUENTIAL INNER-CLASS LOOPS: Never loop sootup_inspect_method over numbered anonymous subclasses ($1, $2, $3, ...) one by one. Use sootup_find_invocations to scan all call sites across all inner classes and outer files at once, and only use sootup_inspect_method on 1-2 representative methods or suspicious targets in OTHER containers.
   - CRITICAL CROSS-FILE CHECK: Whenever sootup_hierarchy (`Declaring outer files/classes:`), sootup_find_invocations (`Container sites overview:`), or sootup_find_allocations reports companion outer files besides the first file you read, inspect those companion files using sootup_inspect_method or read_source_file. Do NOT stop after finding a defect in one file when other containers exhibit the same pattern.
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
        max_iterations: int = 8
    ):
        super().__init__(model=model)
        self.gateway = gateway or LLMGateway(default_model=model)
        self.sootup_engine_dir = Path(sootup_engine_dir) if sootup_engine_dir else Path(__file__).resolve().parent.parent.parent / "sootup_engine"
        self.max_iterations = max_iterations
        self.tools = SOOTUP_TOOLS + SOURCE_TOOLS

    def run(self, task: Task, repo_context: RepoContext) -> LocalizationResult:
        start_time = time.time()
        self._reflection_asked = False
        self._broad_inv_nudge_asked = False
        target_dir = repo_context.target_classes_arg
        tool_traces: List[Dict[str, Any]] = []
        total_tokens = {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}

        user_content = f"""### Target Repository: {task.repo}
### Base Commit: {task.base_commit}
### Compiled Bytecode Directory: {target_dir or 'None'}

### Problem Statement:
{task.problem_statement}

### Task Instructions:
To localize the defect across the codebase, you MUST follow the Systematic Multi-File Investigation Protocol using SootUp MCP static analysis tools:
1. Locate initial candidate classes/methods using search or file tools.
2. When you find candidate classes/methods, invoke SootUp static analysis early to discover cross-file relationships:
   - sootup_hierarchy (with optional target_method): Discover base types, subclasses, and anonymous inner classes across ALL declaring outer files/containers.
   - sootup_find_invocations (with optional signature_filter): Trace every declaring container/file invoking a shared or problematic method overload.
   - sootup_find_allocations: Locate factory instantiation sites creating subtypes or anonymous classes across other files.
   - sootup_inspect_method: Disassemble candidate or inner-class method bodies into Jimple IR with source line numbers.
3. Verify whether parallel implementations, companion subclasses, or other callers in separate files shown in SootUp's container summaries share the same root cause. All affected files MUST be included in localized_files.
4. Use read_source_file to confirm exact code lines across all affected files.
5. Output your diagnosis in the required JSON format.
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
                iteration += 1
                print(f"  -> [Condition C] Turn {iteration}/{self.max_iterations}: Consulting model...", flush=True)

                resp = self.gateway.chat_completion(
                    messages=messages,
                    tools=self.tools,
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
                        tool_name = tc.name.replace("soothup_", "sootup_").strip()

                        if tool_name in SourceToolsExecutor.TOOL_NAMES:
                            print(f"  -> [Condition C] Executing source tool '{tool_name}' with args {call_args}...", flush=True)
                            try:
                                tool_result = SourceToolsExecutor.execute(tool_name, call_args, repo_context.repo_path)
                            except Exception as e:
                                tool_result = f"Error executing source tool {tool_name}: {e}"
                        else:
                            if target_dir and "target_dir" not in call_args:
                                call_args["target_dir"] = target_dir
                            print(f"  -> [Condition C] Executing SootUp MCP tool '{tool_name}' with args {call_args}...", flush=True)
                            try:
                                tool_result = mcp_client.call_tool(tool_name, call_args)
                            except Exception as e:
                                tool_result = f"Error executing SootUp tool {tool_name}: {e}"
                            if tool_name == "sootup_inspect_method" and "$" in str(call_args.get("target_class", "")):
                                outer_cls = str(call_args.get("target_class", "")).split("$", 1)[0]
                                prior_inner_inspections = sum(
                                    1 for t in tool_traces
                                    if t["tool"] == "sootup_inspect_method"
                                    and str(t.get("arguments", {}).get("target_class", "")).startswith(outer_cls + "$")
                                )
                                has_inv = any(t["tool"] == "sootup_find_invocations" for t in tool_traces)
                                if prior_inner_inspections >= 1 and not has_inv:
                                    tool_result += (
                                        "\n\n[Analysis Tip: Instead of inspecting inner classes one by one with "
                                        "sootup_inspect_method, call sootup_find_invocations (with signature_filter "
                                        "if overloaded) on the shared callee method to view ALL matching sites across "
                                        "ALL inner classes and ALL other files in a single step.]"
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
                        broad_inv_called = any(
                            t["tool"] == "sootup_find_invocations"
                            and (
                                t.get("arguments", {}).get("target_class") == "*"
                                or not any(
                                    str(t.get("arguments", {}).get("target_class", "")).endswith(Path(lf).stem)
                                    for lf in localized_files if lf
                                )
                            )
                            for t in tool_traces
                        )
                        if single_file and not self._reflection_asked and iteration < self.max_iterations:
                            self._reflection_asked = True
                            print(f"  -> [Condition C] Single-file diagnosis detected. Prompting cross-file verification...", flush=True)
                            missing_broad_note = (
                                "OBSERVATION FROM YOUR TOOL TRACE: You have NOT yet called `sootup_find_invocations` "
                                "with `target_class='*'` or on any external library/helper class outside your single file.\n"
                                if not broad_inv_called else ""
                            )
                            messages.append({"role": "assistant", "content": resp.content or ""})
                            messages.append({
                                "role": "user",
                                "content": (
                                    "CROSS-FILE VERIFICATION STEP: You have currently identified at most 1 file.\n"
                                    + missing_broad_note +
                                    "In real-world Java projects, defects frequently span multiple non-local files across inheritance trees, factory methods, or shared API callers.\n"
                                    "CRITICAL CHECKS USING SOOTUP:\n"
                                    "1. SHARED API / LIBRARY CALL AUDIT: Identify the faulty method call or library API used inside your localized file. Call sootup_find_invocations (with target_class='*' or the callee class, and signature_filter if overloaded) to check `Container sites overview` across ALL other production files.\n"
                                    "2. UTILITY PIPELINE 1-HOP TRACE: If `Container sites overview` shows a utility/helper method (or `(via ...)` factory method) in another container calling that API, run sootup_find_invocations on that helper method AND any enclosing wrapper method in the same utility class to discover upstream spec/builder/caller classes that pass unfiltered inputs into it.\n"
                                    "3. INHERITANCE & FACTORY AUDIT: Call sootup_hierarchy (with target_method) on the abstract base class or interface of the component you edited, and inspect sibling subclasses or factory-instantiated anonymous inner classes in all OTHER declaring outer files.\n"
                                    "4. COMPARE JIMPLE OR SOURCE: Verify with sootup_inspect_method and read_source_file whether any sibling file shares the exact same faulty pattern before concluding.\n"
                                    "Invoke SootUp tools now (especially `sootup_find_invocations` if not run repo-wide yet), then provide your updated diagnosis JSON including all affected files."
                                )
                            })
                            continue
                        if (
                            single_file
                            and self._reflection_asked
                            and not self._broad_inv_nudge_asked
                            and not broad_inv_called
                            and iteration < self.max_iterations
                        ):
                            self._broad_inv_nudge_asked = True
                            print(f"  -> [Condition C] Still single-file with zero repo-wide sootup_find_invocations. Enforcing 1 cross-file API check...", flush=True)
                            messages.append({"role": "assistant", "content": resp.content or ""})
                            messages.append({
                                "role": "user",
                                "content": (
                                    "ACTION REQUIRED: You still have not executed `sootup_find_invocations` across the repository "
                                    "(`target_class='*'` or external callee class). Execute `sootup_find_invocations` now on the "
                                    "problematic method/API call inside your localized code, inspect any utility/helper containers and "
                                    "their callers returned in `Container sites overview`, and then output your final JSON diagnosis."
                                )
                            })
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
