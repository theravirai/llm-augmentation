import json
from pathlib import Path
from typing import Any, Dict, List, Optional

from llm_augmentation.evaluation.metrics import EvaluationReport

class MarkdownReporter:
    """
    Generates academic Markdown benchmark reports and condition comparison tables.
    """

    @classmethod
    def generate_task_report(
        cls,
        report: EvaluationReport,
        traces: Optional[List[Dict[str, Any]]] = None,
        raw_output: Optional[str] = None,
        repair_trace: Optional[Dict[str, Any]] = None,
        verification_trace: Optional[List[Dict[str, Any]]] = None,
    ) -> str:
        md = []
        md.append(f"# Fault Localization Report: `{report.task_id}`\n")
        md.append(f"**Condition:** {report.condition}  ")
        md.append(f"**Model:** {report.model}  ")
        if report.target_commit:
            commit_info = f"`{report.target_commit}`"
            if report.target_commit_subject:
                commit_info += f" ({report.target_commit_subject})"
            md.append(f"**Target Commit:** {commit_info} [Verified Faulty Base Commit]  ")
        md.append(f"**Compilation Status:** {report.compilation_status}  ")
        md.append(f"**Exact File Match:** {'✅ Yes' if report.exact_file_match else '❌ No'}  ")
        md.append(f"**All Files + Fault Region (Method or ≤25L):** {'✅ Yes' if report.fault_window_localized else '❌ No'}  \n")

        md.append("## RQ1: Localization Accuracy")
        md.append("| Metric | Value |")
        md.append("| :--- | :--- |")
        md.append(f"| File Recall | {report.file_recall * 100:.1f}% |")
        md.append(f"| File Precision | {report.file_precision * 100:.1f}% |")
        md.append(f"| File F1-Score | {report.file_f1 * 100:.1f}% |")
        md.append(f"| Method Hit | {'✅ Yes' if report.method_hit else '❌ No'} ({', '.join(report.matched_methods) or 'None'}) |")
        line_dist_str = f"{report.min_line_distance:.1f} lines" if report.min_line_distance is not None else "N/A"
        md.append(f"| Min Line Proximity | {line_dist_str} |")
        md.append(f"| All Files + Fault Region (Method or ≤25L) | {'✅ Yes' if report.fault_window_localized else '❌ No'} |")
        md.append("")

        md.append("### File Identification Details")
        md.append(f"- **Gold Files ({len(report.gold_files)}):** `{', '.join(report.gold_files)}`")
        md.append(f"- **Predicted Files ({len(report.predicted_files)}):** `{', '.join(report.predicted_files) or 'None'}`")
        md.append(f"- **Matched Files ({len(report.matched_files)}):** `{', '.join(report.matched_files) or 'None'}`")
        if report.missed_files:
            md.append(f"- **Missed Files ({len(report.missed_files)}):** `{', '.join(report.missed_files)}`")
        if report.spurious_files:
            md.append(f"- **Spurious Files ({len(report.spurious_files)}):** `{', '.join(report.spurious_files)}`")
        md.append("")

        md.append("## RQ2: Efficiency & Cost")
        md.append("| Metric | Value |")
        md.append("| :--- | :--- |")
        md.append(f"| Tool Calls Count | {report.tool_calls_count} ({report.source_tool_calls} Source, {report.mcp_tool_calls} SootUp MCP) |")
        md.append(f"| Prompt Tokens | {report.prompt_tokens} |")
        md.append(f"| Completion Tokens | {report.completion_tokens} |")
        md.append(f"| Total Tokens | {report.total_tokens} |")
        md.append(f"| Execution Latency | {report.latency_seconds:.2f}s |")
        md.append("")

        if report.repair_executed or report.swebench_evaluated:
            md.append("## RQ1b: Downstream Patch Synthesis & SWE-bench Verification")
            md.append("| Metric | Value |")
            md.append("| :--- | :--- |")
            md.append(f"| Patch Generated | {'✅ Yes' if report.patch_generated else '❌ No'} ({report.repair_attempts} attempt(s)) |")
            if report.compile_checked:
                md.append(f"| Container Compile / Style Check | {'✅ Passed' if report.compile_passed else '❌ Failed'} |")
                if report.baseline_test_passed is not None:
                    md.append(f"| Baseline Smoke Test | {'✅ Passed' if report.baseline_test_passed else '❌ Failed'} |")
            if report.self_test_generated:
                st_valid_str = "✅ Valid (failed on base)" if report.self_test_valid else "❌ Invalid / Not reproduced"
                st_pass_str = "N/A" if report.self_test_passed is None else ("✅ Passed" if report.self_test_passed else "❌ Failed")
                md.append(f"| Self-Generated Test (`{report.self_test_class or 'N/A'}`) | {st_valid_str} |")
                md.append(f"| Self-Test on Patch | {st_pass_str} (retries: {report.self_test_retries}) |")
            if report.swebench_evaluated:
                p2p_str = f"{report.p2p_passed}/{report.p2p_total}" if report.p2p_total > 0 else "0/0 (none in task)"
                if report.verification_attempts > 0:
                    md.append(
                        f"| Verification Attempts | {report.verification_attempts} "
                        f"(feedback: `{report.verification_feedback_mode}`) |"
                    )
                    md.append(
                        f"| Initial SWE-bench Resolved (Pass@1) | "
                        f"{'✅ Yes' if report.initial_swebench_resolved else '❌ No'} "
                        f"({report.initial_f2p_passed}/{report.initial_f2p_total} F2P) |"
                    )
                md.append(f"| Patch Applied cleanly | {'✅ Yes' if report.patch_applied else '❌ No'} |")
                md.append(f"| FAIL_TO_PASS | {report.f2p_passed}/{report.f2p_total} |")
                md.append(f"| PASS_TO_PASS | {p2p_str} |")
                md.append(f"| SWE-bench Resolved | {'✅ Yes' if report.swebench_resolved else '❌ No'} |")
                if report.swebench_failure_reason:
                    md.append(f"| Resolution Notes | {report.swebench_failure_reason} |")
            md.append(f"| Repair Tokens | {report.repair_tokens} |")
            md.append(f"| Repair Latency | {report.repair_latency_seconds:.2f}s |")
            if report.verification_latency_seconds > 0:
                md.append(f"| Verification Latency | {report.verification_latency_seconds:.2f}s |")
            md.append("")

        if traces:
            md.append("## Step-by-Step Tool Execution Trace")
            md.append("| Step | Tool Type | Tool Name | Arguments | Output Preview |")
            md.append("| :--- | :--- | :--- | :--- | :--- |")
            for idx, tr in enumerate(traces, start=1):
                tool_name = tr.get("tool", "unknown")
                is_mcp = tool_name.startswith("sootup_")
                tool_type = "SootUp MCP" if is_mcp else "Source Tool"
                args_str = json.dumps(tr.get("arguments", {}))
                if len(args_str) > 80:
                    args_str = args_str[:77] + "..."
                args_cell = f"`{args_str}`"
                preview = (tr.get("output_preview") or tr.get("result_snippet", "")).replace("\n", " ").replace("|", "\\|").strip()
                if len(preview) > 100:
                    preview = preview[:97] + "..."
                md.append(f"| {idx} | {tool_type} | `{tool_name}` | {args_cell} | {preview} |")
            md.append("")

        if raw_output:
            md.append("## LLM Model Final Diagnosis")
            md.append("```json")
            md.append(raw_output.strip())
            md.append("```\n")

        if repair_trace and repair_trace.get("attempts"):
            md.extend(cls._format_repair_attempts_markdown(repair_trace))

        if verification_trace:
            md.extend(cls._format_verification_attempts_markdown(verification_trace))

        if report.system_prompt or report.initial_user_prompt:
            md.append("## Turn 1: Initial Prompts Given to Subject LLM\n")
            if report.system_prompt:
                md.append("<details>")
                md.append("<summary><b>View System Prompt</b></summary>\n")
                md.append("```text")
                md.append(report.system_prompt.strip())
                md.append("```")
                md.append("</details>\n")
            if report.initial_user_prompt:
                md.append("<details>")
                md.append("<summary><b>View Initial User Prompt</b></summary>\n")
                md.append("```text")
                md.append(report.initial_user_prompt.strip())
                md.append("```")
                md.append("</details>\n")

        return "\n".join(md)

    @staticmethod
    def _format_repair_attempts_markdown(repair_trace: Dict[str, Any]) -> List[str]:
        """Formats per-attempt Stage-2 patch synthesis prompts, patches, and compile errors."""
        md: List[str] = ["## Stage-2 Repair Attempts"]
        md.append("| Attempt | Verification Round | Status | Compile Check | Tokens | Latency |")
        md.append("| :--- | :--- | :--- | :--- | :--- | :--- |")
        attempts = repair_trace.get("attempts", [])
        for att in attempts:
            num = att.get("attempt", "?")
            v_round = att.get("verification_attempt", 1)
            status = att.get("status", "unknown")
            if att.get("compile_checked"):
                comp_str = "✅ Passed" if att.get("compile_passed") else "❌ Failed"
            else:
                comp_str = "Not run"
            tok = att.get("token_usage", {}).get("total_tokens", 0)
            lat = att.get("latency_seconds", 0.0)
            md.append(f"| {num} | {v_round} | `{status}` | {comp_str} | {tok} | {lat:.2f}s |")
        md.append("")

        sys_prompt = repair_trace.get("system_prompt", "")
        if sys_prompt:
            md.append("<details>")
            md.append("<summary><b>View Stage-2 System Prompt</b></summary>\n")
            md.append("```text")
            md.append(sys_prompt.strip())
            md.append("```")
            md.append("</details>\n")

        for att in attempts:
            num = att.get("attempt", "?")
            status = att.get("status", "unknown")
            md.append(f"### Repair Attempt {num} (`{status}`)")
            if att.get("warnings"):
                md.append(f"- **Warnings:** {', '.join(att['warnings'])}")
            if att.get("user_prompt"):
                md.append("<details>")
                md.append(f"<summary><b>Attempt {num}: User Prompt</b></summary>\n")
                md.append("```text")
                md.append(att["user_prompt"].strip())
                md.append("```")
                md.append("</details>\n")
            if att.get("raw_response"):
                md.append("<details>")
                md.append(f"<summary><b>Attempt {num}: Raw LLM Response</b></summary>\n")
                md.append("```text")
                md.append(att["raw_response"].strip())
                md.append("```")
                md.append("</details>\n")
            if att.get("model_patch"):
                md.append("<details>")
                md.append(f"<summary><b>Attempt {num}: Generated Patch</b></summary>\n")
                md.append("```diff")
                md.append(att["model_patch"].strip())
                md.append("```")
                md.append("</details>\n")
            if att.get("compile_error"):
                md.append("<details>")
                md.append(f"<summary><b>Attempt {num}: Compile / Test Error</b></summary>\n")
                md.append("```text")
                md.append(att["compile_error"].strip())
                md.append("```")
                md.append("</details>\n")

        return md

    @staticmethod
    def _format_verification_attempts_markdown(verification_trace: List[Dict[str, Any]]) -> List[str]:
        """Formats per-attempt Stage-3 SWE-bench verification rounds and feedback."""
        md: List[str] = ["## Stage-3 Verification Attempts"]
        md.append("| Verification Attempt | Feedback Mode | Applied | F2P | P2P | Resolved | Eval Latency |")
        md.append("| :--- | :--- | :--- | :--- | :--- | :--- | :--- |")
        for vt in verification_trace:
            v_num = vt.get("verification_attempt", "?")
            mode = vt.get("feedback_mode", "none")
            applied = "✅ Yes" if vt.get("patch_applied") else "❌ No"
            f2p = f"{vt.get('f2p_passed', 0)}/{vt.get('f2p_total', 0)}"
            p2p = f"{vt.get('p2p_passed', 0)}/{vt.get('p2p_total', 0)}"
            resolved = "✅ Yes" if vt.get("resolved") else "❌ No"
            lat = vt.get("eval_duration_seconds", 0.0)
            md.append(f"| {v_num} | `{mode}` | {applied} | {f2p} | {p2p} | {resolved} | {lat:.2f}s |")
        md.append("")

        for vt in verification_trace:
            v_num = vt.get("verification_attempt", "?")
            status_lbl = "Resolved" if vt.get("resolved") else "Failed"
            md.append(f"### Verification Attempt {v_num} ({status_lbl})")
            if vt.get("failure_reason"):
                md.append(f"- **Failure Reason:** {vt['failure_reason']}")
            if vt.get("feedback_summary"):
                md.append("<details>")
                md.append(f"<summary><b>Verification Attempt {v_num}: Feedback Sent to LLM</b></summary>\n")
                md.append("```text")
                md.append(vt["feedback_summary"].strip())
                md.append("```")
                md.append("</details>\n")
            if vt.get("model_patch"):
                md.append("<details>")
                md.append(f"<summary><b>Verification Attempt {v_num}: Evaluated Patch</b></summary>\n")
                md.append("```diff")
                md.append(vt["model_patch"].strip())
                md.append("```")
                md.append("</details>\n")

        return md

    @classmethod
    def generate_batch_report(
        cls,
        summary: Dict[str, Any],
        reports: List[EvaluationReport],
        title: str = "Benchmark Evaluation Report"
    ) -> str:
        md = []
        md.append(f"# {title}\n")
        md.append(f"**Total Tasks:** {summary.get('total_tasks', 0)}  ")
        md.append(f"**Compilable Tasks:** {summary.get('compilable_tasks', 0)} ({summary.get('compilation_rate', 0)}%)  \n")

        md.append("## Overall Benchmark Summary (RQ1 & RQ2)")
        md.append("| Metric | Result |")
        md.append("| :--- | :--- |")
        md.append(f"| Mean File Recall | **{summary.get('mean_file_recall', 0)}%** |")
        md.append(f"| Mean File Precision | **{summary.get('mean_file_precision', 0)}%** |")
        md.append(f"| Mean File F1 | **{summary.get('mean_file_f1', 0)}%** |")
        md.append(f"| Exact File Match Rate | **{summary.get('exact_file_match_rate', 0)}%** |")
        md.append(f"| Method Hit Rate | **{summary.get('method_hit_rate', 0)}%** |")
        md.append(f"| Downstream Patch Resolution Rate | **{summary.get('patch_resolution_rate', 0)}%** |")
        md.append(f"| Avg Tokens per Task | {summary.get('avg_tokens_per_task', 0)} |")
        md.append(f"| Avg Tool Calls per Task | {summary.get('avg_tool_calls_per_task', 0)} |")
        md.append(f"| Avg Latency per Task | {summary.get('avg_latency_seconds', 0)}s |")
        md.append("")

        md.append("## Per-Task Breakdown")
        md.append("| Task ID | Cond | Gold Files | Matched | Recall | Precision | Method Hit | Exact Match | Resolved | Latency |")
        md.append("| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |")
        for r in reports:
            exact_str = "✅" if r.exact_file_match else "❌"
            meth_str = "✅" if r.method_hit else "❌"
            res_str = "✅" if r.patch_resolved else "❌"
            md.append(
                f"| `{r.task_id}` | {r.condition} | {len(r.gold_files)} | {len(r.matched_files)} | "
                f"{r.file_recall*100:.0f}% | {r.file_precision*100:.0f}% | {meth_str} | {exact_str} | {res_str} | {r.latency_seconds:.1f}s |"
            )

        return "\n".join(md)

    @classmethod
    def generate_comparison_table(cls, reports_by_condition: Dict[str, EvaluationReport]) -> str:
        """
        Produces a side-by-side comparison table for Conditions A, B, and C.
        """
        md = []
        task_id = next(iter(reports_by_condition.values())).task_id if reports_by_condition else "Unknown"
        md.append(f"# Three-Condition Comparative Evaluation: `{task_id}`\n")

        conds = ["A", "B", "C"]
        rA = reports_by_condition.get("A")
        rB = reports_by_condition.get("B")
        rC = reports_by_condition.get("C")

        first_rep = rA or rB or rC
        if first_rep and first_rep.target_commit:
            commit_lbl = f"`{first_rep.target_commit}`"
            if first_rep.target_commit_subject:
                commit_lbl += f" ({first_rep.target_commit_subject})"
            md.append(f"**Verified Target Commit:** {commit_lbl}\n")

        md.append("| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |")
        md.append("| :--- | :--- | :--- | :--- |")

        def val(report, attr, fmt=lambda x: str(x)):
            return fmt(getattr(report, attr)) if report else "N/A"

        def tool_calls_fmt(report):
            if not report:
                return "N/A"
            return f"{report.tool_calls_count} ({report.source_tool_calls} Source, {report.mcp_tool_calls} SootUp MCP)"

        md.append(f"| **File Recall** | {val(rA, 'file_recall', lambda x: f'{x*100:.0f}%')} | {val(rB, 'file_recall', lambda x: f'{x*100:.0f}%')} | {val(rC, 'file_recall', lambda x: f'{x*100:.0f}%')} |")
        md.append(f"| **File Precision** | {val(rA, 'file_precision', lambda x: f'{x*100:.0f}%')} | {val(rB, 'file_precision', lambda x: f'{x*100:.0f}%')} | {val(rC, 'file_precision', lambda x: f'{x*100:.0f}%')} |")
        md.append(f"| **Exact Match** | {val(rA, 'exact_file_match', lambda x: '✅ Yes' if x else '❌ No')} | {val(rB, 'exact_file_match', lambda x: '✅ Yes' if x else '❌ No')} | {val(rC, 'exact_file_match', lambda x: '✅ Yes' if x else '❌ No')} |")
        md.append(f"| **Method Hit** | {val(rA, 'method_hit', lambda x: '✅ Yes' if x else '❌ No')} | {val(rB, 'method_hit', lambda x: '✅ Yes' if x else '❌ No')} | {val(rC, 'method_hit', lambda x: '✅ Yes' if x else '❌ No')} |")
        md.append(f"| **Min Line Distance** | {val(rA, 'min_line_distance', lambda x: f'{x:.1f} lines' if x is not None else 'N/A')} | {val(rB, 'min_line_distance', lambda x: f'{x:.1f} lines' if x is not None else 'N/A')} | {val(rC, 'min_line_distance', lambda x: f'{x:.1f} lines' if x is not None else 'N/A')} |")
        md.append(f"| **All Files + Fault Region (Method or ≤25L)** | {val(rA, 'fault_window_localized', lambda x: '✅ Yes' if x else '❌ No')} | {val(rB, 'fault_window_localized', lambda x: '✅ Yes' if x else '❌ No')} | {val(rC, 'fault_window_localized', lambda x: '✅ Yes' if x else '❌ No')} |")
        md.append(f"| **Tool Calls Breakdown** | {tool_calls_fmt(rA)} | {tool_calls_fmt(rB)} | {tool_calls_fmt(rC)} |")
        md.append(f"| **Total Tokens** | {val(rA, 'total_tokens')} | {val(rB, 'total_tokens')} | {val(rC, 'total_tokens')} |")
        md.append(f"| **Latency** | {val(rA, 'latency_seconds', lambda x: f'{x:.1f}s')} | {val(rB, 'latency_seconds', lambda x: f'{x:.1f}s')} | {val(rC, 'latency_seconds', lambda x: f'{x:.1f}s')} |")

        any_repair = any(r and (r.repair_executed or r.swebench_evaluated) for r in (rA, rB, rC))
        if any_repair:
            def f2p_fmt(r):
                if not r or not r.swebench_evaluated:
                    return "N/A"
                return f"{r.f2p_passed}/{r.f2p_total}"

            def p2p_fmt(r):
                if not r or not r.swebench_evaluated:
                    return "N/A"
                if r.p2p_total == 0:
                    return "0/0 (none in task)"
                return f"{r.p2p_passed}/{r.p2p_total}"

            md.append(f"| **Patch Generated** | {val(rA, 'patch_generated', lambda x: '✅ Yes' if x else '❌ No')} | {val(rB, 'patch_generated', lambda x: '✅ Yes' if x else '❌ No')} | {val(rC, 'patch_generated', lambda x: '✅ Yes' if x else '❌ No')} |")
            md.append(f"| **Container Compile Pass** | {val(rA, 'compile_passed', lambda x: '✅ Yes' if x else '❌ No')} | {val(rB, 'compile_passed', lambda x: '✅ Yes' if x else '❌ No')} | {val(rC, 'compile_passed', lambda x: '✅ Yes' if x else '❌ No')} |")
            if any(r and r.baseline_test_passed is not None for r in (rA, rB, rC)):
                fmt_base = lambda x: 'N/A' if x is None else ('✅ Yes' if x else '❌ No')
                md.append(f"| **Baseline Smoke Test** | {val(rA, 'baseline_test_passed', fmt_base)} | {val(rB, 'baseline_test_passed', fmt_base)} | {val(rC, 'baseline_test_passed', fmt_base)} |")
            if any(r and r.self_test_generated for r in (rA, rB, rC)):
                fmt_st = lambda x: 'N/A' if x is None else ('✅ Yes' if x else '❌ No')
                md.append(f"| **Self-Test Valid (Base Fail)** | {val(rA, 'self_test_valid', lambda x: '✅ Yes' if x else '❌ No')} | {val(rB, 'self_test_valid', lambda x: '✅ Yes' if x else '❌ No')} | {val(rC, 'self_test_valid', lambda x: '✅ Yes' if x else '❌ No')} |")
                md.append(f"| **Self-Test Passed (Patch)** | {val(rA, 'self_test_passed', fmt_st)} | {val(rB, 'self_test_passed', fmt_st)} | {val(rC, 'self_test_passed', fmt_st)} |")
                md.append(f"| **Self-Test Impl Retries** | {val(rA, 'self_test_retries')} | {val(rB, 'self_test_retries')} | {val(rC, 'self_test_retries')} |")
            md.append(f"| **FAIL_TO_PASS** | {f2p_fmt(rA)} | {f2p_fmt(rB)} | {f2p_fmt(rC)} |")
            md.append(f"| **PASS_TO_PASS** | {p2p_fmt(rA)} | {p2p_fmt(rB)} | {p2p_fmt(rC)} |")
            any_multi_verify = any(r and r.verification_attempts > 1 for r in (rA, rB, rC))
            if any_multi_verify:
                md.append(
                    f"| **Initial Resolved (Pass@1)** | {val(rA, 'initial_swebench_resolved', lambda x: '✅ Yes' if x else '❌ No')} | "
                    f"{val(rB, 'initial_swebench_resolved', lambda x: '✅ Yes' if x else '❌ No')} | "
                    f"{val(rC, 'initial_swebench_resolved', lambda x: '✅ Yes' if x else '❌ No')} |"
                )
                md.append(
                    f"| **Verification Attempts** | {val(rA, 'verification_attempts')} | "
                    f"{val(rB, 'verification_attempts')} | {val(rC, 'verification_attempts')} |"
                )
            md.append(f"| **SWE-bench Resolved** | {val(rA, 'swebench_resolved', lambda x: '✅ Yes' if x else '❌ No')} | {val(rB, 'swebench_resolved', lambda x: '✅ Yes' if x else '❌ No')} | {val(rC, 'swebench_resolved', lambda x: '✅ Yes' if x else '❌ No')} |")

        return "\n".join(md)
