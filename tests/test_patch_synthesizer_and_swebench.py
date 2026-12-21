import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from llm_augmentation.agents.base_agent import LocalizationResult
from llm_augmentation.agents.llm_gateway import LLMResponse
from llm_augmentation.benchmark import TaskLoader
from llm_augmentation.benchmark.repo_manager import RepoContext
from llm_augmentation.benchmark.task import Task
from llm_augmentation.evaluation.metrics import EvaluationReport
from llm_augmentation.evaluation.patch_parser import PatchParser
from llm_augmentation.evaluation.swebench_runner import SweBenchResult, SweBenchRunner
from llm_augmentation.repair.patch_synthesizer import PatchSynthesizer
from llm_augmentation.reporting import MarkdownReporter


def test_patch_parser_opening_brace_method_druid_14136():
    """Verifies PatchParser resolves `lookup` rather than stale `@@ remove(` header on druid-14136."""
    loader = TaskLoader()
    task = loader.get_task("apache__druid-14136")
    assert task is not None

    parsed = PatchParser.parse(task.patch)
    assert "lookup" in parsed.method_names, f"Expected 'lookup' in {parsed.method_names}"
    assert "remove" not in parsed.method_names, f"Stale header 'remove' leaked into {parsed.method_names}"
    assert "condenseIntervals" in parsed.method_names


def test_patch_synthesizer_search_replace_and_scoping(tmp_path):
    """Ensures edits are strictly scoped to localized files and indentation-normalized fallback works."""
    orig = {
        "a/Foo.java": "public class Foo {\n    public int val() {\n        return 1;\n    }\n}\n"
    }
    edits = [
        {
            "file": "a/Bar.java",  # Non-localized file must be rejected
            "search": "x",
            "replace": "y",
        },
        {
            "file": "Foo.java",  # Basename match within localized files
            "search": "public int val() {\nreturn 1;\n}",  # Indentation slightly off
            "replace": "    public int val() {\n        return 2;\n    }\n",
        },
    ]
    edited, warnings = PatchSynthesizer.apply_search_replace_edits(orig, edits)
    assert "a/Foo.java" in edited
    assert "return 2;" in edited["a/Foo.java"]
    assert any("Skipped edit targeting non-localized file" in w for w in warnings)


def test_swebench_export_and_report_parsing(tmp_path):
    pred_file = tmp_path / "preds.jsonl"
    SweBenchRunner.export_predictions(
        [{"instance_id": "google__gson-2158", "model_name_or_path": "m", "model_patch": "diff"}],
        pred_file,
    )
    loaded = [json.loads(line) for line in pred_file.read_text(encoding="utf-8").splitlines()]
    assert len(loaded) == 1
    assert loaded[0]["instance_id"] == "google__gson-2158"

    report_json = tmp_path / "report.json"
    report_json.write_text(
        json.dumps({
            "google__gson-2158": {
                "patch_successfully_applied": True,
                "resolved": True,
                "tests_status": {
                    "FAIL_TO_PASS": {"success": ["t1", "t2"], "failure": []},
                    "PASS_TO_PASS": {"success": ["p1"], "failure": []},
                },
            }
        }),
        encoding="utf-8",
    )
    sb_res = SweBenchRunner.parse_instance_report(report_json, "google__gson-2158", "m")
    assert sb_res.resolved is True
    assert sb_res.f2p_passed == 2 and sb_res.f2p_total == 2
    assert sb_res.p2p_passed == 1 and sb_res.p2p_total == 1


def test_rq1b_serialization_and_comparison_markdown():
    rep_a = EvaluationReport(
        task_id="google__gson-2158",
        condition="A",
        model="gpt-oss-120b",
        repair_executed=True,
        patch_generated=True,
        swebench_evaluated=True,
        f2p_passed=0,
        f2p_total=6,
        p2p_passed=0,
        p2p_total=4,
        swebench_resolved=False,
    )
    rep_b = EvaluationReport(
        task_id="google__gson-2158",
        condition="B",
        model="gpt-oss-120b",
        repair_executed=True,
        patch_generated=True,
        compile_checked=True,
        compile_passed=True,
        swebench_evaluated=True,
        f2p_passed=6,
        f2p_total=6,
        p2p_passed=4,
        p2p_total=4,
        swebench_resolved=True,
    )
    d = rep_b.to_dict()
    assert "rq1b_repair" in d
    assert d["rq1b_repair"]["swebench_resolved"] is True

    table = MarkdownReporter.generate_comparison_table({"A": rep_a, "B": rep_b})
    assert "**FAIL_TO_PASS**" in table
    assert "6/6" in table
    assert "**SWE-bench Resolved**" in table


