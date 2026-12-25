import sys
from pathlib import Path
from unittest.mock import MagicMock

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from llm_augmentation.benchmark import TaskLoader, RepoManager
from llm_augmentation.agents import (
    BaseAgent,
    LocalizationResult,
    LLMResponse,
    ToolCall,
    ConditionAAgent,
    ConditionBAgent,
    ConditionCAgent
)

def test_json_extraction():
    sample_text = """Here is my reasoning:
The bug is caused by TypeAdapters.

```json
{
  "localized_files": ["com/google/gson/Gson.java", "com/google/gson/TypeAdapters.java"],
  "localized_classes": ["com.google.gson.Gson"],
  "localized_methods": ["com.google.gson.Gson.doubleAdapter"],
  "localized_lines": {
    "com/google/gson/Gson.java": [398, 400]
  },
  "root_cause_explanation": "Numeric conversion omitted"
}
```
Done.
"""
    parsed = BaseAgent.extract_json_diagnosis(sample_text)
    assert len(parsed["localized_files"]) == 2
    assert "com.google.gson.Gson" in parsed["localized_classes"]
    assert "com.google.gson.Gson.doubleAdapter" in parsed["localized_methods"]
    assert parsed["localized_lines"]["com/google/gson/Gson.java"] == [398, 400]
    print("test_json_extraction passed!")

def test_condition_a_mock():
    loader = TaskLoader()
    task = loader.get_task("google__gson-2158")
    repo_manager = RepoManager()
    repo_context = repo_manager.prepare_repo_for_task(task, compile_if_needed=False)

    mock_gateway = MagicMock()
    mock_gateway.chat_completion.return_value = LLMResponse(
        content="""```json
{
  "localized_files": ["com/google/gson/internal/bind/TypeAdapters.java"],
  "localized_classes": ["com.google.gson.internal.bind.TypeAdapters"],
  "localized_methods": ["TypeAdapters.write"],
  "localized_lines": {"TypeAdapters.java": [195]},
  "root_cause_explanation": "Primitive adapter misses cast"
}
```""",
        usage={"prompt_tokens": 100, "completion_tokens": 50, "total_tokens": 150}
    )

    agent = ConditionAAgent(model="gpt-oss-120b", gateway=mock_gateway)
    res = agent.run(task, repo_context)

    assert res.condition == "A"
    assert res.task_id == "google__gson-2158"
    assert "com/google/gson/internal/bind/TypeAdapters.java" in res.predicted_files
    print("test_condition_a_mock passed!")

def test_condition_c_tool_loop_mock():
    loader = TaskLoader()
    task = loader.get_task("google__gson-2158")
    repo_manager = RepoManager()
    repo_context = repo_manager.prepare_repo_for_task(task, compile_if_needed=False)

    # Mock gateway: Turn 1 requests tool call, Turn 2 gives final JSON
    mock_gateway = MagicMock()
    mock_gateway.chat_completion.side_effect = [
        LLMResponse(
            content="I will check the hierarchy of TypeAdapter.",
            tool_calls=[
                ToolCall(
                    id="call_1",
                    name="sootup_hierarchy",
                    arguments={"target_class": "com.google.gson.TypeAdapter"}
                )
            ],
            usage={"prompt_tokens": 50, "completion_tokens": 20, "total_tokens": 70}
        ),
        LLMResponse(
            content="""Based on the hierarchy showing Gson$1 and Gson$2, I have localized the bug.
```json
{
  "localized_files": ["com/google/gson/Gson.java", "com/google/gson/TypeAdapters.java"],
  "localized_classes": ["com.google.gson.Gson", "com.google.gson.internal.bind.TypeAdapters"],
  "localized_methods": ["com.google.gson.Gson.doubleAdapter"],
  "localized_lines": {"com/google/gson/Gson.java": [398]},
  "root_cause_explanation": "Overriding adapters in Gson.java miss narrowing conversion"
}
```""",
            usage={"prompt_tokens": 120, "completion_tokens": 60, "total_tokens": 180}
        )
    ]

    agent = ConditionCAgent(model="gpt-oss-120b", gateway=mock_gateway)
    res = agent.run(task, repo_context)

    assert res.condition == "C"
    assert res.tool_calls_count == 1
    assert res.tool_calls_trace[0]["tool"] == "sootup_hierarchy"
    assert "com/google/gson/Gson.java" in res.predicted_files
    assert "com/google/gson/TypeAdapters.java" in res.predicted_files
    print("test_condition_c_tool_loop_mock passed!")

