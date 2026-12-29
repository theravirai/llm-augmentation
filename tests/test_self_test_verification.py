import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from llm_augmentation.agents.base_agent import LocalizationResult
from llm_augmentation.agents.llm_gateway import LLMResponse
from llm_augmentation.benchmark.repo_manager import RepoContext
from llm_augmentation.benchmark.task import Task
from llm_augmentation.evaluation.metrics import EvaluationReport
from llm_augmentation.evaluation.swebench_runner import SweBenchResult
from llm_augmentation.repair import (
    PatchSynthesizer,
    SelfTestExecutionResult,
    SelfTestGenerator,
    SelfTestSpec,
)
from llm_augmentation.reporting import MarkdownReporter
from scripts.run_selftest_eval import load_saved_localization


class _SeqGateway:
    """Returns canned LLM responses in sequence and records all prompts."""

    def __init__(self, responses):
        self.responses = list(responses)
        self.calls = []

    def chat_completion(self, messages, tools=None, model=None, temperature=0.0):
        self.calls.append({"messages": [dict(m) for m in messages], "tools": tools, "model": model})
        resp = self.responses.pop(0)
        return resp


def _make_task(tmp_path: Path, secret_sentinel: str = "SECRET_HIDDEN_F2P_TOKEN_XYZ"):
    repo_dir = tmp_path / "repo"
    (repo_dir / "src/main/java/pkg").mkdir(parents=True)
    (repo_dir / "src/test/java/pkg").mkdir(parents=True)
    (repo_dir / "src/main/java/pkg/Foo.java").write_text(
        "package pkg;\n"
        "public class Foo {\n"
        "    public int compute(int x) {\n"
        "        return x;\n"
        "    }\n"
        "}\n",
        encoding="utf-8",
    )
    (repo_dir / "src/test/java/pkg/FooTest.java").write_text(
        "package pkg;\npublic class FooTest {}\n",
        encoding="utf-8",
    )
    task = Task(
        instance_id="acme__demo-42",
        repo="acme/demo",
        base_commit="deadbeef" * 5,
        problem_statement="Foo.compute(2) should return 4 instead of 2.",
        patch=f"diff --git a/src/main/java/pkg/Foo.java b/src/main/java/pkg/Foo.java\n// {secret_sentinel}",
        test_patch=f"diff --git a/src/test/java/pkg/HiddenTest.java b/src/test/java/pkg/HiddenTest.java\n// {secret_sentinel}",
        hints_text=secret_sentinel,
        fail_to_pass=[f"pkg.HiddenTest#{secret_sentinel}"],
        pass_to_pass=[f"pkg.OtherTest#{secret_sentinel}"],
        eval_script=secret_sentinel,
    )
    ctx = RepoContext(
        repo_path=repo_dir,
        task_id=task.instance_id,
        base_commit=task.base_commit,
        build_system="maven",
        jdk_version="11",
    )
    return task, ctx, secret_sentinel


