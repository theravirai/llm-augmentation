import json
import subprocess
import sys
from pathlib import Path
from unittest.mock import patch

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from llm_augmentation.agents.base_agent import LocalizationResult
from llm_augmentation.agents.condition_b_agent import ConditionBAgent
from llm_augmentation.benchmark import RepoContext, RepoManager, Task, TaskLoader
from llm_augmentation.evaluation.evaluator import Evaluator
from llm_augmentation.evaluation.swebench_runner import SweBenchRunner
from llm_augmentation.tools.source_tools import SourceToolsExecutor


def _init_two_commit_git_repo(repo_dir: Path) -> tuple[str, str]:
    repo_dir.mkdir(parents=True)
    subprocess.run(["git", "init", "-q"], cwd=repo_dir, check=True)
    subprocess.run(["git", "config", "user.name", "Test"], cwd=repo_dir, check=True)
    subprocess.run(["git", "config", "user.email", "test@example.com"], cwd=repo_dir, check=True)

    src = repo_dir / "src" / "main" / "java" / "pkg" / "Foo.java"
    src.parent.mkdir(parents=True)
    src.write_text("package pkg;\npublic class Foo { int ver() { return 1; } }\n", encoding="utf-8")
    subprocess.run(["git", "add", "-A"], cwd=repo_dir, check=True)
    subprocess.run(["git", "commit", "-q", "-m", "v1"], cwd=repo_dir, check=True)
    c1 = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=repo_dir, text=True).strip()

    src.write_text("package pkg;\npublic class Foo { int ver() { return 2; } }\n", encoding="utf-8")
    extra = repo_dir / "src" / "main" / "java" / "pkg" / "Bar.java"
    extra.write_text("package pkg;\npublic class Bar {}\n", encoding="utf-8")
    subprocess.run(["git", "add", "-A"], cwd=repo_dir, check=True)
    subprocess.run(["git", "commit", "-q", "-m", "v2"], cwd=repo_dir, check=True)
    c2 = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=repo_dir, text=True).strip()

    # Pollute shared repo working tree with untracked file and stale target/classes
    (repo_dir / "DummyMain.java").write_text("class DummyMain {}", encoding="utf-8")
    stale_cls = repo_dir / "target" / "classes" / "pkg" / "Stale.class"
    stale_cls.parent.mkdir(parents=True)
    stale_cls.write_bytes(b"stale")
    return c1, c2


def test_commit_isolation_never_mutates_shared_workspace(tmp_path):
    ws_root = tmp_path / "shared_ws"
    shared_repo = ws_root / "proj"
    c1, c2 = _init_two_commit_git_repo(shared_repo)
    assert subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=shared_repo, text=True).strip() == c2

    mgr = RepoManager(
        workspace_roots=[ws_root],
        task_cache_dir=tmp_path / "task_cache",
        runtime_cache_dir=tmp_path / "runtime_cache",
    )

    t1 = Task(instance_id="org__proj-1", repo="org/proj", base_commit=c1, problem_statement="", patch="", test_patch="")
    t2 = Task(instance_id="org__proj-2", repo="org/proj", base_commit=c2, problem_statement="", patch="", test_patch="")

    ctx1 = mgr.prepare_repo_for_task(t1, checkout=True, compile_if_needed=False)
    ctx2 = mgr.prepare_repo_for_task(t2, checkout=True, compile_if_needed=False)

    # Shared repo HEAD, untracked DummyMain.java, and stale class remain untouched
    assert subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=shared_repo, text=True).strip() == c2
    assert (shared_repo / "DummyMain.java").is_file()
    assert (shared_repo / "target" / "classes" / "pkg" / "Stale.class").is_file()

    # Task caches are strictly isolated and clean (no DummyMain.java, no Bar.java in v1)
    assert ctx1.repo_path != ctx2.repo_path
    assert "return 1;" in (ctx1.repo_path / "src/main/java/pkg/Foo.java").read_text(encoding="utf-8")
    assert "return 2;" in (ctx2.repo_path / "src/main/java/pkg/Foo.java").read_text(encoding="utf-8")
    assert not (ctx1.repo_path / "src/main/java/pkg/Bar.java").exists()
    assert (ctx2.repo_path / "src/main/java/pkg/Bar.java").is_file()
    assert not (ctx1.repo_path / "DummyMain.java").exists()
    assert not (ctx2.repo_path / "DummyMain.java").exists()

    # SourceToolsExecutor sees only commit-specific clean sources
    assert "No files matching" in SourceToolsExecutor.execute("find_files", {"file_pattern": "*DummyMain*"}, ctx1.repo_path)
    assert "No files matching" in SourceToolsExecutor.execute("find_files", {"file_pattern": "*Bar*"}, ctx1.repo_path)
    assert "Bar.java" in SourceToolsExecutor.execute("find_files", {"file_pattern": "*Bar*"}, ctx2.repo_path)


