import json
import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from llm_augmentation.agents.condition_b_agent import ConditionBAgent
from llm_augmentation.agents.condition_c_agent import ConditionCAgent
from llm_augmentation.benchmark.repo_manager import RepoContext
from llm_augmentation.benchmark.task import Task
from llm_augmentation.mcp.client import McpClient
from llm_augmentation.mcp.sootup_runner import SootUpContainerRunner
from llm_augmentation.mcp.tool_schemas import SOOTUP_TOOLS


def test_prompts_and_schemas_are_repository_agnostic():
    assert len(SOOTUP_TOOLS) == 5
    tool_names = {t["name"] for t in SOOTUP_TOOLS}
    assert tool_names == {
        "sootup_hierarchy",
        "sootup_inspect_method",
        "sootup_find_allocations",
        "sootup_find_invocations",
        "sootup_callgraph",
    }

    hierarchy_props = next(t for t in SOOTUP_TOOLS if t["name"] == "sootup_hierarchy")["parameters"]["properties"]
    assert "target_method" in hierarchy_props
    for tool_def in SOOTUP_TOOLS:
        assert "target_dir" not in tool_def["parameters"]["properties"]

    inv_props = next(t for t in SOOTUP_TOOLS if t["name"] == "sootup_find_invocations")["parameters"]["properties"]
    assert "signature_filter" in inv_props
    inspect_props = next(t for t in SOOTUP_TOOLS if t["name"] == "sootup_inspect_method")["parameters"]["properties"]
    assert "include_inner" in inspect_props

    forbidden = [
        "TypeAdapter",
        "Gson$1",
        "doubleAdapter",
        "JodaUtils",
        "condenseIntervals",
        "MultipleIntervalSegmentSpec",
        "JsonTreeReader",
    ]
    for prompt in (ConditionBAgent.SYSTEM_PROMPT, ConditionCAgent.SYSTEM_PROMPT):
        for token in forbidden:
            assert token not in prompt, f"Unexpected repo-specific token '{token}' in SYSTEM_PROMPT"


def test_condition_b_target_extraction_is_repo_agnostic(tmp_path: Path):
    repo_dir = tmp_path / "src_repo"
    pkg_dir = repo_dir / "src" / "main" / "java" / "com" / "acme"
    pkg_dir.mkdir(parents=True)

    (pkg_dir / "BaseProcessor.java").write_text("package com.acme;\npublic abstract class BaseProcessor {}\n")
    (pkg_dir / "DataSink.java").write_text("package com.acme;\npublic class DataSink { public void emit(Number n) {} }\n")
    (pkg_dir / "BatchRunner.java").write_text("package com.acme;\npublic class BatchRunner {}\n")

    task = Task(
        instance_id="acme__widget-101",
        repo="acme/widget",
        base_commit="deadbeef",
        problem_statement=(
            "The built-in base processors fail to validate bounds when calling `DataSink.emit(Number)` "
            "inside `BatchRunner.dispatch(Object)`."
        ),
        patch="",
        test_patch="",
    )
    repo_ctx = RepoContext(repo_path=repo_dir, task_id=task.instance_id, base_commit=task.base_commit)
    agent = ConditionBAgent()
    classes, methods, call_specs = agent._identify_target_elements(task, repo_ctx)

    assert "com.acme.DataSink" in classes
    assert "com.acme.BatchRunner" in classes
    assert "com.acme.BaseProcessor" in classes
    assert "emit" in methods
    assert "dispatch" in methods
    assert ("com.acme.DataSink", "emit", "Number") in call_specs


