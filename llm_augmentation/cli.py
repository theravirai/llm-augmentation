import argparse
import json
import sys
import time
from pathlib import Path
from typing import Dict, List, Optional

from llm_augmentation.config import load_config
from llm_augmentation.benchmark.task_loader import TaskLoader
from llm_augmentation.benchmark.repo_manager import RepoManager, RepoContext
from llm_augmentation.mcp.client import McpClient
from llm_augmentation.agents import (
    ConditionAAgent,
    ConditionBAgent,
    ConditionCAgent,
    LLMGateway
)
from llm_augmentation.evaluation.evaluator import Evaluator
from llm_augmentation.evaluation.metrics import EvaluationReport
from llm_augmentation.evaluation.swebench_runner import SweBenchRunner
from llm_augmentation.repair import PatchSynthesizer, SelfTestGenerator, SelfTestSpec
from llm_augmentation.reporting import JsonLogger, MarkdownReporter

def _add_repair_args(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "--with-repair",
        action="store_true",
        help="Synthesize candidate bug-fix patches strictly scoped to Stage-1 localized files and export SWE-bench .jsonl"
    )
    parser.add_argument(
        "--compile-retries",
        type=int,
        default=None,
        help="Max container compile/checkstyle retries during Stage-2 patch synthesis (defaults to config swebench.max_compile_retries)"
    )
    parser.add_argument(
        "--swebench-eval",
        action="store_true",
        help="Run official SWE-bench Docker F2P/P2P harness evaluation on synthesized patches (implies --with-repair)"
    )
    parser.add_argument(
        "--swebench-python",
        default=None,
        help="Optional path to Python interpreter with swebench installed"
    )
    parser.add_argument(
        "--swebench-retries",
        type=int,
        default=None,
        help="Max Stage-3 SWE-bench verification retries using feedback (defaults to config swebench.max_verification_retries)"
    )
    parser.add_argument(
        "--verification-feedback",
        choices=["sanitized", "full"],
        default=None,
        help="Stage-3 failure feedback mode sent to LLM on verification retries (defaults to config swebench.verification_feedback_mode)"
    )
    parser.add_argument(
        "--with-self-test",
        action="store_true",
        help="Generate and cache one shared frozen regression test per task (zero-oracle, from issue + base_commit only) to verify Stage-2 patches before single-shot SWE-bench eval"
    )
    parser.add_argument(
        "--self-test-retries",
        type=int,
        default=None,
        help="Max Stage-2 implementation retries when the frozen self-generated test fails (defaults to config swebench.max_self_test_retries)"
    )
    parser.add_argument(
        "--refresh-self-test",
        action="store_true",
        help="Force regeneration of cached shared self-test under datasets/self_tests/"
    )

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="llm-augmentation",
        description="LLM-Augmented Java Program Analysis and Fault Localization Framework (Conditions A, B, C)"
    )
    subparsers = parser.add_subparsers(dest="command", help="Available subcommands")

    # Subcommand: run
    run_parser = subparsers.add_parser("run", help="Run fault localization on a single benchmark task")
    run_parser.add_argument(
        "-c", "--condition",
        choices=["A", "B", "C", "a", "b", "c"],
        required=True,
        help="Experimental Condition: A (Source Only), B (Precomputed Static Facts), C (On-Demand MCP)"
    )
    run_parser.add_argument(
        "-t", "--task",
        required=True,
        help="Task ID to analyze (e.g. 'google__gson-2158' or 'apache__druid-14136')"
    )
    run_parser.add_argument(
        "-m", "--model",
        default=None,
        help="LLM Model to use (defaults to config: gpt-oss-120b)"
    )
    run_parser.add_argument(
        "-d", "--dataset",
        default=None,
        help="Path to SWE-Bench Java dataset JSON file"
    )
    run_parser.add_argument(
        "-o", "--output-dir",
        default=None,
        help="Directory to save execution traces and evaluation results (defaults to results/single_runs/cond_{condition}/{task_id})"
    )
    run_parser.add_argument(
        "--target-dir",
        default=None,
        help="Path to compiled target classes directory (overrides auto-detection)"
    )
    run_parser.add_argument(
        "-r", "--refresh-facts",
        action="store_true",
        help="Force re-extraction of precomputed static facts for Condition B (bypasses cache in datasets/precomputed_facts/)"
    )
    _add_repair_args(run_parser)

    # Subcommand: benchmark
    bench_parser = subparsers.add_parser("benchmark", help="Run automated benchmark batch without human intervention")
    bench_parser.add_argument(
        "-d", "--dataset",
        required=True,
        help="Path to SWE-Bench Java dataset JSON file (e.g. datasets/gson_tasks.json)"
    )
    bench_parser.add_argument(
        "-c", "--condition",
        choices=["A", "B", "C", "a", "b", "c"],
        required=True,
        help="Experimental Condition: A, B, or C"
    )
    bench_parser.add_argument(
        "-m", "--model",
        default=None,
        help="LLM Model to use"
    )
    bench_parser.add_argument(
        "-o", "--output-dir",
        default=None,
        help="Directory to store evaluation metrics and reports (defaults to results/benchmarks/{dataset}/cond_{condition})"
    )
    bench_parser.add_argument(
        "--timeout-per-task",
        type=int,
        default=300,
        help="Max timeout per task in seconds (default: 300)"
    )
    bench_parser.add_argument(
        "--limit",
        type=int,
        default=None,
        help="Limit number of tasks to run (useful for quick dry runs)"
    )
    bench_parser.add_argument(
        "-r", "--refresh-facts",
        action="store_true",
        help="Force re-extraction of precomputed static facts for Condition B (bypasses cache in datasets/precomputed_facts/)"
    )

    # Subcommand: compare
    comp_parser = subparsers.add_parser("compare", help="Compare Conditions A, B, and C on a task")
    comp_parser.add_argument(
        "-t", "--task",
        required=True,
        help="Task ID to compare across conditions"
    )
    comp_parser.add_argument(
        "-m", "--model",
        default=None,
        help="LLM Model to use"
    )
    comp_parser.add_argument(
        "-o", "--output-dir",
        default=None,
        help="Directory to store comparative report (defaults to results/comparisons/{repo_slug}/{task_id})"
    )
    comp_parser.add_argument(
        "--target-dir",
        default=None,
        help="Optional explicit path to target/classes directory or comma-separated directories"
    )
    comp_parser.add_argument(
        "-r", "--refresh-facts",
        action="store_true",
        help="Force re-extraction of precomputed static facts for Condition B (bypasses cache in datasets/precomputed_facts/)"
    )
    _add_repair_args(comp_parser)

    # Subcommand: tools (Direct MCP tool execution utility)
    tool_parser = subparsers.add_parser("tools", help="Directly query SootUp MCP static analysis tools")
    tool_parser.add_argument(
        "tool_name",
        choices=["hierarchy", "inspect-method", "find-allocations", "find-invocations", "callgraph"],
        help="Primitive tool name to execute"
    )
    tool_parser.add_argument("--target-class", help="Target Java class name")
    tool_parser.add_argument("--target-method", help="Target Java method name")
    tool_parser.add_argument("--scope-class", help="Optional enclosing scope class")
    tool_parser.add_argument("--algorithm", default="cha", help="Callgraph algorithm: cha, rta, or spark")
    tool_parser.add_argument("--entry-class", help="Entry point class for callgraph")
    tool_parser.add_argument("--entry-method", help="Entry point method for callgraph")
    tool_parser.add_argument("--return-type", default="void", help="Return type for callgraph entry point")
    tool_parser.add_argument("--target-dir", required=True, help="Path to compiled target classes directory")

    return parser