def test_zero_oracle_isolation_and_reproduction_gate(tmp_path: Path):
    task, ctx, sentinel = _make_task(tmp_path)
    # First attempt passes trivially on unpatched code (must be rejected!), second reproduces bug (accepted!).
    tautology_json = json.dumps({
        "test_rel_path": "src/test/java/pkg/SelfReproTest_42.java",
        "test_class": "pkg.SelfReproTest_42",
        "test_module": "",
        "rationale": "tautology",
        "test_code": "package pkg;\nimport org.junit.Test;\npublic class SelfReproTest_42 { @Test public void t() {} }",
    })
    repro_json = json.dumps({
        "test_rel_path": "src/test/java/pkg/SelfReproTest_42.java",
        "test_class": "pkg.SelfReproTest_42",
        "test_module": "",
        "rationale": "checks compute(2) == 4",
        "test_code": (
            "package pkg;\nimport org.junit.Test;\nimport static org.junit.Assert.*;\n"
            "public class SelfReproTest_42 { @Test public void t() { assertEquals(4, new Foo().compute(2)); } }"
        ),
    })
    gw = _SeqGateway([
        LLMResponse(content=f"```json\n{tautology_json}\n```", usage={"prompt_tokens": 100, "completion_tokens": 50, "total_tokens": 150}),
        LLMResponse(content=f"```json\n{repro_json}\n```", usage={"prompt_tokens": 120, "completion_tokens": 60, "total_tokens": 180}),
    ])
    exec_outcomes = [
        SelfTestExecutionResult(status="passed", compiled=True, passed=True, failed=False, tests_run=1),
        SelfTestExecutionResult(
            status="failed",
            compiled=True,
            passed=False,
            failed=True,
            tests_run=1,
            failure_summary="AssertionError: expected:<4> but was:<2>",
        ),
    ]
    gen = SelfTestGenerator(gateway=gw, cache_dir=tmp_path / "cache", max_gen_attempts=2)
    spec = gen.generate_or_load(task, ctx, exec_fn=lambda *a: exec_outcomes.pop(0))

    assert spec.valid is True
    assert spec.compiled_on_base is True
    assert spec.failed_on_base is True
    assert spec.generation_attempts == 2
    assert spec.token_usage["total_tokens"] == 330

    # Ensure zero leakage of any hidden task fields into ANY prompt sent to the LLM.
    all_prompt_text = json.dumps(gw.calls)
    assert sentinel not in all_prompt_text
    assert "HiddenTest" not in all_prompt_text

    # Cache hit skips LLM calls entirely.
    gw_empty = _SeqGateway([])
    gen_cached = SelfTestGenerator(gateway=gw_empty, cache_dir=tmp_path / "cache")
    reloaded = gen_cached.generate_or_load(task, ctx, exec_fn=lambda *a: (_ for _ in ()).throw(AssertionError("should not exec")))
    assert reloaded.valid is True
    assert reloaded.sha256 == spec.sha256
    assert len(gw_empty.calls) == 0

    # Tampering with cached java file invalidates cache.
    java_path, _ = gen_cached.get_cache_paths(task)
    java_path.write_text(java_path.read_text() + "// tamper", encoding="utf-8")
    assert gen_cached.load_cached(task) is None


def test_parse_and_validate_spec_blocks_unsafe_and_colliding_paths(tmp_path: Path):
    task, ctx, _ = _make_task(tmp_path)
    bad_cases = [
        {"test_rel_path": "../escape/SelfReproTest.java", "test_code": "public class SelfReproTest {}"},
        {"test_rel_path": "/abs/SelfReproTest.java", "test_code": "public class SelfReproTest {}"},
        {"test_rel_path": "src/main/java/pkg/SelfReproTest.java", "test_code": "package pkg;\npublic class SelfReproTest {}"},
        {"test_rel_path": "src/test/java/pkg/FooTest.java", "test_code": "package pkg;\npublic class FooTest {}"},
    ]
    for case in bad_cases:
        parsed, err = SelfTestGenerator._parse_and_validate_spec(
            f"```json\n{json.dumps(case)}\n```",
            ctx.repo_path,
            "SelfReproTest_42",
        )
        assert parsed is None and err


def test_parse_enforces_test_prefix_and_rejects_setup_exception(tmp_path: Path):
    task, ctx, _ = _make_task(tmp_path)
    # Name without leading `Test` gets auto-prefixed so Lucene `**/Test*.class` discovers it.
    spec_obj = {
        "test_rel_path": "src/test/java/pkg/SelfRepro_42.java",
        "test_class": "pkg.SelfRepro_42",
        "test_code": "package pkg;\npublic class SelfRepro_42 { public SelfRepro_42() {} Class<?> c = SelfRepro_42.class; }",
    }
    parsed, err = SelfTestGenerator._parse_and_validate_spec(
        f"```json\n{json.dumps(spec_obj)}\n```",
        ctx.repo_path,
        "TestSelfRepro_42",
    )
    assert err == "" and parsed is not None
    rel, cls_name, _, _, code = parsed
    assert rel == "src/test/java/pkg/TestSelfRepro_42.java"
    assert cls_name == "pkg.TestSelfRepro_42"
    assert "public class TestSelfRepro_42" in code
    assert "public TestSelfRepro_42()" in code
    assert "TestSelfRepro_42.class" in code

    # Unexpected EOFException on an issue that doesn't report EOFException must be rejected.
    bad_exc = SelfTestExecutionResult(
        status="failed",
        compiled=True,
        passed=False,
        failed=True,
        tests_run=1,
        failure_summary="java.io.EOFException: End of input at line 1 column 1 path $",
    )
    good_assert = SelfTestExecutionResult(
        status="failed",
        compiled=True,
        passed=False,
        failed=True,
        tests_run=1,
        failure_summary="junit.framework.AssertionFailedError: expected:<false> but was:<true>",
    )
    gw = _SeqGateway([
        LLMResponse(content=f"```json\n{json.dumps(spec_obj)}\n```", usage={"prompt_tokens": 10, "completion_tokens": 10, "total_tokens": 20}),
        LLMResponse(content=f"```json\n{json.dumps(spec_obj)}\n```", usage={"prompt_tokens": 10, "completion_tokens": 10, "total_tokens": 20}),
    ])
    exec_seq = [bad_exc, good_assert]
    gen = SelfTestGenerator(gateway=gw, cache_dir=tmp_path / "cache2", max_gen_attempts=2)
    spec = gen.generate_or_load(task, ctx, exec_fn=lambda *a: exec_seq.pop(0))
    assert spec.valid is True
    assert spec.generation_attempts == 2
    assert spec.base_failure_kind == "assertion"