def test_condition_b_cache_schema_v2_invalidates_v1(tmp_path: Path):
    facts_dir = tmp_path / "facts"
    facts_dir.mkdir()
    task = Task(
        instance_id="acme__widget-202",
        repo="acme/widget",
        base_commit="abc1234",
        problem_statement="Bug report",
        patch="",
        test_patch="",
    )
    meta_file = facts_dir / f"{task.instance_id}.meta.json"
    txt_file = facts_dir / f"{task.instance_id}.txt"
    txt_file.write_text("stale v1 facts", encoding="utf-8")
    meta_file.write_text(
        json.dumps(
            {
                "task_id": task.instance_id,
                "base_commit": task.base_commit,
                "schema_version": 1,
                "manifest_sha256": None,
                "target_classes_arg": "",
                "facts_sha256": "abc",
            }
        ),
        encoding="utf-8",
    )

    repo_dir = tmp_path / "repo"
    repo_dir.mkdir()
    ctx = RepoContext(repo_path=repo_dir, task_id=task.instance_id, base_commit=task.base_commit)
    agent = ConditionBAgent(precomputed_facts_dir=facts_dir)
    assert agent.FACTS_CACHE_SCHEMA_VERSION >= 3
    content, reason = agent._validate_cached_facts(txt_file, meta_file, task, ctx, None)
    assert content is None
    assert "schema_version mismatch" in reason


def test_condition_b_followup_caller_extraction_is_repo_agnostic():
    sample_block = (
        "=== INVOCATION SITE FACT ===\n"
        "Target Method: *.clamp\n"
        "Total Matches: 4 across 3 declaring files/containers\n"
        "Containers summary: com.acme.CoreEngine (1), com.acme.MathUtils (2), com.acme.Worker (1)\n"
        "Container sites overview:\n"
        " - com.acme.CoreEngine: compute:40 [CoreEngine.clamp]\n"
        " - com.acme.MathUtils: sanitizeRanges:88, mergeBounds:112 [CoreEngine.clamp]\n"
        " - com.acme.Worker: <init>:20 [CoreEngine.clamp]\n"
    )
    hops = ConditionBAgent._extract_followup_caller_targets(
        [sample_block],
        classes_to_query=["com.acme.CoreEngine"],
        max_targets=2,
    )
    assert hops[0] == ("com.acme.MathUtils", "sanitizeRanges")
    assert ("com.acme.MathUtils", "mergeBounds") in hops
    assert all(m != "<init>" for _, m in hops)


def test_condition_b_followup_handles_via_factory_and_intraclass_wrappers():
    overview_block = (
        "=== INVOCATION SITE FACT ===\n"
        "Target Method: *.overlaps\n"
        "Total Matches: 3 across 2 declaring files/containers\n"
        "Containers summary: com.acme.CoreEngine (1), com.acme.RangeUtils (2)\n"
        "Container sites overview:\n"
        " - com.acme.CoreEngine: lookup:40 [Interval.overlaps]\n"
        " - com.acme.RangeUtils: checkOverlap:90, next (via condensedIterator):62 [Interval.overlaps]\n"
    )
    hops = ConditionBAgent._extract_followup_caller_targets(
        [overview_block],
        classes_to_query=["com.acme.CoreEngine"],
        max_targets=4,
    )
    assert ("com.acme.RangeUtils", "condensedIterator") in hops
    assert ("com.acme.RangeUtils", "checkOverlap") in hops
    assert all(m != "next" for _, m in hops)

    intraclass_block = (
        "=== INVOCATION SITE FACT ===\n"
        "Target Method: com.acme.RangeUtils.condensedIterator\n"
        "Total Matches: 1 across 1 declaring files/containers\n"
        "Containers summary: com.acme.RangeUtils (1)\n"
        "Container sites overview:\n"
        " - com.acme.RangeUtils: condenseAll:42 [RangeUtils.condensedIterator]\n"
    )
    wrappers = ConditionBAgent._extract_intraclass_wrappers(
        [intraclass_block],
        outer_cls="com.acme.RangeUtils",
        helper_meth="condensedIterator",
    )
    assert wrappers == [("com.acme.RangeUtils", "condenseAll")]