def get_agent(condition: str, model: str, config: Dict, refresh_facts: bool = False):
    cond = condition.upper()
    engine_dir = Path(__file__).resolve().parent.parent / config["paths"]["sootup_engine_dir"]
    gateway = LLMGateway(default_model=model)
    defaults = config.get("defaults", {})
    max_iter = defaults.get("max_tool_iterations", 15)
    token_budget = defaults.get("token_budget")

    if cond == "A":
        return ConditionAAgent(
            model=model,
            gateway=gateway,
            max_iterations=max_iter,
            token_budget=token_budget,
        )
    elif cond == "B":
        return ConditionBAgent(
            model=model,
            gateway=gateway,
            sootup_engine_dir=engine_dir,
            max_iterations=max_iter,
            refresh_facts=refresh_facts,
            token_budget=token_budget,
        )
    elif cond == "C":
        return ConditionCAgent(
            model=model,
            gateway=gateway,
            sootup_engine_dir=engine_dir,
            max_iterations=max_iter,
            token_budget=token_budget,
        )
    else:
        raise ValueError(f"Unknown condition: {condition}")

def _attach_repair_and_swebench(
    report: EvaluationReport,
    res,
    task,
    repo_context: RepoContext,
    args,
    config: Dict,
    model: str,
    output_dir: Path,
    self_test_spec: Optional[SelfTestSpec] = None,
) -> Optional[Dict]:
    """
    Executes optional Stage-2 patch synthesis (with optional frozen shared self-test)
    and single-shot Stage-3 SWE-bench Docker F2P/P2P verification.
    Mutates `report` with RQ1b metrics and returns optional trace payload dictionary.
    """
    do_swebench = getattr(args, "swebench_eval", False)
    do_repair = getattr(args, "with_repair", False) or do_swebench
    if not do_repair:
        return None

    sb_cfg = config.get("swebench", {})
    sb_python = getattr(args, "swebench_python", None) or sb_cfg.get("python_bin")
    dataset_name = sb_cfg.get("dataset_name", "SWE-bench/SWE-bench_Multilingual")
    docker_platform = sb_cfg.get("docker_platform", "linux/amd64")
    compile_retries = (
        args.compile_retries
        if getattr(args, "compile_retries", None) is not None
        else sb_cfg.get("max_compile_retries", 2)
    )
    self_test_retries = (
        args.self_test_retries
        if getattr(args, "self_test_retries", None) is not None
        else sb_cfg.get("max_self_test_retries", 2)
    )
    verification_retries = (
        args.swebench_retries
        if getattr(args, "swebench_retries", None) is not None
        else sb_cfg.get("max_verification_retries", 0)
    )
    feedback_mode = (
        args.verification_feedback
        if getattr(args, "verification_feedback", None) is not None
        else sb_cfg.get("verification_feedback_mode", "sanitized")
    )

    if self_test_spec is None and getattr(args, "with_self_test", False):
        st_dir = Path(config.get("paths", {}).get("self_tests_dir", "datasets/self_tests"))
        st_gen = SelfTestGenerator(
            model=model,
            gateway=LLMGateway(default_model=model),
            cache_dir=st_dir,
            swebench_python=sb_python,
            dataset_name=dataset_name,
            docker_platform=docker_platform,
            refresh=getattr(args, "refresh_self_test", False),
        )
        self_test_spec = st_gen.generate_or_load(task, repo_context)

    synthesizer = PatchSynthesizer(
        model=model,
        gateway=LLMGateway(default_model=model),
        max_compile_retries=compile_retries,
        max_self_test_retries=self_test_retries,
        swebench_python=sb_python,
        dataset_name=dataset_name,
        docker_platform=docker_platform,
    )
    model_label = f"{model}-cond-{report.condition}"

    def _populate_self_test_report(rep: EvaluationReport, sr) -> None:
        rep.self_test_generated = sr.self_test_generated
        rep.self_test_valid = sr.self_test_valid
        rep.self_test_passed = sr.self_test_passed
        rep.self_test_retries = sr.self_test_retries
        rep.self_test_tokens = sr.self_test_tokens
        rep.self_test_latency_seconds = sr.self_test_latency_seconds
        rep.self_test_rel_path = sr.self_test_rel_path
        rep.self_test_class = sr.self_test_class

    if not do_swebench:
        print(f"  -> [Stage 2] Synthesizing scoped patch for {task.instance_id} Condition {report.condition} (compile_retries={compile_retries})...", flush=True)
        synth_res = synthesizer.synthesize(task, repo_context, res, self_test_spec=self_test_spec)
        report.repair_executed = True
        report.patch_generated = bool(synth_res.model_patch.strip())
        report.compile_checked = synth_res.compile_checked
        report.compile_passed = synth_res.compile_passed
        report.baseline_test_passed = synth_res.baseline_test_passed
        _populate_self_test_report(report, synth_res)
        report.repair_attempts = synth_res.repair_attempts
        report.repair_tokens = synth_res.token_usage.get("total_tokens", 0)
        report.repair_latency_seconds = synth_res.latency_seconds

        patch_file = output_dir / f"{task.instance_id}_cond_{report.condition}_patch.diff"
        patch_file.write_text(synth_res.model_patch, encoding="utf-8")

        pred_file = output_dir / f"{task.instance_id}_cond_{report.condition}_pred.jsonl"
        SweBenchRunner.export_predictions(
            [{
                "instance_id": task.instance_id,
                "model_name_or_path": model_label,
                "model_patch": synth_res.model_patch,
            }],
            pred_file,
        )
        return {"patch_synthesis": synth_res.to_dict()}

    sb_work_dir = Path("scratch/swebench_runs")
    outcome = synthesizer.synthesize_with_verification(
        task=task,
        repo_context=repo_context,
        loc_result=res,
        model_label=model_label,
        work_dir=sb_work_dir,
        max_verification_retries=verification_retries,
        feedback_mode=feedback_mode,
        timeout=sb_cfg.get("timeout", 900),
        max_workers=sb_cfg.get("max_workers", 1),
        self_test_spec=self_test_spec,
    )
    synth_res = outcome.synth_result
    init_sb = outcome.initial_swebench
    sb_res = outcome.final_swebench

    report.repair_executed = True
    report.patch_generated = bool(synth_res.model_patch.strip())
    report.compile_checked = synth_res.compile_checked
    report.compile_passed = synth_res.compile_passed
    report.baseline_test_passed = synth_res.baseline_test_passed
    _populate_self_test_report(report, synth_res)
    report.repair_attempts = synth_res.repair_attempts
    report.repair_tokens = synth_res.token_usage.get("total_tokens", 0)
    report.repair_latency_seconds = synth_res.latency_seconds

    patch_file = output_dir / f"{task.instance_id}_cond_{report.condition}_patch.diff"
    patch_file.write_text(synth_res.model_patch, encoding="utf-8")

    pred_file = output_dir / f"{task.instance_id}_cond_{report.condition}_pred.jsonl"
    SweBenchRunner.export_predictions(
        [{
            "instance_id": task.instance_id,
            "model_name_or_path": model_label,
            "model_patch": synth_res.model_patch,
        }],
        pred_file,
    )

    report.swebench_evaluated = True
    report.patch_applied = sb_res.patch_applied
    report.f2p_passed = sb_res.f2p_passed
    report.f2p_total = sb_res.f2p_total
    report.p2p_passed = sb_res.p2p_passed
    report.p2p_total = sb_res.p2p_total
    report.swebench_resolved = sb_res.resolved
    report.swebench_failure_reason = sb_res.failure_reason
    report.initial_swebench_resolved = init_sb.resolved
    report.initial_f2p_passed = init_sb.f2p_passed
    report.initial_f2p_total = init_sb.f2p_total
    report.initial_p2p_passed = init_sb.p2p_passed
    report.initial_p2p_total = init_sb.p2p_total
    report.verification_attempts = len(outcome.verification_attempts)
    report.verification_feedback_mode = outcome.feedback_mode
    report.verification_latency_seconds = outcome.verification_latency_seconds

    print(
        f"     -> Initial (Pass@1): {'YES' if init_sb.resolved else 'NO'} "
        f"-> Final ({len(outcome.verification_attempts)} attempt(s)): {'YES' if sb_res.resolved else 'NO'} "
        f"(F2P {sb_res.f2p_passed}/{sb_res.f2p_total}, P2P {sb_res.p2p_passed}/{sb_res.p2p_total})",
        flush=True,
    )

    return {
        "patch_synthesis": synth_res.to_dict(),
        "swebench_evaluation": sb_res.to_dict(),
        "verification_attempts": outcome.verification_attempts,
    }