def test_patch_synthesizer_records_all_attempts_and_prompts(tmp_path, monkeypatch):
    """Verifies all repair attempts (prompts, responses, diffs, errors) are recorded and rendered."""
    src_file = tmp_path / "src/Foo.java"
    src_file.parent.mkdir(parents=True)
    src_file.write_text("public class Foo {\n    int f() { return 0; }\n}\n", encoding="utf-8")

    task = Task(
        instance_id="org__proj-1",
        repo="org/proj",
        base_commit="abc123",
        problem_statement="f() should return 42",
        patch="",
        test_patch="",
        image="dummy-image:latest",
    )
    repo_ctx = RepoContext(repo_path=tmp_path, task_id="org__proj-1", base_commit="abc123")
    loc_res = LocalizationResult(
        task_id="org__proj-1",
        condition="A",
        model="test-model",
        predicted_files=["src/Foo.java"],
        predicted_methods=["Foo.f"],
        predicted_lines={"src/Foo.java": [2]},
        root_cause_explanation="Returns 0 instead of 42",
    )

    llm_replies = [
        '```json\n{"edits":[{"file":"src/Foo.java","search":"    int f() { return 0; }","replace":"    int f() { return 1; }"}]}\n```',
        '```json\n{"edits":[{"file":"src/Foo.java","search":"    int f() { return 0; }","replace":"    int f() { return 2; }"}]}\n```',
        '```json\n{"edits":[{"file":"src/Foo.java","search":"    int f() { return 0; }","replace":"    int f() { return 42; }"}]}\n```',
    ]
    call_idx = {"n": 0}

    class FakeGateway:
        def chat_completion(self, messages, model=None):
            i = call_idx["n"]
            call_idx["n"] += 1
            return LLMResponse(
                content=llm_replies[i],
                usage={"prompt_tokens": 100 + i, "completion_tokens": 20 + i, "total_tokens": 120 + 2 * i},
            )

    monkeypatch.setattr(SweBenchRunner, "resolve_task_image", staticmethod(lambda *a, **kw: "dummy-image:latest"))
    monkeypatch.setattr(SweBenchRunner, "ensure_docker_image", staticmethod(lambda *a, **kw: (True, "ok")))
    monkeypatch.setattr(SweBenchRunner, "stop_container", staticmethod(lambda *a, **kw: None))
    monkeypatch.setattr(PatchSynthesizer, "_start_compile_container", lambda *a, **kw: "fake-container")

    compile_outcomes = [
        (False, "ERROR attempt 1: expected 42 got 1"),
        (False, "ERROR attempt 2: expected 42 got 2"),
        (True, ""),
    ]
    comp_idx = {"n": 0}

    def fake_compile_check(container_name, base_commit, model_patch, edited_paths):
        i = comp_idx["n"]
        comp_idx["n"] += 1
        return compile_outcomes[i]

    monkeypatch.setattr(PatchSynthesizer, "_run_container_compile_check", staticmethod(fake_compile_check))

    synth = PatchSynthesizer(model="test-model", gateway=FakeGateway(), max_compile_retries=2)
    result = synth.synthesize(task, repo_ctx, loc_res)

    assert result.repair_attempts == 3
    assert result.compile_passed is True
    assert len(result.attempts_history) == 3

    a1, a2, a3 = result.attempts_history
    assert a1["attempt"] == 1 and a1["status"] == "compile_failed"
    assert "f() should return 42" in a1["user_prompt"]
    assert "return 1;" in a1["model_patch"]
    assert a1["compile_error"] == "ERROR attempt 1: expected 42 got 1"

    assert a2["attempt"] == 2 and a2["status"] == "compile_failed"
    assert "ERROR attempt 1: expected 42 got 1" in a2["user_prompt"]
    assert "return 2;" in a2["model_patch"]
    assert a2["compile_error"] == "ERROR attempt 2: expected 42 got 2"

    assert a3["attempt"] == 3 and a3["status"] == "compile_passed"
    assert "ERROR attempt 2: expected 42 got 2" in a3["user_prompt"]
    assert "return 42;" in a3["model_patch"]
    assert a3["compile_error"] == ""

    serialized = result.to_dict()
    assert len(serialized["attempts"]) == 3
    assert serialized["system_prompt"] == PatchSynthesizer.SYSTEM_PROMPT

    rep = EvaluationReport(
        task_id="org__proj-1",
        condition="A",
        model="test-model",
        repair_executed=True,
        patch_generated=True,
        compile_checked=True,
        compile_passed=True,
        repair_attempts=3,
    )
    md = MarkdownReporter.generate_task_report(rep, repair_trace=serialized)
    assert "## Stage-2 Repair Attempts" in md
    assert "### Repair Attempt 1 (`compile_failed`)" in md
    assert "### Repair Attempt 2 (`compile_failed`)" in md
    assert "### Repair Attempt 3 (`compile_passed`)" in md
    assert "ERROR attempt 1: expected 42 got 1" in md
    assert "ERROR attempt 2: expected 42 got 2" in md