def test_condition_c_smart_reflection_gates(monkeypatch):
    from unittest.mock import patch

    loader = TaskLoader()
    task = loader.get_task("google__gson-2158")
    repo_manager = RepoManager()
    repo_context = repo_manager.prepare_repo_for_task(task, compile_if_needed=False)

    class DummyMcp:
        def __init__(self, *args, **kwargs):
            pass
        def __enter__(self):
            return self
        def __exit__(self, *args):
            pass
        def call_tool(self, tool_name, arguments):
            if tool_name == "sootup_hierarchy":
                return "=== CLASS HIERARCHY FACT ===\nTarget: Foo\n"
            if arguments.get("target_method") == "emit_three":
                return (
                    "=== INVOCATION SITE FACT ===\n"
                    "Total Matches: 4 across 3 declaring files/containers\n"
                    "Containers summary: com.acme.Foo (1), com.acme.Spurious (1), com.acme.Baz (2)\n"
                    "Container sites overview:\n"
                    " - com.acme.Foo: write:10\n"
                    " - com.acme.Spurious: write:20\n"
                    " - com.acme.Baz: write:30\n"
                    "\nMatch Found:\n - Invokes: <com.acme.DataSink: void emit_three()>\n"
                )
            return (
                "=== INVOCATION SITE FACT ===\n"
                "Total Matches: 3 across 2 declaring files/containers\n"
                "Containers summary: com.acme.Foo (1), com.acme.Bar (2)\n"
            )

    with patch("llm_augmentation.agents.condition_c_agent.McpClient", DummyMcp):
        # Case 1: Only sootup_hierarchy ran before single-file stop -> Gate 2 fires once
        gw1 = MagicMock()
        gw1.chat_completion.side_effect = [
            LLMResponse(
                tool_calls=[ToolCall(id="c1", name="sootup_hierarchy", arguments={"target_class": "Foo"})],
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
            LLMResponse(
                content='```json\n{"localized_files":["src/Foo.java"],"localized_classes":[],"localized_methods":[],"localized_lines":{},"root_cause_explanation":"x"}\n```',
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
            LLMResponse(
                tool_calls=[ToolCall(id="c2", name="sootup_find_invocations", arguments={"target_class": "*", "target_method": "bar"})],
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
            LLMResponse(
                content='```json\n{"localized_files":["src/Foo.java","src/Bar.java"],"localized_classes":[],"localized_methods":[],"localized_lines":{},"root_cause_explanation":"y"}\n```',
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
        ]
        res1 = ConditionCAgent(model="gpt-oss-120b", gateway=gw1).run(task, repo_context)
        assert gw1.chat_completion.call_count == 4
        assert len(res1.predicted_files) == 2
        assert "target_dir" not in res1.tool_calls_trace[0]["arguments"]
        assert "Compiled Bytecode Directory:" not in res1.initial_user_prompt

        # Case 2: Model already checked surfaced companion container Bar -> no spurious extra loop
        gw2 = MagicMock()
        gw2.chat_completion.side_effect = [
            LLMResponse(
                tool_calls=[
                    ToolCall(id="c1", name="sootup_hierarchy", arguments={"target_class": "Foo"}),
                    ToolCall(id="c2", name="sootup_find_invocations", arguments={"target_class": "com.acme.Foo", "target_method": "parse"}),
                    ToolCall(id="c3", name="sootup_inspect_method", arguments={"target_class": "com.acme.Bar", "target_method": "handle"}),
                ],
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
            LLMResponse(
                content='```json\n{"localized_files":["src/Foo.java"],"localized_classes":[],"localized_methods":[],"localized_lines":{},"root_cause_explanation":"single file verified"}\n```',
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
        ]
        res2 = ConditionCAgent(model="gpt-oss-120b", gateway=gw2).run(task, repo_context)
        assert gw2.chat_completion.call_count == 2
        assert res2.predicted_files == ["src/Foo.java"]

        # Case 3: Model ran sootup_find_invocations (surfacing Bar) + looped Foo$1/Foo$2,
        # never inspected Bar, and predicted Foo alone -> Gate 2 names Bar once and recovers 2 files.
        gw3 = MagicMock()
        gw3.chat_completion.side_effect = [
            LLMResponse(
                tool_calls=[
                    ToolCall(id="c1", name="sootup_find_invocations", arguments={"target_class": "DataSink", "target_method": "emit", "signature_filter": "java.lang.Number"}),
                    ToolCall(id="c2", name="sootup_inspect_method", arguments={"target_class": "com.acme.Foo$1", "target_method": "write"}),
                    ToolCall(id="c3", name="sootup_inspect_method", arguments={"target_class": "com.acme.Foo$2", "target_method": "write"}),
                ],
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
            LLMResponse(
                content='```json\n{"localized_files":["src/Foo.java"],"localized_classes":[],"localized_methods":[],"localized_lines":{},"root_cause_explanation":"only Foo"}\n```',
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
            LLMResponse(
                tool_calls=[
                    ToolCall(id="c4", name="sootup_inspect_method", arguments={"target_class": "com.acme.Bar", "target_method": "write"}),
                ],
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
            LLMResponse(
                content='```json\n{"localized_files":["src/Foo.java","src/Bar.java"],"localized_classes":[],"localized_methods":[],"localized_lines":{},"root_cause_explanation":"both Foo and Bar affected"}\n```',
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
        ]
        res3 = ConditionCAgent(model="gpt-oss-120b", gateway=gw3).run(task, repo_context)
        assert gw3.chat_completion.call_count == 4
        assert res3.predicted_files == ["src/Foo.java", "src/Bar.java"]
        third_call_messages = gw3.chat_completion.call_args_list[2].kwargs["messages"]
        assert any("include_inner=true" in (m.get("content") or "") for m in third_call_messages if m.get("role") == "tool")
        assert any("Bar" in (m.get("content") or "") and "signature_filter" in (m.get("content") or "") for m in third_call_messages if m.get("role") == "user")

        # Case 4: Model checked 2 of 3 surfaced containers (Foo + Spurious) and skipped Baz -> Gate 2 names Baz once
        gw4 = MagicMock()
        gw4.chat_completion.side_effect = [
            LLMResponse(
                tool_calls=[
                    ToolCall(id="c1", name="sootup_find_invocations", arguments={"target_class": "DataSink", "target_method": "emit_three"}),
                    ToolCall(id="c2", name="sootup_inspect_method", arguments={"target_class": "com.acme.Spurious", "target_method": "write"}),
                ],
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
            LLMResponse(
                content='```json\n{"localized_files":["src/Foo.java","src/Spurious.java"],"localized_classes":[],"localized_methods":[],"localized_lines":{},"root_cause_explanation":"partial"}\n```',
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
            LLMResponse(
                tool_calls=[
                    ToolCall(id="c3", name="sootup_inspect_method", arguments={"target_class": "com.acme.Baz", "target_method": "write"}),
                ],
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
            LLMResponse(
                content='```json\n{"localized_files":["src/Foo.java","src/Baz.java"],"localized_classes":[],"localized_methods":[],"localized_lines":{},"root_cause_explanation":"exact pair"}\n```',
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
        ]
        res4 = ConditionCAgent(model="gpt-oss-120b", gateway=gw4).run(task, repo_context)
        assert gw4.chat_completion.call_count == 4
        assert res4.predicted_files == ["src/Foo.java", "src/Baz.java"]
        third_gw4_msgs = gw4.chat_completion.call_args_list[2].kwargs["messages"]
        assert any("Baz" in (m.get("content") or "") and "Invokes" not in (m.get("content") or "") for m in third_gw4_msgs if m.get("role") == "user")

        # Case 5: Two-stage cascade (hierarchy -> Gate 2A forces find_invocations -> model dismisses Bar unread -> Gate 2B forces reading Bar)
        gw5 = MagicMock()
        gw5.chat_completion.side_effect = [
            LLMResponse(
                tool_calls=[ToolCall(id="c1", name="sootup_hierarchy", arguments={"target_class": "Foo"})],
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
            LLMResponse(
                content='```json\n{"localized_files":["src/Foo.java"],"localized_classes":[],"localized_methods":[],"localized_lines":{},"root_cause_explanation":"only Foo"}\n```',
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
            LLMResponse(
                tool_calls=[ToolCall(id="c2", name="sootup_find_invocations", arguments={"target_class": "DataSink", "target_method": "emit"})],
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
            LLMResponse(
                content='```json\n{"localized_files":["src/Foo.java"],"localized_classes":[],"localized_methods":[],"localized_lines":{},"root_cause_explanation":"Bar might be fine without reading it"}\n```',
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
            LLMResponse(
                tool_calls=[ToolCall(id="c3", name="sootup_inspect_method", arguments={"target_class": "com.acme.Bar", "target_method": "write"})],
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
            LLMResponse(
                content='```json\n{"localized_files":["src/Foo.java","src/Bar.java"],"localized_classes":[],"localized_methods":[],"localized_lines":{},"root_cause_explanation":"Bar also faulty after inspection"}\n```',
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
        ]
        res5 = ConditionCAgent(model="gpt-oss-120b", gateway=gw5).run(task, repo_context)
        assert gw5.chat_completion.call_count == 6
        assert res5.predicted_files == ["src/Foo.java", "src/Bar.java"]
        fifth_gw5_msgs = gw5.chat_completion.call_args_list[4].kwargs["messages"]
        assert any("Bar" in (m.get("content") or "") for m in fifth_gw5_msgs if m.get("role") == "user")


def test_token_budget_and_early_sootup_nudge():
    from unittest.mock import patch

    loader = TaskLoader()
    task = loader.get_task("google__gson-2158")
    repo_context = RepoManager().prepare_repo_for_task(task, compile_if_needed=False)

    # Condition A stops tool calls and synthesizes once token_budget is reached
    gw_a = MagicMock()
    gw_a.chat_completion.side_effect = [
        LLMResponse(
            tool_calls=[ToolCall(id="t1", name="find_files", arguments={"file_pattern": "*.java"})],
            usage={"prompt_tokens": 60, "completion_tokens": 50, "total_tokens": 110},
        ),
        LLMResponse(
            content='```json\n{"localized_files":["src/Foo.java"],"localized_classes":[],"localized_methods":[],"localized_lines":{},"root_cause_explanation":"budget hit"}\n```',
            usage={"prompt_tokens": 20, "completion_tokens": 10, "total_tokens": 30},
        ),
    ]
    res_a = ConditionAAgent(model="gpt-oss-120b", gateway=gw_a, max_iterations=10, token_budget=100).run(task, repo_context)
    assert gw_a.chat_completion.call_count == 2
    assert res_a.predicted_files == ["src/Foo.java"]

    # Condition C emits neutral early SootUp nudge after >=3 turns and >=4 source calls
    class DummyMcp:
        def __init__(self, *args, **kwargs):
            pass
        def __enter__(self):
            return self
        def __exit__(self, *args):
            pass
        def call_tool(self, tool_name, arguments):
            if tool_name == "sootup_find_invocations" and arguments.get("target_method") == "emit_three":
                return (
                    "=== INVOCATION SITE FACT ===\n"
                    "Total Matches: 3 across 2 declaring files/containers\n"
                    "Containers summary: com.acme.Foo (1), com.acme.Baz (2)\n"
                )
            return "=== CLASS HIERARCHY FACT ===\nTarget: Foo\n"

    with patch("llm_augmentation.agents.condition_c_agent.McpClient", DummyMcp):
        gw_c = MagicMock()
        gw_c.chat_completion.side_effect = [
            LLMResponse(
                tool_calls=[
                    ToolCall(id="s1", name="find_files", arguments={"file_pattern": "*A*.java"}),
                    ToolCall(id="s2", name="find_files", arguments={"file_pattern": "*B*.java"}),
                ],
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
            LLMResponse(
                tool_calls=[ToolCall(id="s3", name="find_files", arguments={"file_pattern": "*C*.java"})],
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
            LLMResponse(
                tool_calls=[ToolCall(id="s4", name="find_files", arguments={"file_pattern": "*D*.java"})],
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
            LLMResponse(
                tool_calls=[ToolCall(id="m1", name="sootup_hierarchy", arguments={"target_class": "Foo"})],
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
            LLMResponse(
                content='```json\n{"localized_files":["src/Foo.java","src/Bar.java"],"localized_classes":[],"localized_methods":[],"localized_lines":{},"root_cause_explanation":"ok"}\n```',
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
        ]
        res_c = ConditionCAgent(model="gpt-oss-120b", gateway=gw_c, max_iterations=10, token_budget=10000).run(task, repo_context)
        assert res_c.tool_calls_count == 5
        fourth_call_kwargs = gw_c.chat_completion.call_args_list[3].kwargs
        assert [t["name"] for t in fourth_call_kwargs["tools"]] == [
            "sootup_hierarchy",
            "sootup_find_allocations",
            "sootup_find_invocations",
            "sootup_callgraph",
        ]
        assert any("only cross-file sootup tools are enabled" in (m.get("content") or "").lower() for m in fourth_call_kwargs["messages"] if m.get("role") == "user")

        # Also verify token_budget does NOT skip cross-file SootUp when 0 cross-file SootUp calls have run yet
        gw_c2 = MagicMock()
        gw_c2.chat_completion.side_effect = [
            LLMResponse(
                tool_calls=[ToolCall(id="s1", name="search_source_file", arguments={"query": "Foo"})],
                usage={"prompt_tokens": 80, "completion_tokens": 40, "total_tokens": 120},
            ),
            LLMResponse(
                tool_calls=[ToolCall(id="m1", name="sootup_hierarchy", arguments={"target_class": "Foo"})],
                usage={"prompt_tokens": 20, "completion_tokens": 10, "total_tokens": 30},
            ),
            LLMResponse(
                content='```json\n{"localized_files":["src/Foo.java"],"localized_classes":[],"localized_methods":[],"localized_lines":{},"root_cause_explanation":"forced sootup ran"}\n```',
                usage={"prompt_tokens": 20, "completion_tokens": 10, "total_tokens": 30},
            ),
        ]
        res_c2 = ConditionCAgent(model="gpt-oss-120b", gateway=gw_c2, max_iterations=10, token_budget=100).run(task, repo_context)
        assert res_c2.tool_calls_count == 2
        assert res_c2.tool_calls_trace[0]["tool"] == "search_source_file"
        assert "search_source_code" in res_c2.tool_calls_trace[0]["result_snippet"]
        assert res_c2.tool_calls_trace[1]["tool"] == "sootup_hierarchy"
        assert [t["name"] for t in gw_c2.chat_completion.call_args_list[1].kwargs["tools"]][0] == "sootup_hierarchy"
        assert len(gw_c2.chat_completion.call_args_list[1].kwargs["tools"]) == 4

        # Verify client-side blocking when gateway ignores restricted tools list and emits search_source_code or sootup_inspect_method
        gw_c3 = MagicMock()
        gw_c3.chat_completion.side_effect = [
            LLMResponse(
                tool_calls=[ToolCall(id="s1", name="search_source_code", arguments={"query": "Foo"})],
                usage={"prompt_tokens": 80, "completion_tokens": 40, "total_tokens": 120},
            ),
            LLMResponse(
                tool_calls=[ToolCall(id="s2", name="sootup_inspect_method", arguments={"target_class": "Foo", "target_method": "bar"})],
                usage={"prompt_tokens": 20, "completion_tokens": 10, "total_tokens": 30},
            ),
            LLMResponse(
                tool_calls=[ToolCall(id="m1", name="sootup_find_invocations", arguments={"target_class": "Foo", "target_method": "bar"})],
                usage={"prompt_tokens": 20, "completion_tokens": 10, "total_tokens": 30},
            ),
            LLMResponse(
                content='```json\n{"localized_files":["src/Foo.java"],"localized_classes":[],"localized_methods":[],"localized_lines":{},"root_cause_explanation":"blocked then complied"}\n```',
                usage={"prompt_tokens": 20, "completion_tokens": 10, "total_tokens": 30},
            ),
        ]
        res_c3 = ConditionCAgent(model="gpt-oss-120b", gateway=gw_c3, max_iterations=10, token_budget=100).run(task, repo_context)
        assert res_c3.tool_calls_count == 3
        assert "BLOCKED:" in res_c3.tool_calls_trace[1]["result_snippet"]
        assert res_c3.tool_calls_trace[2]["tool"] == "sootup_find_invocations"

        # Verify token_budget grants 1 grace turn right after cross-file companion prompt
        gw_c4 = MagicMock()
        gw_c4.chat_completion.side_effect = [
            LLMResponse(
                tool_calls=[ToolCall(id="c1", name="sootup_find_invocations", arguments={"target_class": "DataSink", "target_method": "emit_three"})],
                usage={"prompt_tokens": 60, "completion_tokens": 30, "total_tokens": 90},
            ),
            LLMResponse(
                content='```json\n{"localized_files":["src/Foo.java"],"localized_classes":[],"localized_methods":[],"localized_lines":{},"root_cause_explanation":"missed companions"}\n```',
                usage={"prompt_tokens": 20, "completion_tokens": 10, "total_tokens": 30},
            ),
            LLMResponse(
                tool_calls=[ToolCall(id="c2", name="sootup_inspect_method", arguments={"target_class": "com.acme.Baz", "target_method": "write"})],
                usage={"prompt_tokens": 20, "completion_tokens": 10, "total_tokens": 30},
            ),
            LLMResponse(
                content='```json\n{"localized_files":["src/Foo.java","src/Baz.java"],"localized_classes":[],"localized_methods":[],"localized_lines":{},"root_cause_explanation":"inspected via grace turn"}\n```',
                usage={"prompt_tokens": 20, "completion_tokens": 10, "total_tokens": 30},
            ),
        ]
        res_c4 = ConditionCAgent(model="gpt-oss-120b", gateway=gw_c4, max_iterations=10, token_budget=100).run(task, repo_context)
        assert gw_c4.chat_completion.call_count == 4
        assert res_c4.tool_calls_trace[1]["tool"] == "sootup_inspect_method"
        assert res_c4.predicted_files == ["src/Foo.java", "src/Baz.java"]


def test_condition_c_prioritizes_typed_over_wildcard_companions():
    from unittest.mock import patch

    loader = TaskLoader()
    task = loader.get_task("google__gson-2158")
    repo_context = RepoManager().prepare_repo_for_task(task, compile_if_needed=False)

    class DummyMcp:
        def __init__(self, *args, **kwargs):
            pass
        def __enter__(self):
            return self
        def __exit__(self, *args):
            pass
        def call_tool(self, tool_name, arguments):
            if arguments.get("target_class") == "*":
                return (
                    "=== INVOCATION SITE FACT ===\n"
                    "Total Matches: 6 across 6 declaring files/containers\n"
                    "Containers summary: com.acme.Foo (1), com.acme.Noise1 (1), com.acme.Noise2 (1), "
                    "com.acme.Noise3 (1), com.acme.Noise4 (1), com.acme.Noise5 (1)\n"
                )
            return (
                "=== INVOCATION SITE FACT ===\n"
                "Total Matches: 2 across 2 declaring files/containers\n"
                "Containers summary: com.acme.Foo (1), com.acme.TypedHelper (1)\n"
            )

    with patch("llm_augmentation.agents.condition_c_agent.McpClient", DummyMcp):
        gw = MagicMock()
        gw.chat_completion.side_effect = [
            LLMResponse(
                tool_calls=[
                    ToolCall(id="w1", name="sootup_find_invocations", arguments={"target_class": "*", "target_method": "lookup"}),
                    ToolCall(id="t1", name="sootup_find_invocations", arguments={"target_class": "com.acme.Interval", "target_method": "overlaps"}),
                ],
                usage={"prompt_tokens": 20, "completion_tokens": 10, "total_tokens": 30},
            ),
            LLMResponse(
                content='```json\n{"localized_files":["src/Foo.java"],"localized_classes":[],"localized_methods":[],"localized_lines":{},"root_cause_explanation":"single"}\n```',
                usage={"prompt_tokens": 20, "completion_tokens": 10, "total_tokens": 30},
            ),
            LLMResponse(
                content='```json\n{"localized_files":["src/Foo.java","src/TypedHelper.java"],"localized_classes":[],"localized_methods":[],"localized_lines":{},"root_cause_explanation":"done"}\n```',
                usage={"prompt_tokens": 20, "completion_tokens": 10, "total_tokens": 30},
            ),
        ]
        res = ConditionCAgent(model="gpt-oss-120b", gateway=gw, max_iterations=10, token_budget=10000).run(task, repo_context)
        assert res.predicted_files == ["src/Foo.java", "src/TypedHelper.java"]
        prompt_msgs = [m.get("content", "") for m in gw.chat_completion.call_args_list[2].kwargs["messages"] if m.get("role") == "user"]
        gate_msg = next(m for m in prompt_msgs if "CROSS-FILE VERIFICATION STEP:" in m)
        assert "TypedHelper" in gate_msg
        assert "Noise1" not in gate_msg


def test_llm_gateway_retries_429_with_retry_after():
    from unittest.mock import patch
    from llm_augmentation.agents.llm_gateway import LLMGateway

    gw = LLMGateway(base_url="https://example.invalid/v1", api_key="test-key")
    resp_429 = MagicMock()
    resp_429.status_code = 429
    resp_429.headers = {"Retry-After": "2"}
    resp_ok = MagicMock()
    resp_ok.status_code = 200
    resp_ok.headers = {}
    resp_ok.raise_for_status.return_value = None
    resp_ok.json.return_value = {
        "choices": [{"message": {"content": "ok"}}],
        "usage": {"prompt_tokens": 5, "completion_tokens": 1, "total_tokens": 6},
    }

    with patch("llm_augmentation.agents.llm_gateway.requests.post", side_effect=[resp_429, resp_ok]) as mock_post, \
         patch("llm_augmentation.agents.llm_gateway.time.sleep") as mock_sleep:
        res = gw.chat_completion(messages=[{"role": "user", "content": "hi"}])

    assert res.content == "ok"
    assert res.usage["total_tokens"] == 6
    assert mock_post.call_count == 2
    mock_sleep.assert_called_once_with(2.0)


def test_condition_c_prioritizes_subclass_source_read_over_jimple_only():
    from unittest.mock import patch

    loader = TaskLoader()
    task = loader.get_task("google__gson-2061")
    repo_manager = RepoManager()
    repo_context = repo_manager.prepare_repo_for_task(task, compile_if_needed=False)

    class SubclassMcp:
        def __init__(self, *args, **kwargs):
            pass
        def __enter__(self):
            return self
        def __exit__(self, *args):
            pass
        def call_tool(self, tool_name, arguments):
            if tool_name == "sootup_hierarchy":
                return (
                    "=== CLASS HIERARCHY FACT ===\n"
                    "Target: com.acme.Base\n"
                    "Subclasses:\n"
                    " (Found 1 subclasses across 1 declaring files/containers):\n"
                    " Declaring outer files/classes: com.acme.Sub\n"
                )
            if tool_name == "sootup_find_invocations":
                return (
                    "=== INVOCATION SITE FACT ===\n"
                    "Total Matches: 2 across 2 declaring files/containers\n"
                    "Containers summary: com.acme.CallerA (1), com.acme.CallerB (1)\n"
                )
            return "=== METHOD INSPECTION FACT ===\n[Line 10] goto\n"

    with patch("llm_augmentation.agents.condition_c_agent.McpClient", SubclassMcp):
        gw = MagicMock()
        gw.chat_completion.side_effect = [
            LLMResponse(
                tool_calls=[
                    ToolCall(id="h1", name="sootup_hierarchy", arguments={"target_class": "Base"}),
                    ToolCall(id="i1", name="sootup_find_invocations", arguments={"target_class": "Base", "target_method": "hasNext"}),
                    ToolCall(id="m1", name="sootup_inspect_method", arguments={"target_class": "com.acme.Sub", "target_method": "hasNext"}),
                ],
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
            LLMResponse(
                content='```json\n{"localized_files":["src/Base.java"],"localized_classes":[],"localized_methods":[],"localized_lines":{},"root_cause_explanation":"single"}\n```',
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
            LLMResponse(
                content='```json\n{"localized_files":["src/Base.java","src/Sub.java"],"localized_classes":[],"localized_methods":[],"localized_lines":{},"root_cause_explanation":"both"}\n```',
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
            LLMResponse(
                content='```json\n{"localized_files":["src/Base.java","src/Sub.java"],"localized_classes":[],"localized_methods":[],"localized_lines":{},"root_cause_explanation":"callers clean, both Base and Sub faulty"}\n```',
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
        ]
        res = ConditionCAgent(model="gpt-oss-120b", gateway=gw, max_iterations=10).run(task, repo_context)

    assert res.predicted_files == ["src/Base.java", "src/Sub.java"]
    prompt_msgs = [m.get("content", "") for m in gw.chat_completion.call_args_list[2].kwargs["messages"] if m.get("role") == "user"]
    gate_msg = next(m for m in prompt_msgs if "SUBCLASS PRIORITY" in m)
    assert "Sub" in gate_msg
    assert "read_source_file" in gate_msg
    assert "CallerA" not in gate_msg


def test_condition_c_dead_end_hierarchy_prompts_followup_even_multifile():
    from unittest.mock import patch

    loader = TaskLoader()
    task = loader.get_task("projectlombok__lombok-3571")
    repo_manager = RepoManager()
    repo_context = repo_manager.prepare_repo_for_task(task, compile_if_needed=False)

    class DeadEndMcp:
        def __init__(self, *args, **kwargs):
            pass
        def __enter__(self):
            return self
        def __exit__(self, *args):
            pass
        def call_tool(self, tool_name, arguments):
            if tool_name == "sootup_hierarchy":
                return (
                    "=== CLASS HIERARCHY FACT ===\n"
                    "Target: com.acme.Handler\n\n"
                    "Subclasses:\n (None)\n"
                )
            return (
                "=== INVOCATION SITE FACT ===\n"
                "Total Matches: 2 across 1 declaring files/containers\n"
                "Containers summary: com.acme.Util (2)\n"
            )

    with patch("llm_augmentation.agents.condition_c_agent.McpClient", DeadEndMcp):
        gw = MagicMock()
        gw.chat_completion.side_effect = [
            LLMResponse(
                tool_calls=[ToolCall(id="h1", name="sootup_hierarchy", arguments={"target_class": "Handler"})],
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
            LLMResponse(
                content='```json\n{"localized_files":["src/HandlerA.java","src/HandlerB.java"],"localized_classes":[],"localized_methods":[],"localized_lines":{},"root_cause_explanation":"two files"}\n```',
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
            LLMResponse(
                tool_calls=[ToolCall(id="i1", name="sootup_find_invocations", arguments={"target_class": "Util", "target_method": "helper"})],
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
            LLMResponse(
                content='```json\n{"localized_files":["src/Util.java"],"localized_classes":[],"localized_methods":[],"localized_lines":{},"root_cause_explanation":"util root cause"}\n```',
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
        ]
        res = ConditionCAgent(model="gpt-oss-120b", gateway=gw, max_iterations=10).run(task, repo_context)

    assert res.predicted_files == ["src/Util.java"]
    # Analysis tip appended to dead-end hierarchy result
    turn2_tool_msgs = [m.get("content", "") for m in gw.chat_completion.call_args_list[1].kwargs["messages"] if m.get("role") == "tool"]
    assert any("no subclasses/implementers" in m for m in turn2_tool_msgs)
    # Dead-end follow-up prompt fired even though initial diagnosis had 2 files
    turn3_user_msgs = [m.get("content", "") for m in gw.chat_completion.call_args_list[2].kwargs["messages"] if m.get("role") == "user"]
    assert any("sootup_find_invocations" in m and "no subclasses/implementers" in m for m in turn3_user_msgs)


def test_condition_c_normalizes_sootup_prefix_typos():
    from unittest.mock import patch

    loader = TaskLoader()
    task = loader.get_task("projectlombok__lombok-3486")
    repo_manager = RepoManager()
    repo_context = repo_manager.prepare_repo_for_task(task, compile_if_needed=False)

    called_tools = []

    class TypoMcp:
        def __init__(self, *args, **kwargs):
            pass
        def __enter__(self):
            return self
        def __exit__(self, *args):
            pass
        def call_tool(self, tool_name, arguments):
            called_tools.append(tool_name)
            return "=== INVOCATION SITE FACT ===\nTotal Matches: 2 across 2 declaring files/containers\nContainers summary: com.acme.A (1), com.acme.B (1)\n"

    with patch("llm_augmentation.agents.condition_c_agent.McpClient", TypoMcp):
        gw = MagicMock()
        gw.chat_completion.side_effect = [
            LLMResponse(
                tool_calls=[
                    ToolCall(id="t1", name="soootup_hierarchy", arguments={"target_class": "A"}),
                    ToolCall(id="t2", name="soothup_find_invocations", arguments={"target_class": "A", "target_method": "m"}),
                    ToolCall(id="t3", name="soot_up_inspect_method", arguments={"target_class": "A", "target_method": "m"}),
                ],
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
            LLMResponse(
                content='```json\n{"localized_files":["src/A.java","src/B.java"],"localized_classes":[],"localized_methods":[],"localized_lines":{},"root_cause_explanation":"ok"}\n```',
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
        ]
        res = ConditionCAgent(model="gpt-oss-120b", gateway=gw, max_iterations=10).run(task, repo_context)

    assert called_tools == ["sootup_hierarchy", "sootup_find_invocations", "sootup_inspect_method"]
    assert res.predicted_files == ["src/A.java", "src/B.java"]


def test_condition_c_unlocks_tools_and_verifies_unread_localized_file(tmp_path: Path):
    from unittest.mock import patch
    from llm_augmentation.benchmark.repo_manager import RepoContext

    loader = TaskLoader()
    task = loader.get_task("google__gson-2158")
    repo_dir = tmp_path / "repo"
    (repo_dir / "src" / "a").mkdir(parents=True)
    (repo_dir / "src" / "b").mkdir(parents=True)
    (repo_dir / "src" / "a" / "Foo.java").write_text("class Foo {}\n")
    (repo_dir / "src" / "b" / "Foo.java").write_text("class Foo {}\n")
    repo_context = RepoContext(repo_path=repo_dir, task_id=task.instance_id, base_commit=task.base_commit)

    class UnlockMcp:
        def __init__(self, *args, **kwargs):
            pass
        def __enter__(self):
            return self
        def __exit__(self, *args):
            pass
        def call_tool(self, tool_name, arguments):
            return "=== INVOCATION SITE FACT ===\nTotal Matches: 1 across 1 declaring files/containers\nContainers summary: a.Foo (1)\n"

    with patch("llm_augmentation.agents.condition_c_agent.McpClient", UnlockMcp):
        gw = MagicMock()
        gw.chat_completion.side_effect = [
            LLMResponse(
                tool_calls=[
                    ToolCall(id="r1", name="read_source_file", arguments={"file_path": "src/a/Foo.java", "start_line": 1, "end_line": 10}),
                    ToolCall(id="s1", name="find_files", arguments={"file_pattern": "*1*"}),
                    ToolCall(id="s2", name="find_files", arguments={"file_pattern": "*2*"}),
                    ToolCall(id="s3", name="find_files", arguments={"file_pattern": "*3*"}),
                ],
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
            LLMResponse(
                tool_calls=[ToolCall(id="s4", name="search_source_code", arguments={"query": "x"})],
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
            LLMResponse(
                tool_calls=[ToolCall(id="s5", name="search_source_code", arguments={"query": "y"})],
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
            # Turn 4: forced cross-file SootUp turn succeeds -> must append [Tools unlocked: ...]
            LLMResponse(
                tool_calls=[ToolCall(id="m1", name="sootup_find_invocations", arguments={"target_class": "Foo", "target_method": "bar"})],
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
            # Turn 5: model lists src/b/Foo.java without reading it -> must trigger SOURCE VERIFICATION STEP
            LLMResponse(
                content='```json\n{"localized_files":["src/a/Foo.java","src/b/Foo.java"],"localized_classes":[],"localized_methods":[],"localized_lines":{},"root_cause_explanation":"guessed b"}\n```',
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
            # Turn 6: model reads src/b/Foo.java then finalizes
            LLMResponse(
                tool_calls=[ToolCall(id="r2", name="read_source_file", arguments={"file_path": "src/b/Foo.java", "start_line": 1, "end_line": 10})],
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
            LLMResponse(
                content='```json\n{"localized_files":["src/a/Foo.java","src/b/Foo.java"],"localized_classes":[],"localized_methods":[],"localized_lines":{},"root_cause_explanation":"verified both"}\n```',
                usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            ),
        ]
        res = ConditionCAgent(model="gpt-oss-120b", gateway=gw, max_iterations=10, token_budget=10000).run(task, repo_context)

    assert res.predicted_files == ["src/a/Foo.java", "src/b/Foo.java"]
    turn5_tool_msgs = [m.get("content", "") for m in gw.chat_completion.call_args_list[4].kwargs["messages"] if m.get("role") == "tool"]
    assert any("[Tools unlocked:" in m for m in turn5_tool_msgs)
    turn6_user_msgs = [m.get("content", "") for m in gw.chat_completion.call_args_list[5].kwargs["messages"] if m.get("role") == "user"]
    assert any("SOURCE VERIFICATION STEP:" in m and "src/b/Foo.java" in m for m in turn6_user_msgs)


if __name__ == "__main__":
    test_json_extraction()
    test_condition_a_mock()
    test_condition_c_tool_loop_mock()
    print("\nAll Agent tests passed successfully!")