def handle_run(args, config):
    condition = args.condition.upper()
    model = args.model or config["defaults"]["model"]
    output_dir = Path(args.output_dir) if args.output_dir else Path("results/single_runs") / f"cond_{condition}" / args.task
    output_dir.mkdir(parents=True, exist_ok=True)

    loader = TaskLoader()
    task = loader.get_task(args.task)
    if not task:
        print(f"[Error] Task '{args.task}' not found in ingested datasets.")
        sys.exit(1)

    print(f"\n{'='*70}")
    print(f"[*] Starting Fault Localization: Task={task.instance_id} | Condition={condition} | Model={model}")
    print(f"{'='*70}")

    repo_manager = RepoManager()
    repo_context = repo_manager.prepare_repo_for_task(task, checkout=True, compile_if_needed=True)
    if args.target_dir:
        repo_context.target_classes_dirs = [Path(args.target_dir).resolve()]

    refresh = getattr(args, "refresh_facts", False)
    agent = get_agent(condition, model, config, refresh_facts=refresh)
    res = agent.run(task, repo_context)

    # Evaluate against developer Gold Patch
    report = Evaluator.evaluate_task(res, task, repo_context)
    repair_payload = _attach_repair_and_swebench(report, res, task, repo_context, args, config, model, output_dir)

    # Save reports and full step-by-step trace
    repair_trace = repair_payload.get("patch_synthesis") if repair_payload else None
    verification_trace = repair_payload.get("verification_attempts") if repair_payload else None
    md_report = MarkdownReporter.generate_task_report(
        report,
        traces=res.tool_calls_trace,
        raw_output=res.raw_output,
        repair_trace=repair_trace,
        verification_trace=verification_trace,
    )
    md_file = output_dir / f"{task.instance_id}_cond_{condition}_report.md"
    json_file = output_dir / f"{task.instance_id}_cond_{condition}_eval.json"
    trace_file = output_dir / f"{task.instance_id}_cond_{condition}_trace.json"

    with open(md_file, "w", encoding="utf-8") as f:
        f.write(md_report)
    JsonLogger.save_task_report(report, json_file)
    trace_dict = {
        "task_id": task.instance_id,
        "condition": condition,
        "model": model,
        "target_commit": repo_context.current_commit,
        "target_commit_subject": repo_context.commit_message,
        "system_prompt": res.system_prompt,
        "initial_user_prompt": res.initial_user_prompt,
        "tool_calls_trace": res.tool_calls_trace,
        "raw_output": res.raw_output,
        "evaluation": report.to_dict()
    }
    if repair_payload:
        trace_dict.update(repair_payload)
    JsonLogger.save_task_trace(trace_dict, trace_file)

    if res.raw_output:
        print(f"\n--- [Model Diagnosis Output] ---\n{res.raw_output.strip()}\n--------------------------------\n")

    print(md_report)
    print(f"\n[+] Results saved to: {md_file}, {json_file}, and {trace_file}")

