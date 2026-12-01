import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from llm_augmentation.agents.base_agent import LocalizationResult
from llm_augmentation.benchmark import TaskLoader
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