def test_verification_feedback_strips_test_patch_and_sanitizes(tmp_path):
    """Ensures test_patch echo before Start Test Output never leaks and sanitized mode redacts assertion literals."""
    test_log = tmp_path / "test_output.txt"
    test_log.write_text(
        "+ git apply -v - <<'EOF_SECRET'\n"
        "+ public void testSecretHiddenAssertion() { assertEquals(\"SECRET_EXPECTATION\", foo()); }\n"
        "EOF_SECRET\n"
        "+ : '>>>>> Start Test Output'\n"
        "[ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0 <<< FAILURE!\n"
        "[ERROR] org.pkg.FooTest.testZeroLength  Time elapsed: 0.1 s  <<< FAILURE!\n"
        "java.lang.AssertionError: Sizes did not match. expected:<0> but was:<1>\n"
        "\tat org.junit.Assert.fail(Assert.java:89)\n"
        "\tat org.pkg.FooTest.testZeroLength(FooTest.java:42)\n"
        "+ : '>>>>> End Test Output'\n",
        encoding="utf-8",
    )
    sb_res = SweBenchResult(
        instance_id="org__proj-1",
        model_name_or_path="m",
        patch_generated=True,
        patch_applied=True,
        f2p_passed=0,
        f2p_total=1,
        p2p_passed=0,
        p2p_total=2,
        resolved=False,
        test_output_path=str(test_log),
        f2p_failed_tests=["org.pkg.FooTest#testZeroLength"],
        p2p_failed_tests=["org.pkg.FooTest#testOther1", "org.pkg.FooTest#testOther2"],
        failure_reason="Failed 1/1 FAIL_TO_PASS test(s)",
    )

    sanitized_fb = SweBenchRunner.build_verification_feedback(sb_res, mode="sanitized")
    assert "EOF_SECRET" not in sanitized_fb
    assert "SECRET_EXPECTATION" not in sanitized_fb
    assert "expected:<0>" not in sanitized_fb
    assert "org.pkg.FooTest.testZeroLength" in sanitized_fb
    assert "java.lang.AssertionError" in sanitized_fb
    assert "FooTest.java:42" in sanitized_fb
    assert "runner may abort remaining tests with `&&`" in sanitized_fb

    full_fb = SweBenchRunner.build_verification_feedback(sb_res, mode="full")
    assert "EOF_SECRET" not in full_fb
    assert "SECRET_EXPECTATION" not in full_fb
    assert "expected:<0> but was:<1>" in full_fb


