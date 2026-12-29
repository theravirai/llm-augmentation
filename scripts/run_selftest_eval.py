"""
Runs Stage-2 patch synthesis with ONE shared, frozen self-generated regression test per task
(zero-oracle, generated strictly from `problem_statement` + `base_commit` public APIs)
followed by a SINGLE-SHOT official hidden SWE-bench Docker evaluation (`max_verification_retries = 0`).

Reuses saved Stage-1 `*_trace.json` localizations from `results/comparisons/` so Stage-1
localization tables stay untouched and zero localization drift is introduced.
Outputs to `results/selftest_eval/` so `v1.0-thesis-43tasks-aligned` artifacts remain preserved.
"""
import argparse
import json
import sys
from pathlib import Path
from typing import Dict, List

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from llm_augmentation.agents.base_agent import BaseAgent, LocalizationResult
from llm_augmentation.agents.llm_gateway import LLMGateway
from llm_augmentation.benchmark.repo_manager import RepoManager
from llm_augmentation.benchmark.task_loader import TaskLoader
from llm_augmentation.config import load_config
from llm_augmentation.evaluation.evaluator import Evaluator
from llm_augmentation.evaluation.metrics import EvaluationReport
from llm_augmentation.evaluation.swebench_runner import SweBenchRunner
from llm_augmentation.repair import PatchSynthesizer, SelfTestGenerator
from llm_augmentation.reporting import JsonLogger, MarkdownReporter


def load_saved_localization(trace_path: Path) -> tuple[LocalizationResult, dict]:
    """Reconstructs a Stage-1 LocalizationResult strictly from a saved `*_trace.json`."""
    trace = json.loads(trace_path.read_text(encoding="utf-8"))
    raw_output = trace.get("raw_output", "")
    parsed = BaseAgent.extract_json_diagnosis(raw_output)
    eval_rq2 = trace.get("evaluation", {}).get("rq2_cost", {})
    loc = LocalizationResult(
        task_id=trace["task_id"],
        condition=trace["condition"],
        model=trace.get("model", "gpt-oss-120b"),
        predicted_files=parsed.get("localized_files", []),
        predicted_classes=parsed.get("localized_classes", []),
        predicted_methods=parsed.get("localized_methods", []),
        predicted_lines=parsed.get("localized_lines", {}),
        root_cause_explanation=parsed.get("root_cause_explanation", ""),
        raw_output=raw_output,
        system_prompt=trace.get("system_prompt", ""),
        initial_user_prompt=trace.get("initial_user_prompt", ""),
        tool_calls_count=eval_rq2.get("tool_calls_count", len(trace.get("tool_calls_trace", []))),
        tool_calls_trace=trace.get("tool_calls_trace", []),
        token_usage={
            "prompt_tokens": eval_rq2.get("prompt_tokens", 0),
            "completion_tokens": eval_rq2.get("completion_tokens", 0),
            "total_tokens": eval_rq2.get("total_tokens", 0),
        },
        latency_seconds=eval_rq2.get("latency_seconds", 0.0),
    )
    return loc, trace