def test_stale_bytecode_and_manifest_tampering_prevented(tmp_path):
    task_cache = tmp_path / "task_cache"
    rt_cache = tmp_path / "runtime_cache"
    mgr = RepoManager(task_cache_dir=task_cache, runtime_cache_dir=rt_cache)

    t_v1 = Task(instance_id="org__proj-10", repo="org/proj", base_commit="1111aaaa", problem_statement="bug", patch="", test_patch="", image="img:1")
    t_v2 = Task(instance_id="org__proj-10", repo="org/proj", base_commit="2222bbbb", problem_statement="bug", patch="", test_patch="", image="img:1")

    cdir_v1 = mgr.get_task_cache_dir(t_v1)
    (cdir_v1 / "src").mkdir(parents=True)
    cls_v1 = cdir_v1 / "classes" / "target" / "classes" / "p"
    cls_v1.mkdir(parents=True)
    (cls_v1 / "A.class").write_bytes(b"v1")
    manifest_v1 = {
        "schema_version": 1,
        "instance_id": t_v1.instance_id,
        "base_commit": t_v1.base_commit,
        "verified_head_commit": t_v1.base_commit,
        "compile_succeeded": True,
        "class_dirs": ["target/classes"],
        "dependency_jars": [],
    }
    (cdir_v1 / "manifest.json").write_text(json.dumps(manifest_v1), encoding="utf-8")
    (cdir_v1 / ".complete").write_text("ok\n", encoding="utf-8")

    # 1. Different commit never reuses v1 cache
    assert mgr.get_task_cache_dir(t_v2) != cdir_v1
    assert mgr._load_cached_context(t_v2, cdir_v1) is None

    # 2. Missing .complete marker invalidates cache
    (cdir_v1 / ".complete").unlink()
    assert mgr._load_cached_context(t_v1, cdir_v1) is None
    (cdir_v1 / ".complete").write_text("ok\n", encoding="utf-8")

    # 3. Path traversal in manifest class_dirs is rejected
    bad_trav = dict(manifest_v1, class_dirs=["../../outside"])
    (cdir_v1 / "manifest.json").write_text(json.dumps(bad_trav), encoding="utf-8")
    assert mgr._load_cached_context(t_v1, cdir_v1) is None

    # 4. Empty class directory (0 .class files) is rejected
    (cls_v1 / "A.class").unlink()
    (cdir_v1 / "manifest.json").write_text(json.dumps(manifest_v1), encoding="utf-8")
    assert mgr._load_cached_context(t_v1, cdir_v1) is None

    # 5. Condition B rejects v1 facts when task switches to v2
    (cls_v1 / "A.class").write_bytes(b"v1")
    ctx_v1 = mgr.prepare_repo_for_task(t_v1, compile_if_needed=False)
    facts_dir = tmp_path / "facts"
    agent_b = ConditionBAgent(precomputed_facts_dir=facts_dir)
    with patch.object(agent_b, "_run_offline_sootup_extractor", return_value="=== V1 FACTS ==="):
        assert agent_b._extract_aot_static_facts(t_v1, ctx_v1) == "=== V1 FACTS ==="

    ctx_v2 = RepoContext(
        repo_path=tmp_path / "src_v2",
        task_id=t_v2.instance_id,
        base_commit=t_v2.base_commit,
        target_classes_dirs=[tmp_path / "cls_v2"],
        is_compilable=True,
        current_commit=t_v2.base_commit,
    )
    with patch.object(agent_b, "_run_offline_sootup_extractor", return_value="=== V2 FACTS ===") as mock_b:
        assert agent_b._extract_aot_static_facts(t_v2, ctx_v2) == "=== V2 FACTS ==="
        assert mock_b.call_count == 1