def test_synthesize_with_verification_dual_metrics_and_retries(tmp_path, monkeypatch):
    """Verifies Stage-3 verification retries preserve Pass@1 metrics and record verification attempts."""
    src_file = tmp_path / "src/Foo.java"
    src_file.parent.mkdir(parents=True)
    src_file.write_text("public class Foo {\n    int f(int x) { return x; }\n}\n", encoding="utf-8")

    task = Task(
        instance_id="org__proj-2",
        repo="org/proj",
        base_commit="abc123",
        problem_statement="f(0) should return 0; negative should return -1",
        patch="",
        test_patch="",
        image="dummy-image:latest",
    )
    repo_ctx = RepoContext(repo_path=tmp_path, task_id="org__proj-2", base_commit="abc123")
    loc_res = LocalizationResult(
        task_id="org__proj-2",
        condition="A",
        model="test-model",
        predicted_files=["src/Foo.java"],
        predicted_methods=["Foo.f"],
        predicted_lines={"src/Foo.java": [2]},
        root_cause_explanation="Missing negative check",
    )

    llm_replies = [
        '```json\n{"edits":[{"file":"src/Foo.java","search":"    int f(int x) { return x; }","replace":"    int f(int x) { return 1; }"}]}\n```',
        '```json\n{"edits":[{"file":"src/Foo.java","search":"    int f(int x) { return x; }","replace":"    int f(int x) { return x < 0 ? -1 : x; }"}]}\n```',
    ]
    seen_prompts = []

    class FakeGateway:
        def chat_completion(self, messages, model=None):
            idx = len(seen_prompts)
            seen_prompts.append(list(messages))
            return LLMResponse(
                content=llm_replies[idx],
                usage={"prompt_tokens": 50 + idx, "completion_tokens": 10 + idx, "total_tokens": 60 + 2 * idx},
            )

    monkeypatch.setattr(SweBenchRunner, "resolve_task_image", staticmethod(lambda *a, **kw: "dummy-image:latest"))
    monkeypatch.setattr(SweBenchRunner, "ensure_docker_image", staticmethod(lambda *a, **kw: (True, "ok")))
    monkeypatch.setattr(SweBenchRunner, "stop_container", staticmethod(lambda *a, **kw: None))
    monkeypatch.setattr(PatchSynthesizer, "_start_compile_container", lambda *a, **kw: "fake-container")
    monkeypatch.setattr(PatchSynthesizer, "_run_container_compile_check", staticmethod(lambda *a, **kw: (True, "")))

    test_log = tmp_path / "v1_test_output.txt"
    test_log.write_text(
        "+ git apply <<'EOF'\n+ assertEquals(-1, f(-5));\nEOF\n"
        "+ : '>>>>> Start Test Output'\n"
        "[ERROR] org.pkg.FooTest.testNegative  Time elapsed: 0.1 s  <<< FAILURE!\n"
        "java.lang.AssertionError: expected:<-1> but was:<1>\n"
        "\tat org.pkg.FooTest.testNegative(FooTest.java:18)\n"
        "+ : '>>>>> End Test Output'\n",
        encoding="utf-8",
    )

    def fake_eval(patch_text: str, v_attempt: int) -> SweBenchResult:
        if v_attempt == 1:
            return SweBenchResult(
                instance_id="org__proj-2",
                model_name_or_path="test-model-cond-A",
                patch_generated=True,
                patch_applied=True,
                f2p_passed=1,
                f2p_total=2,
                p2p_passed=0,
                p2p_total=1,
                resolved=False,
                eval_duration_seconds=12.3,
                test_output_path=str(test_log),
                f2p_failed_tests=["org.pkg.FooTest#testNegative"],
                p2p_failed_tests=["org.pkg.FooTest#testPositive"],
                failure_reason="Failed 1/2 FAIL_TO_PASS test(s)",
            )
        return SweBenchResult(
            instance_id="org__proj-2",
            model_name_or_path="test-model-cond-A",
            patch_generated=True,
            patch_applied=True,
            f2p_passed=2,
            f2p_total=2,
            p2p_passed=1,
            p2p_total=1,
            resolved=True,
            eval_duration_seconds=14.1,
        )

    synth = PatchSynthesizer(model="test-model", gateway=FakeGateway(), max_compile_retries=2)
    outcome = synth.synthesize_with_verification(
        task=task,
        repo_context=repo_ctx,
        loc_result=loc_res,
        model_label="test-model-cond-A",
        work_dir=tmp_path,
        max_verification_retries=2,
        feedback_mode="sanitized",
        eval_fn=fake_eval,
    )

    assert outcome.initial_swebench.resolved is False
    assert outcome.initial_swebench.f2p_passed == 1
    assert outcome.final_swebench.resolved is True
    assert outcome.final_swebench.f2p_passed == 2
    assert len(outcome.verification_attempts) == 2
    assert outcome.synth_result.repair_attempts == 2
    assert len(outcome.synth_result.attempts_history) == 2
    assert outcome.synth_result.attempts_history[0]["verification_attempt"] == 1
    assert outcome.synth_result.attempts_history[1]["verification_attempt"] == 2

    # Ensure retry prompt carried sanitized verification feedback without leaking assertion expectations
    retry_user_msg = seen_prompts[1][-1]["content"]
    assert "org.pkg.FooTest.testNegative" in retry_user_msg
    assert "java.lang.AssertionError" in retry_user_msg
    assert "expected:<-1>" not in retry_user_msg
    assert "assertEquals(-1" not in retry_user_msg

    rep = EvaluationReport(
        task_id="org__proj-2",
        condition="A",
        model="test-model",
        repair_executed=True,
        patch_generated=True,
        compile_checked=True,
        compile_passed=True,
        repair_attempts=outcome.synth_result.repair_attempts,
        swebench_evaluated=True,
        patch_applied=True,
        f2p_passed=2,
        f2p_total=2,
        p2p_passed=1,
        p2p_total=1,
        swebench_resolved=True,
        initial_swebench_resolved=False,
        initial_f2p_passed=1,
        initial_f2p_total=2,
        verification_attempts=len(outcome.verification_attempts),
        verification_feedback_mode="sanitized",
        verification_latency_seconds=outcome.verification_latency_seconds,
    )
    md = MarkdownReporter.generate_task_report(
        rep,
        repair_trace=outcome.synth_result.to_dict(),
        verification_trace=outcome.verification_attempts,
    )
    assert "Initial SWE-bench Resolved (Pass@1)" in md
    assert "## Stage-3 Verification Attempts" in md
    assert "### Verification Attempt 1 (Failed)" in md
    assert "### Verification Attempt 2 (Resolved)" in md