def handle_benchmark(args, config):
    condition = args.condition.upper()
    model = args.model or config["defaults"]["model"]
    dataset_name = Path(args.dataset).stem.replace("_tasks", "")
    output_dir = Path(args.output_dir) if args.output_dir else Path("results/benchmarks") / dataset_name / f"cond_{condition}"
    output_dir.mkdir(parents=True, exist_ok=True)

    loader = TaskLoader()
    tasks = loader.load_dataset_file(args.dataset)
    if args.limit:
        tasks = tasks[:args.limit]

    print(f"\n{'='*70}")
    print(f"[*] Batch Benchmark Execution (Zero Human Intervention)")
    print(f"[*] Total Tasks: {len(tasks)} | Condition={condition} | Model={model}")
    print(f"{'='*70}\n")

    repo_manager = RepoManager()
    refresh = getattr(args, "refresh_facts", False)
    agent = get_agent(condition, model, config, refresh_facts=refresh)
    reports: List[EvaluationReport] = []

    for i, task in enumerate(tasks, start=1):
        print(f"[{i}/{len(tasks)}] Evaluating {task.instance_id} ({task.repo})...", end="", flush=True)
        repo_context = repo_manager.prepare_repo_for_task(task, compile_if_needed=True)

        try:
            res = agent.run(task, repo_context)
            rep = Evaluator.evaluate_task(res, task, repo_context)
            reports.append(rep)
            status_str = "MATCH" if rep.exact_file_match else "PARTIAL" if rep.file_recall > 0 else "MISSED"
            print(f" -> {status_str} (Recall: {rep.file_recall*100:.0f}%, Latency: {rep.latency_seconds:.1f}s)")
        except Exception as e:
            print(f" -> ERROR: {e}")

    # Aggregate results
    summary = Evaluator.aggregate_reports(reports)
    dataset_name = Path(args.dataset).stem
    batch_title = f"SWE-Bench Java Benchmark: {dataset_name} (Condition {condition})"
    md_content = MarkdownReporter.generate_batch_report(summary, reports, title=batch_title)

    summary_md_file = output_dir / f"{dataset_name}_cond_{condition}_summary.md"
    summary_json_file = output_dir / f"{dataset_name}_cond_{condition}_summary.json"

    with open(summary_md_file, "w", encoding="utf-8") as f:
        f.write(md_content)
    JsonLogger.save_batch_summary(summary, reports, summary_json_file)

    print("\n" + md_content)
    print(f"\n[+] Batch benchmark completed without human intervention.")
    print(f"[+] Summary written to: {summary_md_file} and {summary_json_file}")