def test_failed_compilation_modes_and_evaluator_reporting(tmp_path):
    mgr = RepoManager(task_cache_dir=tmp_path / "tc", runtime_cache_dir=tmp_path / "rc")
    task = Task(instance_id="org__fail-1", repo="org/fail", base_commit="deadbeef", problem_statement="err", patch="", test_patch="", image="img:fail")

    # 1. Image pull failure
    with patch.object(SweBenchRunner, "ensure_docker_image", return_value=(False, "404 manifest not found")):
        ctx = mgr.prepare_repo_for_task(task, compile_if_needed=True)
        assert ctx.is_compilable is False
        assert "Docker image preparation failed" in (ctx.compile_error or "")

    # 2. Container exit 0 but no production .class files exported
    def _fake_exec_no_classes(cmd, **kwargs):
        # Find staging_dir via _gradle_init.gradle parent
        for s in (tmp_path / "tc").glob(".staging_*"):
            (s / "_meta.env").write_text("COMPILE_OK=1\nHEAD_COMMIT=deadbeef\nBUILD_SYSTEM=maven\n", encoding="utf-8")
        res = subprocess.CompletedProcess(cmd, 0, stdout="", stderr="")
        return res

    with patch.object(SweBenchRunner, "ensure_docker_image", return_value=(True, "ok")), \
         patch.object(SweBenchRunner, "start_container", return_value=(True, "cname")), \
         patch.object(SweBenchRunner, "stop_container"), \
         patch("subprocess.run", side_effect=_fake_exec_no_classes):
        ctx = mgr.prepare_repo_for_task(task, compile_if_needed=True)
        assert ctx.is_compilable is False
        assert "no production .class files" in (ctx.compile_error or "").lower()

    # 3. Container HEAD mismatch
    def _fake_exec_head_mismatch(cmd, **kwargs):
        for s in (tmp_path / "tc").glob(".staging_*"):
            (s / "_meta.env").write_text("COMPILE_OK=1\nHEAD_COMMIT=wrongcommit\nBUILD_SYSTEM=maven\n", encoding="utf-8")
            c = s / "classes" / "target" / "classes" / "p"
            c.mkdir(parents=True)
            (c / "A.class").write_bytes(b"cafe")
        return subprocess.CompletedProcess(cmd, 0, stdout="", stderr="")

    with patch.object(SweBenchRunner, "ensure_docker_image", return_value=(True, "ok")), \
         patch.object(SweBenchRunner, "start_container", return_value=(True, "cname")), \
         patch.object(SweBenchRunner, "stop_container"), \
         patch("subprocess.run", side_effect=_fake_exec_head_mismatch):
        ctx = mgr.prepare_repo_for_task(task, compile_if_needed=True)
        assert ctx.is_compilable is False
        assert "HEAD mismatch" in (ctx.compile_error or "")

    # 4. Timeout expired cleans up container and marks uncompilable
    with patch.object(SweBenchRunner, "ensure_docker_image", return_value=(True, "ok")), \
         patch.object(SweBenchRunner, "start_container", return_value=(True, "cname")), \
         patch.object(SweBenchRunner, "stop_container") as mock_stop, \
         patch("subprocess.run", side_effect=subprocess.TimeoutExpired(cmd="docker exec", timeout=10)):
        ctx = mgr.prepare_repo_for_task(task, compile_if_needed=True)
        assert ctx.is_compilable is False
        assert "timed out" in (ctx.compile_error or "").lower()
        mock_stop.assert_called_once()

    # 5. Evaluator marks compilation_status = FAILED when ctx.is_compilable is False
    report = Evaluator.evaluate_task(
        LocalizationResult(task_id=task.instance_id, condition="C", model="m"),
        task,
        repo_context=ctx,
    )
    assert report.compilation_status == "FAILED"