def test_stage2_baseline_regression_diffing(monkeypatch):
    """Ensures pre-existing base_commit baseline test failures or missing test runners do not fail Stage 2, while new regressions do."""
    unpatched_locale_fail = (
        "[ERROR] Tests run: 9, Failures: 2, Errors: 0, Skipped: 0\n"
        "[ERROR]   DefaultDateTypeAdapterTest.testFormattingInEnUs\n"
        "[ERROR]   DefaultDateTypeAdapterTest.testFormattingInFr\n"
    )
    patched_same_fail = unpatched_locale_fail
    patched_new_regression = (
        unpatched_locale_fail
        + "[ERROR]   DefaultDateTypeAdapterTest.testNullValue:166 » JsonParse\n"
    )

    # Same pre-existing failures -> no new regressions
    has_new, new_list = PatchSynthesizer._has_new_baseline_regressions(patched_same_fail, unpatched_locale_fail, 1)
    assert has_new is False
    assert new_list == []

    # New failure introduced by patch -> caught cleanly
    has_new, new_list = PatchSynthesizer._has_new_baseline_regressions(patched_new_regression, unpatched_locale_fail, 1)
    assert has_new is True
    assert new_list == ["DefaultDateTypeAdapterTest.testNullValue"]

    # Parameterized / FQCN failure lines parsed cleanly
    druid_fail = (
        "[ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0\n"
        "[ERROR] org.apache.druid.timeline.VersionedIntervalTimelineTest.testOverlap\n"
        "[ERROR]   Run 1: VersionedIntervalTimelineTest.testOverlap:482->assertValues:57\n"
    )
    has_new, new_list = PatchSynthesizer._has_new_baseline_regressions(druid_fail, "", 0)
    assert has_new is True
    assert new_list == ["VersionedIntervalTimelineTest.testOverlap"]

    # Test runner unavailable on both patched and unpatched after test-compile -> does not fail Stage 2
    runner_missing = "[ERROR] Failed to execute goal maven-surefire-plugin: Missing surefire-junit47\n"
    has_new, new_list = PatchSynthesizer._has_new_baseline_regressions(runner_missing, runner_missing, 1)
    assert has_new is False

    # Surefire forked provider ClassNotFoundException (e.g. JUnit4Provider) with Tests run: 0 on both -> does not fail Stage 2
    surefire_crash = (
        "[INFO] Tests run: 0, Failures: 0, Errors: 0, Skipped: 0\n"
        "[ERROR] org.apache.maven.surefire.booter.SurefireBooterForkException: There was an error in the forked process\n"
        "[ERROR] java.lang.ClassNotFoundException: org.apache.maven.surefire.junit4.JUnit4Provider\n"
    )
    has_new, new_list = PatchSynthesizer._has_new_baseline_regressions(surefire_crash, surefire_crash, 1)
    assert has_new is False
    assert new_list == []

    # End-to-end _run_container_compile_check with sentinel exit code 99
    import subprocess
    calls = {"n": 0}

    def fake_subprocess_run(cmd, **kwargs):
        calls["n"] += 1
        if cmd[:2] == ["docker", "cp"]:
            return subprocess.CompletedProcess(cmd, 0, "", "")
        stdout = (
            "=== PATCHED_BASELINE_START ===\n"
            + patched_same_fail
            + "\n=== PATCHED_BASELINE_END ===\n"
            + "=== UNPATCHED_BASELINE_RC=1 ===\n"
            + "=== UNPATCHED_BASELINE_START ===\n"
            + unpatched_locale_fail
            + "\n=== UNPATCHED_BASELINE_END ===\n"
        )
        return subprocess.CompletedProcess(cmd, 99, stdout, "")

    monkeypatch.setattr(subprocess, "run", fake_subprocess_run)
    ok, err = PatchSynthesizer._run_container_compile_check(
        "dummy-ctr", "abc123", "diff --git a/Foo.java b/Foo.java\n", ["gson/src/main/java/Foo.java"]
    )
    assert ok is True
    assert err == ""


