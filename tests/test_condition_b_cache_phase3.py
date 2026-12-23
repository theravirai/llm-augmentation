import json
import sys
from pathlib import Path
from unittest.mock import patch

import pytest

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from llm_augmentation.agents.condition_b_agent import ConditionBAgent
from llm_augmentation.benchmark import RepoContext, RepoManager, Task, TaskLoader


def _make_task_and_ctx(tmp_path: Path, commit: str = "commit_aaa") -> tuple[Task, RepoContext]:
    task = Task(
        instance_id="google__gson-2158",
        repo="google/gson",
        base_commit=commit,
        problem_statement="TypeAdapter serialization bug",
        patch="",
        test_patch="",
    )
    src_dir = tmp_path / "cache" / commit / "src"
    cls_dir = tmp_path / "cache" / commit / "classes" / "gson" / "target" / "classes"
    src_dir.mkdir(parents=True)
    cls_dir.mkdir(parents=True)
    manifest_path = tmp_path / "cache" / commit / "manifest.json"
    manifest_path.write_text(json.dumps({"base_commit": commit, "v": 1}), encoding="utf-8")
    ctx = RepoContext(
        repo_path=src_dir,
        task_id=task.instance_id,
        base_commit=commit,
        target_classes_dirs=[cls_dir],
        is_compilable=True,
        current_commit=commit,
        manifest_path=manifest_path,
        build_system="mvnd",
        jdk_version="11.0.30",
    )
    return task, ctx


def test_old_precomputed_facts_archived():
    facts_dir = PROJECT_ROOT / "datasets" / "precomputed_facts"
    archive_dir = facts_dir / "archive" / "archive_v2_pre_docker"
    assert archive_dir.is_dir()
    assert (archive_dir / "google__gson-2158.txt").is_file()
    # Every active .txt in datasets/precomputed_facts/{repo_slug}/ must have a matching .meta.json
    for txt_file in facts_dir.rglob("*.txt"):
        if any(part == "archive" or part.startswith("archive_") for part in txt_file.relative_to(facts_dir).parts):
            continue
        assert txt_file.parent != facts_dir, f"Expected repo subdirectory for {txt_file.name}"
        meta_file = txt_file.with_suffix(".meta.json")
        assert meta_file.is_file(), f"Unvalidated legacy facts file left in active dir: {txt_file}"


def test_condition_b_rejects_legacy_and_mismatched_cache(tmp_path):
    facts_dir = tmp_path / "precomputed_facts"
    facts_dir.mkdir()
    task, ctx = _make_task_and_ctx(tmp_path, commit="commit_111")

    agent = ConditionBAgent(precomputed_facts_dir=facts_dir)
    txt_path, meta_path = agent.get_facts_paths(task)
    assert txt_path == facts_dir / "google__gson" / f"{task.instance_id}.txt"

    # 1. Legacy .txt without .meta.json must NOT be reused
    txt_path.parent.mkdir(parents=True, exist_ok=True)
    txt_path.write_text("=== STALE FACTS ===", encoding="utf-8")
    with patch.object(agent, "_run_offline_sootup_extractor", return_value="=== FRESH FACTS V1 ===") as mock_ext:
        out1 = agent._extract_aot_static_facts(task, ctx)
        assert out1 == "=== FRESH FACTS V1 ==="
        assert mock_ext.call_count == 1
    assert meta_path.is_file()

    # 2. Matching commit + manifest -> cache hit (no extractor call)
    with patch.object(agent, "_run_offline_sootup_extractor", side_effect=AssertionError("Should hit cache")):
        out2 = agent._extract_aot_static_facts(task, ctx)
        assert out2 == "=== FRESH FACTS V1 ==="

    # 3. Manifest modified (simulating Docker recompile) -> invalidated & regenerated
    ctx.manifest_path.write_text(json.dumps({"base_commit": "commit_111", "v": 2}), encoding="utf-8")
    with patch.object(agent, "_run_offline_sootup_extractor", return_value="=== FRESH FACTS V2 ===") as mock_ext:
        out3 = agent._extract_aot_static_facts(task, ctx)
        assert out3 == "=== FRESH FACTS V2 ==="
        assert mock_ext.call_count == 1

    # 4. Different base_commit -> invalidated & regenerated
    task2, ctx2 = _make_task_and_ctx(tmp_path, commit="commit_222")
    with patch.object(agent, "_run_offline_sootup_extractor", return_value="=== FRESH FACTS COMMIT2 ===") as mock_ext:
        out4 = agent._extract_aot_static_facts(task2, ctx2)
        assert out4 == "=== FRESH FACTS COMMIT2 ==="
        assert mock_ext.call_count == 1

    # 5. refresh_facts=True bypasses valid cache
    agent_refresh = ConditionBAgent(precomputed_facts_dir=facts_dir, refresh_facts=True)
    with patch.object(agent_refresh, "_run_offline_sootup_extractor", return_value="=== FORCED REFRESH ===") as mock_ext:
        out5 = agent_refresh._extract_aot_static_facts(task2, ctx2)
        assert out5 == "=== FORCED REFRESH ==="
        assert mock_ext.call_count == 1

    # 6. Failed compilation must never serve cached facts
    ctx2.is_compilable = False
    with patch.object(agent, "_run_offline_sootup_extractor", side_effect=AssertionError("Must not extract on failed build")):
        out6 = agent._extract_aot_static_facts(task2, ctx2)
        assert out6.startswith("[No compiled bytecode")


def test_live_condition_b_regeneration_and_reuse_on_gson_2158(tmp_path):
    task = TaskLoader().get_task("google__gson-2158")
    assert task is not None
    mgr = RepoManager()
    if not (mgr.get_task_cache_dir(task) / ".complete").is_file():
        pytest.skip("google__gson-2158 immutable cache not populated yet")

    ctx = mgr.prepare_repo_for_task(task, compile_if_needed=False)
    facts_dir = tmp_path / "facts"
    agent = ConditionBAgent(
        sootup_engine_dir=PROJECT_ROOT / "sootup_engine",
        precomputed_facts_dir=facts_dir,
    )
    facts = agent._extract_aot_static_facts(task, ctx)
    assert "=== CLASS HIERARCHY FACT ===" in facts
    txt_path, meta_path = agent.get_facts_paths(task)
    assert txt_path.is_file()
    assert meta_path.parent.name == "google__gson"
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    assert meta["base_commit"] == task.base_commit
    assert meta["manifest_sha256"] is not None

    # Second call must reuse cache without launching SootUp again
    with patch.object(agent, "_run_offline_sootup_extractor", side_effect=AssertionError("Should reuse verified cache")):
        cached = agent._extract_aot_static_facts(task, ctx)
        assert cached == facts
