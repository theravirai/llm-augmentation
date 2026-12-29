"""
Phase 4a: Generate and validate ONE shared, frozen self-generated regression test
per benchmark task across all 43 tasks (zero Stage-2/Stage-3 execution yet).

Features:
- Fast-repo-first ordering: javaparser -> gson -> druid -> lombok -> rxjava -> lucene
- Skips already-cached valid (or any cached) tasks unless listed in --refresh-tasks
- Safe to interrupt and resume: each task is cached atomically under datasets/self_tests/
- Prints live running summary and final reproduction-rate report (X/43)
"""
import argparse
import json
import sys
import time
from pathlib import Path
from typing import List

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from llm_augmentation.agents.llm_gateway import LLMGateway
from llm_augmentation.benchmark.repo_manager import RepoManager
from llm_augmentation.benchmark.task_loader import TaskLoader
from llm_augmentation.config import load_config
from llm_augmentation.repair import SelfTestGenerator

REPO_ORDER = [
    "javaparser/javaparser",
    "google/gson",
    "apache/druid",
    "projectlombok/lombok",
    "reactivex/rxjava",
    "apache/lucene",
]


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate & validate shared frozen self-tests for all 43 tasks (Phase 4a).")
    parser.add_argument("--tasks", nargs="*", default=None, help="Optional subset of task IDs")
    parser.add_argument(
        "--refresh-tasks",
        nargs="*",
        default=[],
        help="Task IDs to force-regenerate even if already cached",
    )
    parser.add_argument("--refresh-invalid", action="store_true", help="Force-regenerate any cached task with valid=False")
    parser.add_argument("--max-gen-attempts", type=int, default=2, help="Max generation attempts per task")
    args = parser.parse_args()

    config = load_config()
    model = config["defaults"]["model"]
    sb_cfg = config.get("swebench", {})
    st_dir = Path(config.get("paths", {}).get("self_tests_dir", "datasets/self_tests"))
    sb_python = sb_cfg.get("python_bin")
    dataset_name = sb_cfg.get("dataset_name", "SWE-bench/SWE-bench_Multilingual")
    docker_platform = sb_cfg.get("docker_platform", "linux/amd64")

    loader = TaskLoader()
    all_tasks = loader.list_tasks()
    order_idx = {r: i for i, r in enumerate(REPO_ORDER)}
    all_tasks.sort(key=lambda t: (order_idx.get(t.repo, 99), t.instance_id))

    if args.tasks:
        wanted = set(args.tasks)
        tasks = [t for t in all_tasks if t.instance_id in wanted]
    else:
        tasks = all_tasks

    refresh_set = set(args.refresh_tasks or [])
    mgr = RepoManager(config=config)
    base_gen = SelfTestGenerator(
        model=model,
        gateway=LLMGateway(default_model=model),
        cache_dir=st_dir,
        swebench_python=sb_python,
        dataset_name=dataset_name,
        docker_platform=docker_platform,
        max_gen_attempts=args.max_gen_attempts,
    )

    t_start = time.time()
    results: List[dict] = []
    valid_count = 0

    print(f"[*] Phase 4a: Generating/validating shared self-tests for {len(tasks)} task(s) (cache: {st_dir})", flush=True)
    for idx, task in enumerate(tasks, start=1):
        cached = base_gen.load_cached(task)
        need_refresh = (
            task.instance_id in refresh_set
            or (args.refresh_invalid and cached is not None and not cached.valid)
        )
        if cached is not None and not need_refresh:
            status_lbl = "VALID" if cached.valid else f"INVALID ({cached.base_status})"
            print(
                f"[{idx:2d}/{len(tasks)}] SKIP (cached {status_lbl}): {task.instance_id} "
                f"| class={cached.test_class or 'NONE'} | kind={cached.base_failure_kind or '-'}",
                flush=True,
            )
            if cached.valid:
                valid_count += 1
            results.append({
                "task_id": task.instance_id,
                "repo": task.repo,
                "valid": cached.valid,
                "base_status": cached.base_status,
                "base_failure_kind": cached.base_failure_kind,
                "attempts": cached.generation_attempts,
                "tokens": cached.token_usage.get("total_tokens", 0),
                "latency_s": cached.latency_seconds,
                "cached": True,
            })
            continue

        print(f"\n[{idx:2d}/{len(tasks)}] GENERATING: {task.instance_id} ({task.repo}) refresh={need_refresh}", flush=True)
        try:
            ctx = mgr.prepare_repo_for_task(task, checkout=True, compile_if_needed=False)
            gen = SelfTestGenerator(
                model=model,
                gateway=LLMGateway(default_model=model),
                cache_dir=st_dir,
                swebench_python=sb_python,
                dataset_name=dataset_name,
                docker_platform=docker_platform,
                refresh=need_refresh,
                max_gen_attempts=args.max_gen_attempts,
            )
            spec = gen.generate_or_load(task, ctx)
            if spec.valid:
                valid_count += 1
            print(
                f"  => {task.instance_id}: valid={spec.valid} status={spec.base_status} "
                f"kind={spec.base_failure_kind or '-'} att={spec.generation_attempts} "
                f"tok={spec.token_usage.get('total_tokens', 0):,} lat={spec.latency_seconds:.1f}s "
                f"[running valid: {valid_count}/{idx}]",
                flush=True,
            )
            results.append({
                "task_id": task.instance_id,
                "repo": task.repo,
                "valid": spec.valid,
                "base_status": spec.base_status,
                "base_failure_kind": spec.base_failure_kind,
                "attempts": spec.generation_attempts,
                "tokens": spec.token_usage.get("total_tokens", 0),
                "latency_s": spec.latency_seconds,
                "cached": False,
            })
        except Exception as e:
            print(f"  => ERROR on {task.instance_id}: {e}", flush=True)
            results.append({
                "task_id": task.instance_id,
                "repo": task.repo,
                "valid": False,
                "base_status": "error",
                "base_failure_kind": str(e)[:120],
                "attempts": 0,
                "tokens": 0,
                "latency_s": 0.0,
                "cached": False,
            })

    total_lat = time.time() - t_start
    total_tok = sum(r["tokens"] for r in results)
    summary_path = Path("scratch/phase4a_selftest_summary.json")
    summary_path.parent.mkdir(parents=True, exist_ok=True)
    summary_path.write_text(json.dumps({"results": results, "valid_count": valid_count, "total": len(results), "wall_seconds": round(total_lat, 1)}, indent=2), encoding="utf-8")

    print("\n" + "=" * 72)
    print(f"PHASE 4A COMPLETE: valid={valid_count}/{len(results)} ({valid_count/len(results)*100:.1f}%) | total_tokens={total_tok:,} | wall={total_lat/60:.1f}m")
    print("=" * 72)
    by_repo = {}
    for r in results:
        by_repo.setdefault(r["repo"], []).append(r)
    for repo, rs in by_repo.items():
        vc = sum(1 for x in rs if x["valid"])
        print(f"  {repo:25s}: {vc:2d}/{len(rs):2d} valid")
    print("\nNon-valid tasks:")
    for r in results:
        if not r["valid"]:
            print(f"  - {r['task_id']:30s} status={r['base_status']} kind={r['base_failure_kind']}")


if __name__ == "__main__":
    main()