def test_all_supported_build_systems_script_and_class_discovery(tmp_path):
    # Container script must cover mvnw, mvnd, mvn, gradlew, and ant compile + runtime + deps
    script = RepoManager._build_container_script("abc123")
    for expected_token in (
        "./mvnw compile -DskipTests -B",
        "mvnd compile -DskipTests -B",
        "mvn compile -DskipTests -B",
        "./gradlew compileJava --no-daemon",
        "ant compile",
        "dependency:build-classpath",
        "exportCompileDeps",
        "jimage",
        "runtime.jar",
    ):
        assert expected_token in script

    # Multi-module Gradle (Lucene layout)
    lucene_dir = tmp_path / "lucene"
    for mod in ("lucene/core", "lucene/queries"):
        d = lucene_dir / mod / "build" / "classes" / "java" / "main" / "org" / "apache" / "lucene"
        d.mkdir(parents=True)
        (d / "Clazz.class").write_bytes(b"cafe")
        t = lucene_dir / mod / "build" / "classes" / "java" / "test" / "org" / "apache" / "lucene"
        t.mkdir(parents=True)
        (t / "ClazzTest.class").write_bytes(b"cafe")
    (lucene_dir / "gradlew").write_text("#!/bin/sh\n", encoding="utf-8")
    assert RepoManager.detect_build_system(lucene_dir) == "gradle"
    lucene_classes = RepoManager.find_target_classes(lucene_dir, build_system="gradle")
    assert lucene_classes == [
        lucene_dir / "lucene/core/build/classes/java/main",
        lucene_dir / "lucene/queries/build/classes/java/main",
    ]

    # Single-module Gradle (RxJava layout)
    rxjava_dir = tmp_path / "rxjava"
    r_main = rxjava_dir / "build" / "classes" / "java" / "main" / "io" / "reactivex"
    r_main.mkdir(parents=True)
    (r_main / "Flowable.class").write_bytes(b"cafe")
    (rxjava_dir / "gradlew").write_text("#!/bin/sh\n", encoding="utf-8")
    assert RepoManager.find_target_classes(rxjava_dir, build_system="gradle") == [
        rxjava_dir / "build/classes/java/main"
    ]

    # Ant / Lombok multi-stage layout (must exclude stubs, spiProcessor, tests, lombok-version)
    lombok_dir = tmp_path / "lombok"
    for valid in ("build/lombok-main", "build/lombok-main8", "build/lombok-utils", "build/lombok-utils6", "build/lombok-transplants"):
        p = lombok_dir / valid / "lombok"
        p.mkdir(parents=True)
        (p / "X.class").write_bytes(b"cafe")
    for ignored in ("build/stubs", "build/stubsstubs", "build/spiProcessor", "build/mavenEcjBootstrapAgent", "build/lombok-version", "build/tests/classes"):
        p = lombok_dir / ignored / "lombok"
        p.mkdir(parents=True)
        (p / "Ignored.class").write_bytes(b"cafe")
    (lombok_dir / "build.xml").write_text("<project/>", encoding="utf-8")
    assert RepoManager.detect_build_system(lombok_dir) == "ant"
    lombok_classes = RepoManager.find_target_classes(lombok_dir, build_system="ant")
    assert lombok_classes == sorted([
        lombok_dir / "build/lombok-main",
        lombok_dir / "build/lombok-main8",
        lombok_dir / "build/lombok-transplants",
        lombok_dir / "build/lombok-utils",
        lombok_dir / "build/lombok-utils6",
    ])

    # Confirm all 6 thesis repos in datasets/ map cleanly to supported build systems
    tasks = TaskLoader().list_tasks()
    repos = {t.repo for t in tasks}
    assert repos == {
        "apache/druid",
        "google/gson",
        "javaparser/javaparser",
        "projectlombok/lombok",
        "apache/lucene",
        "reactivex/rxjava",
    }
