import sys
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from llm_augmentation.agents.condition_b_agent import ConditionBAgent
from llm_augmentation.benchmark import RepoManager, TaskLoader
from llm_augmentation.mcp.client import McpClient
from llm_augmentation.mcp.sootup_runner import SootUpContainerRunner
from llm_augmentation.repair.patch_synthesizer import PatchSynthesizer
from llm_augmentation.tools.source_tools import SourceToolsExecutor


def test_sootup_runner_mount_and_path_mapping(tmp_path):
    engine_dir = tmp_path / "sootup_engine"
    (engine_dir / "target" / "classes").mkdir(parents=True)
    cache_dir = tmp_path / "task_cache" / "t1" / "abc"
    cdir = cache_dir / "classes" / "gson" / "target" / "classes"
    cdir.mkdir(parents=True)
    jar_path = cache_dir / "deps" / "guava.jar"
    jar_path.parent.mkdir(parents=True)
    jar_path.write_bytes(b"jar")
    rt_dir = tmp_path / "runtime_cache" / "jdk11"
    rt_jar = rt_dir / "runtime.jar"
    rt_jar.parent.mkdir(parents=True)
    rt_jar.write_bytes(b"rt")
    extra_dir = tmp_path / "ad_hoc_classes"
    extra_dir.mkdir()

    runner = SootUpContainerRunner(engine_dir)
    mounts, t_str, l_str, r_str = runner.prepare_mounts_and_paths(
        target_dirs=[cdir, extra_dir],
        library_paths=[jar_path],
        runtime_paths=[rt_jar],
        cache_dir=cache_dir,
        runtime_dir=rt_dir,
    )

    assert t_str == "/task_cache/classes/gson/target/classes,/extra_0"
    assert l_str == "/task_cache/deps/guava.jar"
    assert r_str == "/jdk_runtime/runtime.jar"
    mount_targets = {m[1]: m[2] for m in mounts}
    assert mount_targets["/engine"] == "ro"
    assert mount_targets["/task_cache"] == "ro"
    assert mount_targets["/jdk_runtime"] == "ro"
    assert mount_targets["/extra_0"] == "ro"


def test_source_tools_and_patch_synthesizer_on_immutable_cache(tmp_path):
    src_dir = tmp_path / "src"
    target_java = src_dir / "gson" / "src" / "main" / "java" / "com" / "google" / "gson" / "Demo.java"
    target_java.parent.mkdir(parents=True)
    target_java.write_text("package com.google.gson;\npublic class Demo {\n  int x() { return 1; }\n}\n", encoding="utf-8")

    # SourceToolsExecutor works without .git
    search_out = SourceToolsExecutor.execute("search_source_code", {"query": "class Demo"}, src_dir)
    assert "Demo.java" in search_out
    read_out = SourceToolsExecutor.execute("read_source_file", {"file_path": "Demo.java", "start_line": 1, "end_line": 5}, src_dir)
    assert "return 1;" in read_out

    # PatchSynthesizer reads & builds unified git diff cleanly without .git
    rel = "gson/src/main/java/com/google/gson/Demo.java"
    loaded = PatchSynthesizer._load_localized_sources(src_dir, "deadbeef", [rel])
    assert rel in loaded
    edited, warnings = PatchSynthesizer.apply_search_replace_edits(
        loaded,
        [{"file": rel, "search": "int x() { return 1; }", "replace": "int x() { return 2; }"}],
    )
    assert not warnings
    diff = PatchSynthesizer.build_git_diff(src_dir, "deadbeef", edited)
    assert f"a/{rel}" in diff
    assert "-  int x() { return 1; }" in diff
    assert "+  int x() { return 2; }" in diff


def test_live_dockerized_sootup_mcp_and_condition_b_on_gson_2158():
    loader = TaskLoader()
    task = loader.get_task("google__gson-2158")
    assert task is not None

    mgr = RepoManager()
    cache_dir = mgr.get_task_cache_dir(task)
    if not (cache_dir / ".complete").is_file():
        pytest.skip("google__gson-2158 immutable cache not populated yet")

    ctx = mgr.prepare_repo_for_task(task, compile_if_needed=False)
    assert ctx.is_compilable and ctx.from_cache

    # SourceToolsExecutor must read clean src/ and NOT see untracked DummyMain.java
    dummy_check = SourceToolsExecutor.execute("find_files", {"file_pattern": "*DummyMain*"}, ctx.repo_path)
    assert "No files matching" in dummy_check

    # Condition C MCP Client inside Java 17 Docker against cached classes + deps + Java 11 runtime
    engine_dir = PROJECT_ROOT / "sootup_engine"
    with McpClient(sootup_engine_dir=engine_dir, repo_context=ctx) as client:
        hierarchy = client.call_tool("sootup_hierarchy", {"target_class": "com.google.gson.TypeAdapter"})
        assert "com.google.gson.Gson$1" in hierarchy
        assert "com.google.gson.TypeAdapter$1" in hierarchy

        method_ir = client.call_tool(
            "sootup_inspect_method",
            {"target_class": "com.google.gson.Gson$1", "target_method": "write"},
        )
        assert "Jimple Body:" in method_ir

    # Condition B offline extractor inside Java 17 Docker (--batch mode)
    agent_b = ConditionBAgent(sootup_engine_dir=engine_dir)
    facts = agent_b._run_offline_sootup_extractor(task, ctx)
    assert "=== CLASS HIERARCHY FACT ===" in facts
    assert "=== METHOD INSPECTION FACT ===" in facts
    assert "/task_cache/classes/" in facts
    assert "Jimple Body:" in facts