def test_parse_metadata_json_plus_raw_java_block_and_compiler_context(tmp_path: Path):
    _, ctx, _ = _make_task(tmp_path)
    raw = (
        '```json\n'
        '{"test_rel_path": "src/test/java/pkg/TestSelfRepro_99.java", '
        '"test_class": "pkg.TestSelfRepro_99", "test_module": "", "rationale": "checks quotes"}\n'
        '```\n'
        '```java\n'
        'package pkg;\n'
        'import org.junit.Test;\n'
        'public class TestSelfRepro_99 {\n'
        '  @Test public void t() { String s = "unescaped \\"quote\\""; }\n'
        '}\n'
        '```\n'
    )
    parsed, err = SelfTestGenerator._parse_and_validate_spec(raw, ctx.repo_path, "TestSelfRepro_99")
    assert err == "" and parsed is not None
    rel, cls_name, _, _, code = parsed
    assert rel == "src/test/java/pkg/TestSelfRepro_99.java"
    assert cls_name == "pkg.TestSelfRepro_99"
    assert 'String s = "unescaped \\"quote\\"";' in code

    log = (
        "Foo.java:40: error: cannot find symbol\n"
        "    IndexReader reader = DirectoryReader.open(w);\n"
        "                         ^\n"
        "  symbol:   variable DirectoryReader\n"
        "  location: class TestSelfRepro_13704\n"
        "1 error\n"
    )
    summary = SelfTestGenerator._extract_concise_lines(log, limit=20)
    assert "symbol:   variable DirectoryReader" in summary
    assert "location: class TestSelfRepro_13704" in summary


def test_rejects_env_setup_assertion_false_positive(tmp_path: Path):
    task, ctx, _ = _make_task(tmp_path)
    spec_obj = {
        "test_rel_path": "src/test/java/pkg/TestSelfRepro_42.java",
        "test_class": "pkg.TestSelfRepro_42",
        "rationale": "repro",
    }
    raw = f"```json\n{json.dumps(spec_obj)}\n```\n```java\npackage pkg;\npublic class TestSelfRepro_42 {{}}\n```"
    gw = _SeqGateway([
        LLMResponse(content=raw, usage={"prompt_tokens": 10, "completion_tokens": 10, "total_tokens": 20}),
        LLMResponse(content=raw, usage={"prompt_tokens": 10, "completion_tokens": 10, "total_tokens": 20}),
    ])
    exec_seq = [
        SelfTestExecutionResult(
            status="failed", compiled=True, passed=False, failed=True, tests_run=1,
            failure_summary="java.lang.AssertionError: Lombok jar not found on classpath",
        ),
        SelfTestExecutionResult(
            status="failed", compiled=True, passed=False, failed=True, tests_run=1,
            failure_summary="java.lang.AssertionError: expected:<4> but was:<2>",
        ),
    ]
    gen = SelfTestGenerator(gateway=gw, cache_dir=tmp_path / "cache3", max_gen_attempts=2)
    spec = gen.generate_or_load(task, ctx, exec_fn=lambda *a: exec_seq.pop(0))
    assert spec.valid is True
    assert spec.generation_attempts == 2
    assert spec.base_failure_kind == "assertion"


def test_package_dir_fallback_prefers_exact_package_over_subpackage(tmp_path: Path):
    repo = tmp_path / "repo"
    (repo / "extras/src/test/java/com/acme/sub").mkdir(parents=True)
    (repo / "core/src/test/java/com/acme").mkdir(parents=True)
    (repo / "extras/src/test/java/com/acme/sub/SubTest.java").write_text("class SubTest {}", encoding="utf-8")
    (repo / "core/src/test/java/com/acme/CoreTest.java").write_text("class CoreTest {}", encoding="utf-8")
    raw = '```json\n{"test_class": "com.acme.TestSelfRepro_7", "rationale": "x"}\n```\n```java\npackage com.acme;\npublic class TestSelfRepro_7 {}\n```'
    parsed, err = SelfTestGenerator._parse_and_validate_spec(raw, repo, "TestSelfRepro_7")
    assert err == "" and parsed is not None
    assert parsed[0] == "core/src/test/java/com/acme/TestSelfRepro_7.java"