def test_condition_b_deprioritizes_trivial_accessors(tmp_path: Path):
    repo_dir = tmp_path / "src_repo"
    pkg_dir = repo_dir / "src" / "main" / "java" / "com" / "acme"
    pkg_dir.mkdir(parents=True)
    (pkg_dir / "TimelineEngine.java").write_text("package com.acme;\npublic class TimelineEngine {}\n")

    task = Task(
        instance_id="acme__widget-303",
        repo="acme/widget",
        base_commit="deadbeef",
        problem_statement=(
            "Bug in `TimelineEngine.lookup`: `x.getInterval()` paired with `getInterval()` calls, "
            "and `a.overlaps(b)` is false; check other places using `overlaps`."
        ),
        patch="",
        test_patch="",
    )
    repo_ctx = RepoContext(repo_path=repo_dir, task_id=task.instance_id, base_commit=task.base_commit)
    agent = ConditionBAgent()
    _, methods, _ = agent._identify_target_elements(task, repo_ctx)
    assert "overlaps" in methods
    assert "getInterval" not in methods[:methods.index("overlaps")]


def test_condition_b_prioritizes_repo_local_handlers_and_annotations(tmp_path: Path):
    repo_dir = tmp_path / "src_repo"
    pkg_dir = repo_dir / "src" / "main" / "java" / "com" / "acme" / "handlers"
    pkg_dir.mkdir(parents=True)
    (pkg_dir / "HandleSnap.java").write_text("package com.acme.handlers;\npublic class HandleSnap {}\n")

    task = Task(
        instance_id="acme__widget-404",
        repo="acme/widget",
        base_commit="deadbeef",
        problem_statement=(
            "@snap fails inside lambda when using com.acme.snap:\n"
            "val x = javax.crypto.Cipher.getInstance(\"AES\");\n"
            "val k = java.security.KeyStore.getInstance(\"JKS\");\n"
        ),
        patch="",
        test_patch="",
    )
    repo_ctx = RepoContext(repo_path=repo_dir, task_id=task.instance_id, base_commit=task.base_commit)
    agent = ConditionBAgent()
    candidates, _, _ = agent._identify_target_elements(task, repo_ctx)
    assert candidates[0] == "com.acme.handlers.HandleSnap"