def test_partial_search_match_retries_and_container_reuse(tmp_path, monkeypatch):
    """Ensures partial search-match edits retry before Docker, compile container is reused, and previous patch is shown."""
    src_file = tmp_path / "src/Foo.java"
    src_file.parent.mkdir(parents=True)
    src_file.write_text("public class Foo {\n    int a() { return 0; }\n    int b() { return 0; }\n}\n", encoding="utf-8")

    task = Task(
        instance_id="org__proj-3",
        repo="org/proj",
        base_commit="abc123",
        problem_statement="a() returns 1 and b() returns 2",
        patch="",
        test_patch="",
        image="dummy-image:latest",
    )
    repo_ctx = RepoContext(repo_path=tmp_path, task_id="org__proj-3", base_commit="abc123")
    loc_res = LocalizationResult(
        task_id="org__proj-3",
        condition="C",
        model="test-model",
        predicted_files=["src/Foo.java"],
        predicted_methods=["Foo.a", "Foo.b"],
        predicted_lines={"src/Foo.java": [2, 3]},
        root_cause_explanation="Both a and b return 0",
    )

    llm_replies = [
        # Verification round 1: fixes only a()
        '```json\n{"edits":[{"file":"src/Foo.java","search":"    int a() { return 0; }","replace":"    int a() { return 1; }"}]}\n```',
        # Verification round 2, attempt 1: second edit targets non-existent/patched line -> partial_search_match!
        '```json\n{"edits":[{"file":"src/Foo.java","search":"    int a() { return 0; }","replace":"    int a() { return 1; }"},{"file":"src/Foo.java","search":"    int b() { return 999; }","replace":"    int b() { return 2; }"}]}\n```',
        # Verification round 2, attempt 2: both edits match unpatched base_commit
        '```json\n{"edits":[{"file":"src/Foo.java","search":"    int a() { return 0; }","replace":"    int a() { return 1; }"},{"file":"src/Foo.java","search":"    int b() { return 0; }","replace":"    int b() { return 2; }"}]}\n```',
    ]
    seen_prompts = []

    class FakeGateway:
        def chat_completion(self, messages, model=None):
            idx = len(seen_prompts)
            seen_prompts.append(list(messages))
            return LLMResponse(
                content=llm_replies[idx],
                usage={"prompt_tokens": 20, "completion_tokens": 10, "total_tokens": 30},
            )

    starts = {"count": 0}
    stops = []
    compile_calls = {"count": 0}

    def fake_start(self, image_name, instance_id, condition):
        starts["count"] += 1
        return "reused-compile-ctr"

    def fake_stop(cname):
        if cname:
            stops.append(cname)

    def fake_compile(container_name, base_commit, model_patch, edited_paths):
        compile_calls["count"] += 1
        return True, ""

    monkeypatch.setattr(SweBenchRunner, "resolve_task_image", staticmethod(lambda *a, **kw: "dummy-image:latest"))
    monkeypatch.setattr(SweBenchRunner, "ensure_docker_image", staticmethod(lambda *a, **kw: (True, "ok")))
    monkeypatch.setattr(SweBenchRunner, "stop_container", staticmethod(fake_stop))
    monkeypatch.setattr(PatchSynthesizer, "_start_compile_container", fake_start)
    monkeypatch.setattr(PatchSynthesizer, "_run_container_compile_check", staticmethod(fake_compile))

    def fake_eval(patch_text: str, v_attempt: int) -> SweBenchResult:
        if v_attempt == 1:
            return SweBenchResult(
                instance_id="org__proj-3",
                model_name_or_path="test-model-cond-C",
                patch_generated=True,
                patch_applied=True,
                f2p_passed=0,
                f2p_total=1,
                resolved=False,
                failure_reason="Failed 1/1 FAIL_TO_PASS test(s)",
            )
        return SweBenchResult(
            instance_id="org__proj-3",
            model_name_or_path="test-model-cond-C",
            patch_generated=True,
            patch_applied=True,
            f2p_passed=1,
            f2p_total=1,
            resolved=True,
        )

    synth = PatchSynthesizer(model="test-model", gateway=FakeGateway(), max_compile_retries=2)
    outcome = synth.synthesize_with_verification(
        task=task,
        repo_context=repo_ctx,
        loc_result=loc_res,
        model_label="test-model-cond-C",
        work_dir=tmp_path,
        max_verification_retries=2,
        eval_fn=fake_eval,
    )

    assert outcome.final_swebench.resolved is True
    assert starts["count"] == 1  # Compile container created ONCE and reused across Stage-3 rounds
    assert stops == ["reused-compile-ctr"]
    assert compile_calls["count"] == 2  # Never ran compile check on the partial_search_match attempt!
    assert len(outcome.synth_result.attempts_history) == 3
    assert outcome.synth_result.attempts_history[1]["status"] == "partial_search_match"
    assert "Previous patch that was evaluated:" in seen_prompts[1][-1]["content"]
    assert "return 1;" in seen_prompts[1][-1]["content"]
    assert "ORIGINAL unpatched `base_commit`" in seen_prompts[2][-1]["content"]