def run_task(
    task_id: str,
    reuse_dir: Path,
    out_root: Path,
    config: dict,
    model: str,
    refresh_self_test: bool = False,
    self_test_retries: int = 2,
    compile_retries: int = 2,
    skip_swebench: bool = False,
) -> Dict[str, dict]:
    loader = TaskLoader()
    task = loader.get_task(task_id)
    if not task:
        raise ValueError(f"Task '{task_id}' not found in datasets/")

    repo_slug = task.repo.replace("/", "__")
    src_dir = reuse_dir / repo_slug / task_id
    out_dir = out_root / repo_slug / task_id
    out_dir.mkdir(parents=True, exist_ok=True)

    print(f"\n{'='*72}", flush=True)
    print(f"[*] Zero-Oracle Self-Test Eval: {task_id} (reusing Stage-1 from {src_dir})", flush=True)
    print(f"{'='*72}", flush=True)

    repo_manager = RepoManager(config=config)
    repo_context = repo_manager.prepare_repo_for_task(task, checkout=True, compile_if_needed=False)

    sb_cfg = config.get("swebench", {})
    sb_python = sb_cfg.get("python_bin")
    dataset_name = sb_cfg.get("dataset_name", "SWE-bench/SWE-bench_Multilingual")
    docker_platform = sb_cfg.get("docker_platform", "linux/amd64")
    st_cache_dir = Path(config.get("paths", {}).get("self_tests_dir", "datasets/self_tests"))

    # 1. Generate/load ONE shared frozen regression test (blind to A/B/C and test_patch!)
    st_gen = SelfTestGenerator(
        model=model,
        gateway=LLMGateway(default_model=model),
        cache_dir=st_cache_dir,
        swebench_python=sb_python,
        dataset_name=dataset_name,
        docker_platform=docker_platform,
        refresh=refresh_self_test,
    )
    self_test_spec = st_gen.generate_or_load(task, repo_context)
    print(
        f"  -> [Shared SelfTest] class={self_test_spec.test_class or 'NONE'} "
        f"path={self_test_spec.test_rel_path or 'NONE'} "
        f"valid={self_test_spec.valid} base_status={self_test_spec.base_status} "
        f"gen_tokens={self_test_spec.token_usage.get('total_tokens', 0)}",
        flush=True,
    )

    synthesizer = PatchSynthesizer(
        model=model,
        gateway=LLMGateway(default_model=model),
        max_compile_retries=compile_retries,
        max_self_test_retries=self_test_retries,
        swebench_python=sb_python,
        dataset_name=dataset_name,
        docker_platform=docker_platform,
    )

    reports: Dict[str, EvaluationReport] = {}
    summary_rows: Dict[str, dict] = {}
    sb_work_dir = Path("scratch/swebench_selftest_runs")

    for cond in ("A", "B", "C"):
        trace_file = src_dir / f"{task_id}_cond_{cond}_trace.json"
        if not trace_file.is_file():
            raise FileNotFoundError(f"Missing saved Stage-1 trace: {trace_file}")

        loc_res, orig_trace = load_saved_localization(trace_file)
        v1_rq1b = orig_trace.get("evaluation", {}).get("rq1b_repair", {})
        v1_pass1 = bool(v1_rq1b.get("initial_swebench_resolved", False))

        print(
            f"\n[*] Condition {cond}: reused {len(loc_res.predicted_files)} localized file(s): "
            f"{loc_res.predicted_files}",
            flush=True,
        )
        rep = Evaluator.evaluate_task(loc_res, task, repo_context)
        model_label = f"{model}-cond-{cond}-selftest"

        if skip_swebench:
            synth_res = synthesizer.synthesize(task, repo_context, loc_res, self_test_spec=self_test_spec)
            rep.repair_executed = True
            rep.patch_generated = bool(synth_res.model_patch.strip())
            rep.compile_checked = synth_res.compile_checked
            rep.compile_passed = synth_res.compile_passed
            rep.baseline_test_passed = synth_res.baseline_test_passed
            rep.self_test_generated = synth_res.self_test_generated
            rep.self_test_valid = synth_res.self_test_valid
            rep.self_test_passed = synth_res.self_test_passed
            rep.self_test_retries = synth_res.self_test_retries
            rep.self_test_tokens = synth_res.self_test_tokens
            rep.self_test_latency_seconds = synth_res.self_test_latency_seconds
            rep.self_test_rel_path = synth_res.self_test_rel_path
            rep.self_test_class = synth_res.self_test_class
            rep.repair_attempts = synth_res.repair_attempts
            rep.repair_tokens = synth_res.token_usage.get("total_tokens", 0)
            rep.repair_latency_seconds = synth_res.latency_seconds
            repair_payload = {"patch_synthesis": synth_res.to_dict()}
        else:
            # STRICT ZERO-ORACLE: max_verification_retries = 0 (single-shot hidden evaluation!)
            outcome = synthesizer.synthesize_with_verification(
                task=task,
                repo_context=repo_context,
                loc_result=loc_res,
                model_label=model_label,
                work_dir=sb_work_dir,
                max_verification_retries=0,
                feedback_mode="sanitized",
                timeout=sb_cfg.get("timeout", 900),
                max_workers=sb_cfg.get("max_workers", 1),
                self_test_spec=self_test_spec,
            )
            synth_res = outcome.synth_result
            sb_res = outcome.final_swebench
            rep.repair_executed = True
            rep.patch_generated = bool(synth_res.model_patch.strip())
            rep.compile_checked = synth_res.compile_checked
            rep.compile_passed = synth_res.compile_passed
            rep.baseline_test_passed = synth_res.baseline_test_passed
            rep.self_test_generated = synth_res.self_test_generated
            rep.self_test_valid = synth_res.self_test_valid
            rep.self_test_passed = synth_res.self_test_passed
            rep.self_test_retries = synth_res.self_test_retries
            rep.self_test_tokens = synth_res.self_test_tokens
            rep.self_test_latency_seconds = synth_res.self_test_latency_seconds
            rep.self_test_rel_path = synth_res.self_test_rel_path
            rep.self_test_class = synth_res.self_test_class
            rep.repair_attempts = synth_res.repair_attempts
            rep.repair_tokens = synth_res.token_usage.get("total_tokens", 0)
            rep.repair_latency_seconds = synth_res.latency_seconds

            rep.swebench_evaluated = True
            rep.patch_applied = sb_res.patch_applied
            rep.f2p_passed = sb_res.f2p_passed
            rep.f2p_total = sb_res.f2p_total
            rep.p2p_passed = sb_res.p2p_passed
            rep.p2p_total = sb_res.p2p_total
            rep.swebench_resolved = sb_res.resolved
            rep.swebench_failure_reason = sb_res.failure_reason
            rep.initial_swebench_resolved = outcome.initial_swebench.resolved
            rep.initial_f2p_passed = outcome.initial_swebench.f2p_passed
            rep.initial_f2p_total = outcome.initial_swebench.f2p_total
            rep.initial_p2p_passed = outcome.initial_swebench.p2p_passed
            rep.initial_p2p_total = outcome.initial_swebench.p2p_total
            rep.verification_attempts = 1
            rep.verification_feedback_mode = "none (single-shot zero-oracle)"
            rep.verification_latency_seconds = outcome.verification_latency_seconds
            repair_payload = {
                "patch_synthesis": synth_res.to_dict(),
                "swebench_evaluation": sb_res.to_dict(),
                "verification_attempts": outcome.verification_attempts,
            }

        patch_file = out_dir / f"{task_id}_cond_{cond}_patch.diff"
        patch_file.write_text(synth_res.model_patch, encoding="utf-8")
        pred_file = out_dir / f"{task_id}_cond_{cond}_pred.jsonl"
        SweBenchRunner.export_predictions(
            [{
                "instance_id": task_id,
                "model_name_or_path": model_label,
                "model_patch": synth_res.model_patch,
            }],
            pred_file,
        )

        JsonLogger.save_task_report(rep, out_dir / f"{task_id}_cond_{cond}_eval.json")
        trace_dict = {
            "task_id": task_id,
            "condition": cond,
            "model": model,
            "reused_stage1_from": str(trace_file),
            "target_commit": repo_context.current_commit or task.base_commit,
            "target_commit_subject": repo_context.commit_message,
            "system_prompt": loc_res.system_prompt,
            "initial_user_prompt": loc_res.initial_user_prompt,
            "tool_calls_trace": loc_res.tool_calls_trace,
            "raw_output": loc_res.raw_output,
            "shared_self_test_meta": self_test_spec.to_meta_dict(),
            "evaluation": rep.to_dict(),
        }
        trace_dict.update(repair_payload)
        JsonLogger.save_task_trace(trace_dict, out_dir / f"{task_id}_cond_{cond}_trace.json")

        md_rep = MarkdownReporter.generate_task_report(
            rep,
            traces=loc_res.tool_calls_trace,
            raw_output=loc_res.raw_output,
            repair_trace=repair_payload.get("patch_synthesis"),
            verification_trace=repair_payload.get("verification_attempts"),
        )
        (out_dir / f"{task_id}_cond_{cond}_report.md").write_text(md_rep, encoding="utf-8")
        reports[cond] = rep

        summary_rows[cond] = {
            "v1_pass1": v1_pass1,
            "self_test_valid": rep.self_test_valid,
            "self_test_passed": rep.self_test_passed,
            "self_test_retries": rep.self_test_retries,
            "compile_passed": rep.compile_passed,
            "baseline_test_passed": rep.baseline_test_passed,
            "swebench_resolved": rep.swebench_resolved if not skip_swebench else None,
            "f2p": f"{rep.f2p_passed}/{rep.f2p_total}" if not skip_swebench else "N/A",
            "p2p": f"{rep.p2p_passed}/{rep.p2p_total}" if not skip_swebench else "N/A",
            "repair_tokens": rep.repair_tokens,
            "edited_files": synth_res.edited_files,
        }
        print(
            f"  -> Cond {cond} DONE: v1_Pass@1={v1_pass1} | compile={rep.compile_passed} "
            f"| self_test_passed={rep.self_test_passed} (retries={rep.self_test_retries}) "
            f"| new_Pass@1={summary_rows[cond]['swebench_resolved']} "
            f"(F2P {summary_rows[cond]['f2p']}, P2P {summary_rows[cond]['p2p']})",
            flush=True,
        )

    comp_md = MarkdownReporter.generate_comparison_table(reports)
    (out_dir / f"{task_id}_condition_comparison.md").write_text(comp_md, encoding="utf-8")
    return summary_rows