def test_sootup_multifile_grouping_and_filters_on_synthetic_java(tmp_path: Path):
    engine_dir = PROJECT_ROOT / "sootup_engine"
    src_dir = tmp_path / "src"
    cls_dir = tmp_path / "classes"
    pkg_dir = src_dir / "com" / "acme"
    pkg_dir.mkdir(parents=True)
    cls_dir.mkdir(parents=True)

    (pkg_dir / "DataSink.java").write_text(
        "package com.acme;\n"
        "public class DataSink {\n"
        "  public void emit(Number n) {}\n"
        "  public void emit(String s) {}\n"
        "}\n"
    )
    (pkg_dir / "BaseHandler.java").write_text(
        "package com.acme;\n"
        "public abstract class BaseHandler {\n"
        "  public abstract void process(DataSink sink, Number n);\n"
        "}\n"
    )
    (pkg_dir / "AlphaRegistry.java").write_text(
        "package com.acme;\n"
        "public class AlphaRegistry {\n"
        "  public static void noiseCalls(DataSink sink) {\n"
        "    for (int i = 0; i < 1; i++) {\n"
        "      sink.emit(\"a\"); sink.emit(\"b\"); sink.emit(\"c\"); sink.emit(\"d\");\n"
        "      sink.emit(\"e\"); sink.emit(\"f\"); sink.emit(\"g\"); sink.emit(\"h\");\n"
        "      sink.emit(\"i\"); sink.emit(\"j\"); sink.emit(\"k\"); sink.emit(\"l\");\n"
        "      sink.emit(\"m\"); sink.emit(\"n\"); sink.emit(\"o\"); sink.emit(\"p\");\n"
        "      sink.emit(\"q\"); sink.emit(\"r\"); sink.emit(\"s\"); sink.emit(\"t\");\n"
        "      sink.emit(\"u\");\n"
        "    }\n"
        "  }\n"
        "  public static BaseHandler makeAlpha() {\n"
        "    return new BaseHandler() {\n"
        "      @Override public void process(DataSink sink, Number n) { sink.emit(n); }\n"
        "    };\n"
        "  }\n"
        "}\n"
    )
    (pkg_dir / "BetaService.java").write_text(
        "package com.acme;\n"
        "public class BetaService {\n"
        "  public static void dispatch(BaseHandler h, DataSink sink, Number n) { h.process(sink, n); }\n"
        "  public static BaseHandler makeBeta() {\n"
        "    return new BaseHandler() {\n"
        "      @Override public void process(DataSink sink, Number n) { sink.emit(n); }\n"
        "    };\n"
        "  }\n"
        "}\n"
    )

    runner = SootUpContainerRunner(engine_dir)
    runner.ensure_ready()
    subprocess.run(
        [
            "docker",
            "run",
            "--rm",
            "-v",
            f"{tmp_path}:/work",
            runner.docker_image,
            "sh",
            "-c",
            "javac -g -d /work/classes /work/src/com/acme/*.java",
        ],
        check=True,
        capture_output=True,
        text=True,
    )

    with McpClient(sootup_engine_dir=engine_dir, default_target_dir=cls_dir, cache_dir=cls_dir) as client:
        # 1. Hierarchy with target_method highlights subclasses in BOTH AlphaRegistry and BetaService
        hier = client.call_tool(
            "sootup_hierarchy",
            {"target_class": "com.acme.BaseHandler", "target_method": "process"},
        )
        assert "com.acme.AlphaRegistry" in hier
        assert "com.acme.BetaService" in hier
        assert "[declares process]" in hier
        assert "instantiated in method: makeBeta" in hier

        # 2. Container-grouped find_invocations prevents AlphaRegistry's 21 String calls from hiding BetaService
        all_emit = client.call_tool(
            "sootup_find_invocations",
            {"target_class": "com.acme.DataSink", "target_method": "emit"},
        )
        assert "Containers summary:" in all_emit
        assert "Container sites overview:" in all_emit
        assert "com.acme.AlphaRegistry" in all_emit
        assert "com.acme.BetaService" in all_emit

        # 3. signature_filter isolates ONLY emit(java.lang.Number) calls across both files
        num_emit = client.call_tool(
            "sootup_find_invocations",
            {
                "target_class": "com.acme.DataSink",
                "target_method": "emit",
                "signature_filter": "java.lang.Number",
            },
        )
        assert "Total Matches: 2 across 2 declaring files/containers" in num_emit
        assert "com.acme.AlphaRegistry$1" in num_emit
        assert "com.acme.BetaService$1" in num_emit
        assert "process (via makeAlpha)" in num_emit
        assert "process (via makeBeta)" in num_emit

        # 4. scope_class includes inner classes ($1) of BetaService
        scoped = client.call_tool(
            "sootup_find_invocations",
            {
                "target_class": "com.acme.DataSink",
                "target_method": "emit",
                "scope_class": "com.acme.BetaService",
            },
        )
        assert "com.acme.BetaService$1" in scoped

        # 5. Simple class names work seamlessly across SootUp MCP tools (without FQCN or target_dir)
        simple_h = client.call_tool("sootup_hierarchy", {"target_class": "BaseHandler"})
        assert "com.acme.AlphaRegistry" in simple_h
        simple_inv = client.call_tool(
            "sootup_find_invocations",
            {"target_class": "DataSink", "target_method": "emit", "signature_filter": "java.lang.Number"},
        )
        assert "Total Matches: 2 across 2 declaring files/containers" in simple_inv

        # 6. Outer container inspect_method with include_inner=True (or automatic fallback) disassembles AlphaRegistry$1.process
        batch_insp = client.call_tool(
            "sootup_inspect_method",
            {"target_class": "AlphaRegistry", "target_method": "process", "include_inner": True},
        )
        assert "=== METHOD INSPECTION FACT ===" in batch_insp
        assert "com.acme.AlphaRegistry$1" in batch_insp
        assert "void emit(java.lang.Number)" in batch_insp

        # 7. Supertype annotation & polymorphic caller discovery on overriding subclass
        sub_hier = client.call_tool("sootup_hierarchy", {"target_class": "AlphaRegistry$1", "target_method": "process"})
        assert "com.acme.BaseHandler [declares process]" in sub_hier
        poly_inv = client.call_tool("sootup_find_invocations", {"target_class": "AlphaRegistry$1", "target_method": "process"})
        assert "com.acme.BetaService" in poly_inv
        assert "dispatch:" in poly_inv