def handle_compare(args, config):
    model = args.model or config["defaults"]["model"]

    loader = TaskLoader()
    task = loader.get_task(args.task)
    if not task:
        print(f"[Error] Task '{args.task}' not found.")
        sys.exit(1)

    repo_slug = task.repo.replace("/", "__") if hasattr(task, "repo") else args.task.split("-")[0]
    output_dir = Path(args.output_dir) if args.output_dir else Path("results/comparisons") / repo_slug / args.task
    output_dir.mkdir(parents=True, exist_ok=True)

    print(f"\n{'='*70}")
    print(f"[*] Three-Condition Comparative Evaluation: {task.instance_id} | Model={model}")
    print(f"{'='*70}\n")

    repo_manager = RepoManager()
    repo_context = repo_manager.prepare_repo_for_task(task, checkout=True, compile_if_needed=True)
    if getattr(args, "target_dir", None):
        repo_context.target_classes_dirs = [Path(p.strip()).resolve() for p in args.target_dir.split(",") if p.strip()]

    shared_self_test: Optional[SelfTestSpec] = None
    if getattr(args, "with_self_test", False) and (getattr(args, "with_repair", False) or getattr(args, "swebench_eval", False)):
        sb_cfg = config.get("swebench", {})
        st_dir = Path(config.get("paths", {}).get("self_tests_dir", "datasets/self_tests"))
        st_gen = SelfTestGenerator(
            model=model,
            gateway=LLMGateway(default_model=model),
            cache_dir=st_dir,
            swebench_python=getattr(args, "swebench_python", None) or sb_cfg.get("python_bin"),
            dataset_name=sb_cfg.get("dataset_name", "SWE-bench/SWE-bench_Multilingual"),
            docker_platform=sb_cfg.get("docker_platform", "linux/amd64"),
            refresh=getattr(args, "refresh_self_test", False),
        )
        shared_self_test = st_gen.generate_or_load(task, repo_context)

    refresh = getattr(args, "refresh_facts", False)
    reports: Dict[str, EvaluationReport] = {}
    for cond in ["A", "B", "C"]:
        print(f"[*] Running Condition {cond}...", flush=True)
        agent = get_agent(cond, model, config, refresh_facts=refresh)
        res = agent.run(task, repo_context)
        rep = Evaluator.evaluate_task(res, task, repo_context)
        repair_payload = _attach_repair_and_swebench(
            rep, res, task, repo_context, args, config, model, output_dir, self_test_spec=shared_self_test
        )
        reports[cond] = rep

        # Save eval metrics, detailed trajectory trace, and markdown report
        JsonLogger.save_task_report(rep, output_dir / f"{task.instance_id}_cond_{cond}_eval.json")
        trace_dict = {
            "task_id": task.instance_id,
            "condition": cond,
            "model": model,
            "target_commit": repo_context.current_commit,
            "target_commit_subject": repo_context.commit_message,
            "system_prompt": res.system_prompt,
            "initial_user_prompt": res.initial_user_prompt,
            "tool_calls_trace": res.tool_calls_trace,
            "raw_output": res.raw_output,
            "evaluation": rep.to_dict()
        }
        if repair_payload:
            trace_dict.update(repair_payload)
        JsonLogger.save_task_trace(trace_dict, output_dir / f"{task.instance_id}_cond_{cond}_trace.json")

        repair_trace = repair_payload.get("patch_synthesis") if repair_payload else None
        verification_trace = repair_payload.get("verification_attempts") if repair_payload else None
        md_task_rep = MarkdownReporter.generate_task_report(
            rep,
            traces=res.tool_calls_trace,
            raw_output=res.raw_output,
            repair_trace=repair_trace,
            verification_trace=verification_trace,
        )
        with open(output_dir / f"{task.instance_id}_cond_{cond}_report.md", "w", encoding="utf-8") as f:
            f.write(md_task_rep)
        if res.raw_output:
            print(f"\n--- [Condition {cond} Diagnosis Output] ---\n{res.raw_output.strip()}\n----------------------------------------\n")

    comp_table = MarkdownReporter.generate_comparison_table(reports)
    comp_file = output_dir / f"{task.instance_id}_condition_comparison.md"
    with open(comp_file, "w", encoding="utf-8") as f:
        f.write(comp_table)

    print(comp_table)
    print(f"\n[+] Comparison saved to: {comp_file}")