def main() -> None:
    parser = argparse.ArgumentParser(description="Run shared zero-oracle self-test Stage-2 + single-shot Stage-3 eval reusing Stage-1 traces.")
    parser.add_argument("--tasks", nargs="+", required=True, help="Task IDs to run (e.g. google__gson-2061)")
    parser.add_argument("--reuse-dir", default="results/comparisons", help="Directory containing saved v1.0 Stage-1 traces")
    parser.add_argument("--output-dir", default="results/selftest_eval", help="Output directory for self-test evaluation artifacts")
    parser.add_argument("--model", default=None, help="Override LLM model")
    parser.add_argument("--refresh-self-test", action="store_true", help="Force regeneration of shared self-test")
    parser.add_argument("--self-test-retries", type=int, default=None, help="Max implementation retries on frozen self-test failure")
    parser.add_argument("--compile-retries", type=int, default=None, help="Max compile/baseline retries")
    parser.add_argument("--skip-swebench", action="store_true", help="Skip official hidden SWE-bench eval (debug only)")
    args = parser.parse_args()

    config = load_config()
    model = args.model or config["defaults"]["model"]
    sb_cfg = config.get("swebench", {})
    st_retries = args.self_test_retries if args.self_test_retries is not None else sb_cfg.get("max_self_test_retries", 2)
    c_retries = args.compile_retries if args.compile_retries is not None else sb_cfg.get("max_compile_retries", 2)

    all_summaries: Dict[str, Dict[str, dict]] = {}
    for tid in args.tasks:
        all_summaries[tid] = run_task(
            task_id=tid,
            reuse_dir=Path(args.reuse_dir),
            out_root=Path(args.output_dir),
            config=config,
            model=model,
            refresh_self_test=args.refresh_self_test,
            self_test_retries=st_retries,
            compile_retries=c_retries,
            skip_swebench=args.skip_swebench,
        )

    print("\n" + "=" * 72)
    print("SELF-TEST PILOT SUMMARY (zero-oracle, single-shot official hidden eval)")
    print("=" * 72)
    for tid, rows in all_summaries.items():
        print(f"\nTask: {tid}")
        for cond in ("A", "B", "C"):
            r = rows[cond]
            print(
                f"  {cond}: v1_P@1={r['v1_pass1']} -> self_test(valid={r['self_test_valid']}, "
                f"pass={r['self_test_passed']}, retries={r['self_test_retries']}) "
                f"-> new_P@1={r['swebench_resolved']} [F2P {r['f2p']}, P2P {r['p2p']}] "
                f"files={r['edited_files']} repair_tok={r['repair_tokens']:,}"
            )


if __name__ == "__main__":
    main()
