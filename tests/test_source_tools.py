import pytest
from pathlib import Path
from llm_augmentation.tools.source_tools import SOURCE_TOOLS, SourceToolsExecutor
from llm_augmentation.agents import ConditionAAgent, ConditionBAgent, ConditionCAgent

def test_source_tools_schema():
    assert len(SOURCE_TOOLS) == 4
    tool_names = [t["name"] for t in SOURCE_TOOLS]
    assert "search_source_code" in tool_names
    assert "read_source_file" in tool_names
    assert "find_files" in tool_names
    assert "list_directory" in tool_names

def test_search_source_code_execution():
    repo_path = Path("/Volumes/BrainStorm/Github/SootUp-Store/swebench-java-evaluation/workspace/gson")
    if not repo_path.exists():
        pytest.skip("Gson repository not available on host")

    result = SourceToolsExecutor.execute(
        "search_source_code",
        {"query": "class TypeAdapter", "max_results": 5},
        repo_path
    )
    assert "=== Search Results for 'class TypeAdapter'" in result
    assert "TypeAdapter.java" in result

def test_read_source_file_execution():
    repo_path = Path("/Volumes/BrainStorm/Github/SootUp-Store/swebench-java-evaluation/workspace/gson")
    if not repo_path.exists():
        pytest.skip("Gson repository not available on host")

    result = SourceToolsExecutor.execute(
        "read_source_file",
        {"file_path": "TypeAdapter.java", "start_line": 1, "end_line": 20},
        repo_path
    )
    assert "=== File: " in result
    assert "TypeAdapter.java" in result
    assert "   1 | " in result

def test_find_files_execution():
    repo_path = Path("/Volumes/BrainStorm/Github/SootUp-Store/swebench-java-evaluation/workspace/gson")
    if not repo_path.exists():
        pytest.skip("Gson repository not available on host")

    result = SourceToolsExecutor.execute(
        "find_files",
        {"file_pattern": "*TypeAdapter*.java", "max_results": 10},
        repo_path
    )
    assert "=== Found" in result
    assert "TypeAdapter.java" in result

def test_list_directory_execution():
    repo_path = Path("/Volumes/BrainStorm/Github/SootUp-Store/swebench-java-evaluation/workspace/gson")
    if not repo_path.exists():
        pytest.skip("Gson repository not available on host")

    result = SourceToolsExecutor.execute(
        "list_directory",
        {"path": "gson", "max_depth": 2},
        repo_path
    )
    assert "=== Directory Listing: gson" in result
    assert "[DIR]" in result

def test_agent_tool_configurations():
    agent_a = ConditionAAgent()
    assert agent_a.max_iterations == 5

    agent_b = ConditionBAgent()
    assert agent_b.max_iterations == 5

    agent_c = ConditionCAgent()
    assert agent_c.max_iterations == 8
    # Condition C has 5 SootUp MCP tools + 4 repository navigation tools
    assert len(agent_c.tools) == 9


def test_source_tools_path_regex_and_read_cap(tmp_path: Path):
    pkg_a = tmp_path / "mod_a" / "src"
    pkg_b = tmp_path / "mod_b" / "src"
    pkg_a.mkdir(parents=True)
    pkg_b.mkdir(parents=True)
    (pkg_a / "Alpha.java").write_text("line1 foo+bar\nline2 value123\n" + "\n".join(f"ln {i}" for i in range(3, 320)))
    (pkg_b / "Beta.java").write_text("line1 foo+bar\nline2 value456\n")

    # path scope restricts search strictly to mod_a/src
    scoped = SourceToolsExecutor.execute(
        "search_source_code",
        {"query": "foo+bar", "path": "mod_a/src"},
        tmp_path,
    )
    assert "Alpha.java" in scoped
    assert "Beta.java" not in scoped

    # is_regex=False treats '+' literally, while is_regex=True evaluates regex
    regex_res = SourceToolsExecutor.execute(
        "search_source_code",
        {"query": r"value\d{3}", "is_regex": True, "max_results": 200},
        tmp_path,
    )
    assert "value123" in regex_res and "value456" in regex_res

    lit_res = SourceToolsExecutor.execute(
        "search_source_code",
        {"query": r"value\d{3}", "is_regex": False},
        tmp_path,
    )
    assert "No matches found" in lit_res

    # file_pattern with directory prefix scopes cleanly
    pref_res = SourceToolsExecutor.execute(
        "search_source_code",
        {"query": "foo+bar", "file_pattern": "mod_b/src/*.java"},
        tmp_path,
    )
    assert "Beta.java" in pref_res and "Alpha.java" not in pref_res

    # read_source_file caps window to 250 lines
    read_res = SourceToolsExecutor.execute(
        "read_source_file",
        {"file_path": "mod_a/src/Alpha.java", "start_line": 1, "end_line": 310},
        tmp_path,
    )
    assert "Lines 1-250 of" in read_res
    assert "capped at 250 lines" in read_res

    # path traversal blocked
    trav = SourceToolsExecutor.execute(
        "read_source_file",
        {"file_path": "../outside.java"},
        tmp_path,
    )
    assert "outside repository root" in trav