def handle_tools(args, config):
    engine_dir = Path(__file__).resolve().parent.parent / config["paths"]["sootup_engine_dir"]
    with McpClient(sootup_engine_dir=engine_dir, default_target_dir=args.target_dir) as client:
        tool_map = {
            "hierarchy": ("sootup_hierarchy", {"target_class": args.target_class}),
            "inspect-method": ("sootup_inspect_method", {"target_class": args.target_class, "target_method": args.target_method}),
            "find-allocations": ("sootup_find_allocations", {"target_class": args.target_class, "scope_class": args.scope_class}),
            "find-invocations": ("sootup_find_invocations", {"target_class": args.target_class, "target_method": args.target_method, "scope_class": args.scope_class}),
            "callgraph": ("sootup_callgraph", {
                "algorithm": args.algorithm,
                "entry_class": args.entry_class,
                "entry_method": args.entry_method,
                "return_type": args.return_type
            })
        }
        mcp_tool_name, params = tool_map[args.tool_name]
        params = {k: v for k, v in params.items() if v is not None}
        print(f"[*] Invoking {mcp_tool_name} with params: {params}")
        output = client.call_tool(mcp_tool_name, params)
        print(output)

def main(args=None):
    parser = build_parser()
    parsed_args = parser.parse_args(args)
    config = load_config()

    if not parsed_args.command:
        parser.print_help()
        sys.exit(1)

    if parsed_args.command == "tools":
        handle_tools(parsed_args, config)
    elif parsed_args.command == "run":
        handle_run(parsed_args, config)
    elif parsed_args.command == "benchmark":
        handle_benchmark(parsed_args, config)
    elif parsed_args.command == "compare":
        handle_compare(parsed_args, config)

if __name__ == "__main__":
    main()