def test_classify_self_test_output_all_build_systems():
    # Ant / JUnitCore
    jc_pass = "=== SELFTEST_PHASE=compile ===\n=== SELFTEST_COMPILE_RC=0 ===\n=== SELFTEST_PHASE=run ===\nJUnit version 4.13\n.\nOK (1 test)\n=== SELFTEST_RUN_RC=0 ==="
    r = SelfTestGenerator.classify_self_test_output(jc_pass, 0)
    assert (r.status, r.compiled, r.passed, r.failed, r.tests_run) == ("passed", True, True, False, 1)

    jc_fail = "=== SELFTEST_PHASE=compile ===\n=== SELFTEST_COMPILE_RC=0 ===\n=== SELFTEST_PHASE=run ===\nFAILURES!!!\nTests run: 1,  Failures: 1\n=== SELFTEST_RUN_RC=1 ==="
    r = SelfTestGenerator.classify_self_test_output(jc_fail, 1)
    assert (r.status, r.compiled, r.passed, r.failed, r.tests_run) == ("failed", True, False, True, 1)

    # Maven Surefire
    mvn_fail = "=== SELFTEST_PHASE=compile ===\n=== SELFTEST_COMPILE_RC=0 ===\n=== SELFTEST_PHASE=run ===\n[ERROR] Tests run: 2, Failures: 1, Errors: 0, Skipped: 0\n=== SELFTEST_RUN_RC=1 ==="
    r = SelfTestGenerator.classify_self_test_output(mvn_fail, 1)
    assert (r.status, r.compiled, r.failed, r.tests_run) == ("failed", True, True, 2)

    mvn_comp_err = "=== SELFTEST_PHASE=compile ===\n[ERROR] Foo.java:1: error: cannot find symbol\n=== SELFTEST_COMPILE_RC=1 ==="
    r = SelfTestGenerator.classify_self_test_output(mvn_comp_err, 1)
    assert (r.status, r.compiled) == ("compile_error", False)

    # Gradle
    gr_pass = "=== SELFTEST_PHASE=compile ===\n=== SELFTEST_COMPILE_RC=0 ===\n=== SELFTEST_PHASE=run ===\n> Task :lucene:queries:test\nBUILD SUCCESSFUL in 10s\n=== SELFTEST_RUN_RC=0 ==="
    r = SelfTestGenerator.classify_self_test_output(gr_pass, 0)
    assert (r.status, r.compiled, r.passed) == ("passed", True, True)

    gr_none = "=== SELFTEST_PHASE=compile ===\n=== SELFTEST_COMPILE_RC=0 ===\n=== SELFTEST_PHASE=run ===\nNo tests found for given includes: [pkg.Missing]\n=== SELFTEST_RUN_RC=1 ==="
    r = SelfTestGenerator.classify_self_test_output(gr_none, 1)
    assert r.status == "infra_error"

    gr_fail = "=== SELFTEST_PHASE=compile ===\n=== SELFTEST_COMPILE_RC=0 ===\n=== SELFTEST_PHASE=run ===\norg.apache.lucene.TestFoo > testBug FAILED\n1 test completed, 1 failed\n=== SELFTEST_RUN_RC=1 ==="
    r = SelfTestGenerator.classify_self_test_output(gr_fail, 1)
    assert (r.status, r.compiled, r.failed, r.tests_run) == ("failed", True, True, 1)


