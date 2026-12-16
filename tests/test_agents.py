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

if __name__ == "__main__":
    test_json_extraction()
    test_condition_a_mock()
    test_condition_c_tool_loop_mock()
    print("\nAll Agent tests passed successfully!")
