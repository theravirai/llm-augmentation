import json
import sys
from pathlib import Path
from unittest.mock import patch

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from llm_augmentation.benchmark import RepoManager, Task, TaskLoader
from llm_augmentation.evaluation.swebench_runner import SweBenchRunner


def test_all_43_tasks_have_docker_image_and_eval_script():
    loader = TaskLoader()
    tasks = loader.list_tasks()
    assert len(tasks) == 43
    for task in tasks:
        assert task.image, f"{task.instance_id} missing image"
        assert task.eval_script, f"{task.instance_id} missing eval_script"


def test_detect_build_system_and_find_target_classes(tmp_path):
    # Maven
    mvn_repo = tmp_path / "mvn_repo"
    (mvn_repo / "pom.xml").parent.mkdir(parents=True)
    (mvn_repo / "pom.xml").write_text("<project/>", encoding="utf-8")
    (mvn_repo / "core" / "target" / "classes" / "p").mkdir(parents=True)
    (mvn_repo / "core" / "target" / "classes" / "p" / "A.class").write_bytes(b"cafe")
    (mvn_repo / "core" / "target" / "test-classes" / "p").mkdir(parents=True)
    (mvn_repo / "core" / "target" / "test-classes" / "p" / "ATest.class").write_bytes(b"cafe")
    assert RepoManager.detect_build_system(mvn_repo) == "maven"
    mvn_dirs = RepoManager.find_target_classes(mvn_repo, build_system="maven")
    assert mvn_dirs == [mvn_repo / "core" / "target" / "classes"]

    # Maven Wrapper
    mvnw_repo = tmp_path / "mvnw_repo"
    mvnw_repo.mkdir()
    (mvnw_repo / "mvnw").write_text("#!/bin/sh\n", encoding="utf-8")
    (mvnw_repo / "pom.xml").write_text("<project/>", encoding="utf-8")
    assert RepoManager.detect_build_system(mvnw_repo) == "mvnw"

    # Gradle
    gr_repo = tmp_path / "gr_repo"
    gr_repo.mkdir()
    (gr_repo / "gradlew").write_text("#!/bin/sh\n", encoding="utf-8")
    (gr_repo / "mod" / "build" / "classes" / "java" / "main" / "p").mkdir(parents=True)
    (gr_repo / "mod" / "build" / "classes" / "java" / "main" / "p" / "B.class").write_bytes(b"cafe")
    (gr_repo / "mod" / "build" / "classes" / "java" / "test" / "p").mkdir(parents=True)
    (gr_repo / "mod" / "build" / "classes" / "java" / "test" / "p" / "BTest.class").write_bytes(b"cafe")
    assert RepoManager.detect_build_system(gr_repo) == "gradle"
    gr_dirs = RepoManager.find_target_classes(gr_repo, build_system="gradle")
    assert gr_dirs == [gr_repo / "mod" / "build" / "classes" / "java" / "main"]

    # Ant (Lombok layout)
    ant_repo = tmp_path / "ant_repo"
    ant_repo.mkdir()
    (ant_repo / "build.xml").write_text("<project/>", encoding="utf-8")
    (ant_repo / "build" / "lombok-main" / "lombok").mkdir(parents=True)
    (ant_repo / "build" / "lombok-main" / "lombok" / "Main.class").write_bytes(b"cafe")
    (ant_repo / "build" / "stubs" / "s").mkdir(parents=True)
    (ant_repo / "build" / "stubs" / "s" / "Stub.class").write_bytes(b"cafe")
    (ant_repo / "build" / "tests" / "classes" / "t").mkdir(parents=True)
    (ant_repo / "build" / "tests" / "classes" / "t" / "T.class").write_bytes(b"cafe")
    assert RepoManager.detect_build_system(ant_repo) == "ant"
    ant_dirs = RepoManager.find_target_classes(ant_repo, build_system="ant")
    assert ant_dirs == [ant_repo / "build" / "lombok-main"]