def test_compile_check_selects_baseline_tests_per_stem(monkeypatch):
    """Ensures multi-file edits generate per-stem baseline test selection instead of a global head-4 truncation."""
    import subprocess

    captured_scripts = []

    def fake_run(cmd, **kwargs):
        if cmd[:2] == ["docker", "exec"]:
            captured_scripts.append(cmd[-1])
        return subprocess.CompletedProcess(cmd, 0, "", "")

    monkeypatch.setattr(subprocess, "run", fake_run)
    ok, err = PatchSynthesizer._run_container_compile_check(
        "dummy-ctr",
        "abc123",
        "diff --git a/gson/src/main/java/Gson.java b/gson/src/main/java/Gson.java\n",
        ["gson/src/main/java/Gson.java", "gson/src/main/java/TypeAdapters.java"],
    )
    assert ok is True
    assert err == ""
    assert captured_scripts
    script = captured_scripts[0]
    assert "EDITED_STEMS='Gson TypeAdapters'" in script
    assert "PER_STEM_LIMIT=3" in script


def test_format_compile_error_lines_preserves_ecj_and_javac_details():
    """Ensures ECJ/Ant and javac compiler mismatch details are preserved instead of only 'BUILD FAILED'."""
    ecj_output = [
        "compile:",
        "[compile:javac] Compiling 3 source files to /testbed/build/lombok-main",
        "Compile errors:",
        "----------",
        "1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleVal.java (at line 133)",
        "    type = resolver.resolveMethodMember(localNode, local.init).type;",
        "                    ^^^^^^^^^^^^^^^^^^^",
        "The method resolveMethodMember(JavacNode) is not applicable for the arguments (JavacNode, JCTree.JCExpression)",
        "----------",
        "BUILD FAILED",
        "/testbed/buildScripts/compile.ant.xml:163: Compilation not successful",
    ]
    extracted_ecj = "\n".join(PatchSynthesizer._format_compile_error_lines(ecj_output))
    assert "1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleVal.java (at line 133)" in extracted_ecj
    assert "The method resolveMethodMember(JavacNode) is not applicable" in extracted_ecj

    javac_output = [
        "[INFO] Compiling 2 source files",
        "src/Foo.java:14: error: cannot find symbol",
        "    bar.missingMethod();",
        "       ^",
        "  symbol:   method missingMethod()",
        "  location: variable bar of type Bar",
        "[ERROR] Failed to execute goal",
    ]
    extracted_javac = "\n".join(PatchSynthesizer._format_compile_error_lines(javac_output))
    assert "src/Foo.java:14: error: cannot find symbol" in extracted_javac
    assert "symbol:   method missingMethod()" in extracted_javac


