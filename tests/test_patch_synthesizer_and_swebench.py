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
from llm_augmentation.evaluation.swebench_runner import SweBenchRunner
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