def test_manifest_validation_and_cache_reuse(tmp_path):
    task = Task(
        instance_id="google__gson-2158",
        repo="google/gson",
        base_commit="796193d0326a2f44bc314bf24262732ea3e64014",
        problem_statement="test",
        patch="",
        test_patch="",
        image="swebench/sweb.eval.x86_64.google_1776_gson-2158:latest",
    )
    task_cache = tmp_path / "task_cache"
    rt_cache = tmp_path / "runtime_cache"
    mgr = RepoManager(task_cache_dir=task_cache, runtime_cache_dir=rt_cache)
    cdir = mgr.get_task_cache_dir(task)
    assert cdir == task_cache / "google__gson" / task.instance_id / task.base_commit

    (cdir / "src" / "gson").mkdir(parents=True)
    (cdir / "classes" / "gson" / "target" / "classes" / "com").mkdir(parents=True)
    (cdir / "classes" / "gson" / "target" / "classes" / "com" / "Gson.class").write_bytes(b"cafe")
    (cdir / "deps").mkdir(parents=True)
    (cdir / "deps" / "jsr305.jar").write_bytes(b"jar")
    (rt_cache / "jdk11" / "modules" / "java.base" / "java" / "lang").mkdir(parents=True)
    (rt_cache / "jdk11" / "modules" / "java.base" / "java" / "lang" / "Object.class").write_bytes(b"cafe")
    (rt_cache / "jdk11" / ".complete").write_text("ok\n", encoding="utf-8")

    manifest = {
        "schema_version": 1,
        "instance_id": task.instance_id,
        "repo": task.repo,
        "base_commit": task.base_commit,
        "verified_head_commit": task.base_commit,
        "commit_message": "msg",
        "docker_image": task.image,
        "docker_platform": "linux/amd64",
        "build_system": "mvnd",
        "compile_command": "mvnd compile -DskipTests -B",
        "compile_succeeded": True,
        "jdk_version": 'openjdk version "11.0.30"',
        "jdk_fingerprint": "jdk11",
        "runtime_kind": "jimage_modules",
        "runtime_artifacts": ["modules/java.base"],
        "class_dirs": ["gson/target/classes"],
        "total_class_files": 1,
        "dependency_jars": ["jsr305.jar"],
    }
    (cdir / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
    (cdir / ".complete").write_text("ok\n", encoding="utf-8")

    ctx = mgr.prepare_repo_for_task(task, compile_if_needed=True)
    assert ctx.is_compilable is True
    assert ctx.from_cache is True
    assert ctx.repo_path == cdir / "src"
    assert ctx.target_classes_dirs == [cdir / "classes" / "gson" / "target" / "classes"]
    assert ctx.dependency_jars == [cdir / "deps" / "jsr305.jar"]
    assert ctx.runtime_artifacts == [rt_cache / "jdk11" / "modules" / "java.base"]

    # Corrupt commit in manifest -> must NOT load as valid cache
    bad_manifest = dict(manifest)
    bad_manifest["verified_head_commit"] = "deadbeef"
    (cdir / "manifest.json").write_text(json.dumps(bad_manifest), encoding="utf-8")
    assert mgr._load_cached_context(task, cdir) is None


def test_failed_docker_compile_never_reports_success(tmp_path):
    task = Task(
        instance_id="org__proj-1",
        repo="org/proj",
        base_commit="abc123",
        problem_statement="test",
        patch="",
        test_patch="",
        image="example/img:latest",
    )
    mgr = RepoManager(task_cache_dir=tmp_path / "task_cache", runtime_cache_dir=tmp_path / "rt_cache")

    with patch.object(SweBenchRunner, "ensure_docker_image", return_value=(True, "ok")), \
         patch.object(SweBenchRunner, "start_container", return_value=(True, "cname")), \
         patch.object(SweBenchRunner, "stop_container") as mock_stop, \
         patch("subprocess.run") as mock_run:
        mock_run.return_value.returncode = 1
        mock_run.return_value.stdout = ""
        mock_run.return_value.stderr = "COMPILATION ERROR"

        ctx = mgr.prepare_repo_for_task(task, compile_if_needed=True)
        assert ctx.is_compilable is False
        assert ctx.target_classes_dirs == []
        assert "Docker build failed" in (ctx.compile_error or "")
        assert not (mgr.get_task_cache_dir(task) / ".complete").exists()
        mock_stop.assert_called_once()
        assert mock_stop.call_args[0][0].startswith("llm_aug.prep.")