def test_gradle_baseline_failure_parsing():
    """Ensures Gradle JUnit failure lines are parsed and diffed identically to Maven Surefire."""
    unpatched = (
        "org.apache.lucene.queries.intervals.TestIntervalBuilder > testKnownIssue FAILED\n"
        "10 tests completed, 1 failed\n"
    )
    patched = (
        "org.apache.lucene.queries.intervals.TestIntervalBuilder > testKnownIssue FAILED\n"
        "org.apache.lucene.queries.intervals.TestIntervalBuilder > testNewRegression FAILED\n"
        "10 tests completed, 2 failed\n"
    )
    has_new, new_list = PatchSynthesizer._has_new_baseline_regressions(patched, unpatched, 1)
    assert has_new is True
    assert new_list == ["TestIntervalBuilder.testNewRegression"]

    has_same, same_list = PatchSynthesizer._has_new_baseline_regressions(unpatched, unpatched, 1)
    assert has_same is False
    assert same_list == []


def test_sanitized_feedback_preserves_checkstyle_and_compile_errors(tmp_path):
    """Ensures Checkstyle and compiler errors (zero test_patch leakage) survive sanitized mode and Maven footers are stripped."""
    log_file = tmp_path / "test_output.txt"
    log_file.write_text(
        "+ git apply <<'EOF_SECRET'\n+ assertEquals(\"HIDDEN\", x);\nEOF_SECRET\n"
        "+ : '>>>>> Start Test Output'\n"
        "[ERROR] /testbed/src/Foo.java:40: Wrong order for 'java.util.Collections' import. [ImportOrder]\n"
        "[ERROR] COMPILATION ERROR :\n"
        "[ERROR] /testbed/src/Foo.java:[100,12] cannot find symbol\n"
        "[ERROR]   symbol:   method isEmpty()\n"
        "[ERROR]   location: variable interval of type org.joda.time.Interval\n"
        "[ERROR] To see the full stack trace of the errors, re-run Maven using the -e switch.\n"
        "[ERROR] Re-run Maven using the -X switch to enable full debug logging.\n"
        "[ERROR] -> [Help 1]\n"
        "+ : '>>>>> End Test Output'\n",
        encoding="utf-8",
    )
    sb_res = SweBenchResult(
        instance_id="org__proj-99",
        model_name_or_path="m",
        patch_generated=True,
        patch_applied=True,
        f2p_passed=0,
        f2p_total=3,
        resolved=False,
        test_output_path=str(log_file),
        failure_reason="Failed 3/3 FAIL_TO_PASS test(s)",
    )
    fb = SweBenchRunner.build_verification_feedback(sb_res, mode="sanitized")
    assert "HIDDEN" not in fb
    assert "ImportOrder" in fb
    assert "cannot find symbol" in fb
    assert "symbol:   method isEmpty()" in fb
    assert "Re-run Maven" not in fb
    assert "[Help 1]" not in fb

    formatted = "\n".join(PatchSynthesizer._format_compile_error_lines(log_file.read_text().splitlines(), limit=10))
    assert "cannot find symbol" in formatted
    assert "Re-run Maven" not in formatted
    assert "[Help 1]" not in formatted