def test_patch_synthesizer_retries_impl_with_frozen_test_and_excludes_test_from_diff(tmp_path: Path):
    task, ctx, _ = _make_task(tmp_path)
    loc = LocalizationResult(
        task_id=task.instance_id,
        condition="B",
        model="mock",
        predicted_files=["src/main/java/pkg/Foo.java"],
        predicted_methods=["pkg.Foo.compute"],
        predicted_lines={"src/main/java/pkg/Foo.java": [4]},
        root_cause_explanation="Returns x instead of x * 2",
    )
    frozen_test = SelfTestSpec(
        schema_version=1,
        task_id=task.instance_id,
        repo=task.repo,
        base_commit=task.base_commit,
        build_system="maven",
        test_rel_path="src/test/java/pkg/SelfReproTest_42.java",
        test_class="pkg.SelfReproTest_42",
        test_code="package pkg;\npublic class SelfReproTest_42 { /* frozen */ }",
        valid=True,
        compiled_on_base=True,
        failed_on_base=True,
        token_usage={"total_tokens": 200},
    )
    orig_code = frozen_test.test_code

    # Attempt 1 produces wrong fix (x + 1 -> fails frozen self-test); Attempt 2 fixes (x * 2 -> passes!).
    wrong_edit = json.dumps({"edits": [{"file": "src/main/java/pkg/Foo.java", "search": "        return x;", "replace": "        return x + 1;"}]})
    right_edit = json.dumps({"edits": [{"file": "src/main/java/pkg/Foo.java", "search": "        return x;", "replace": "        return x * 2;"}]})
    gw = _SeqGateway([
        LLMResponse(content=f"```json\n{wrong_edit}\n```", usage={"prompt_tokens": 50, "completion_tokens": 20, "total_tokens": 70}),
        LLMResponse(content=f"```json\n{right_edit}\n```", usage={"prompt_tokens": 90, "completion_tokens": 25, "total_tokens": 115}),
    ])
    seen_patches = []

    def fake_st(patch_text: str, spec: SelfTestSpec):
        seen_patches.append(patch_text)
        assert spec.test_code == orig_code  # test remains strictly frozen
        if "return x * 2;" in patch_text:
            return SelfTestExecutionResult(status="passed", compiled=True, passed=True, failed=False, tests_run=1)
        return SelfTestExecutionResult(status="failed", compiled=True, passed=False, failed=True, tests_run=1, failure_summary="expected 4 got 3")

    synth = PatchSynthesizer(gateway=gw, max_compile_retries=0, max_self_test_retries=2)
    outcome = synth.synthesize_with_verification(
        task=task,
        repo_context=ctx,
        loc_result=loc,
        model_label="mock-cond-B",
        work_dir=tmp_path / "sb",
        max_verification_retries=0,
        eval_fn=lambda p, att: SweBenchResult(
            instance_id=task.instance_id,
            model_name_or_path="mock-cond-B",
            patch_generated=True,
            patch_applied=True,
            f2p_passed=1,
            f2p_total=1,
            resolved=True,
        ),
        self_test_spec=frozen_test,
        self_test_fn=fake_st,
    )

    assert len(seen_patches) == 2
    assert outcome.synth_result.self_test_generated is True
    assert outcome.synth_result.self_test_valid is True
    assert outcome.synth_result.self_test_passed is True
    assert outcome.synth_result.self_test_retries == 1
    assert "return x * 2;" in outcome.synth_result.model_patch
    assert "SelfReproTest" not in outcome.synth_result.model_patch
    assert len(outcome.verification_attempts) == 1  # single-shot official eval only!
    assert outcome.final_swebench.resolved is True


def test_load_saved_localization_and_reporter(tmp_path: Path):
    trace_file = tmp_path / "acme__demo-42_cond_B_trace.json"
    trace_file.write_text(json.dumps({
        "task_id": "acme__demo-42",
        "condition": "B",
        "model": "gpt-oss-120b",
        "raw_output": '```json\n{"localized_files": ["src/main/java/pkg/Foo.java"], "localized_classes": ["pkg.Foo"], "localized_methods": ["pkg.Foo.compute"], "localized_lines": {"src/main/java/pkg/Foo.java": [4]}, "root_cause_explanation": "wrong math"}\n```',
        "tool_calls_trace": [],
        "evaluation": {"rq2_cost": {"tool_calls_count": 3, "prompt_tokens": 100, "completion_tokens": 20, "total_tokens": 120, "latency_seconds": 5.0}},
    }), encoding="utf-8")

    loc, _ = load_saved_localization(trace_file)
    assert loc.predicted_files == ["src/main/java/pkg/Foo.java"]
    assert loc.predicted_lines == {"src/main/java/pkg/Foo.java": [4]}
    assert loc.token_usage["total_tokens"] == 120

    rep = EvaluationReport(
        task_id="acme__demo-42",
        condition="B",
        model="gpt-oss-120b",
        repair_executed=True,
        swebench_evaluated=True,
        self_test_generated=True,
        self_test_valid=True,
        self_test_passed=True,
        self_test_retries=1,
        self_test_class="pkg.SelfReproTest_42",
    )
    assert rep.to_dict()["rq1b_repair"]["self_test_passed"] is True
    md = MarkdownReporter.generate_task_report(rep)
    assert "Self-Generated Test" in md and "Self-Test on Patch" in md
