# LLM-Augmented Java Program Analysis & Fault Localization Documentation

Welcome to the technical documentation for the **LLM-Augmented Java Program Analysis via SootUp Integration** research framework.

This project investigates whether augmenting Large Language Models (LLMs) with whole-program static analysis facts (extracted directly from compiled Java bytecode via **SootUp 4.0.0** and bridged via the **Model Context Protocol (MCP)**) overcomes non-local semantic reasoning blindspots (polymorphic dispatch, anonymous classes, factory decoupling) in multi-file Java defect localization.


---

## Documentation Index

The documentation is organized into twelve specialized guides:

| Guide | Description | Key Topics |
| :--- | :--- | :--- |
| [**01. Architecture & Execution Flow**](01_architecture_and_flow.md) | High-level system design and end-to-end component interaction. | System components, sequence diagrams, cognitive agent vs. static analysis engine, Condition A/B/C routing. |
| [**02. Installation & Troubleshooting**](02_installation_and_troubleshooting.md) | Environment setup, dependencies, configuration, and recovery. | Java 17+, Maven 3.9+, Python 3.10+, Uni Paderborn AI Gateway setup, `config.yaml`, common failure modes. |
| [**03. CLI Reference**](03_cli_reference.md) | Exhaustive command-line interface manual. | Subcommands (`run`, `benchmark`, `compare`, `tools`), all flags, argument types, defaults, copyable commands. |
| [**04. Benchmark Datasets**](04_benchmark_datasets.md) | Benchmark schema, task ingestion, and extension guide. | 43 SWE-Bench Java tasks, dataset JSON schema, repository layout, step-by-step guide to add new projects. |
| [**05. Running Experiments**](05_running_experiments.md) | Operational manual for executing single tasks and batch runs. | Executing Condition A (Baseline), Condition B (Precomputed), and Condition C (On-Demand MCP), comparison matrices. |
| [**06. Evaluation & Metrics**](06_evaluation_and_metrics.md) | Mathematical formulation and ground-truth evaluation. | RQ1 accuracy (Recall, Precision, F1, Line proximity, Patch resolution), RQ2 cost metrics, diff parsing logic. |
| [**07. SootUp Engine & MCP Bridge**](07_sootup_and_mcp_bridge.md) | Bytecode analysis internals and JSON-RPC protocol. | The 5 primitives (`hierarchy`, `inspect-method`, `find-allocations`, `find-invocations`, `callgraph`), MCP stdio protocol. |
| [**08. Output Reports & Result Interpretation**](08_output_reports_and_interpretation.md) | Artifacts, schemas, and scientific evaluation reporting. | JSON trace schemas, Markdown report tables, batch aggregation, interpreting results for thesis defense. |
| [**09. End-to-End Execution Walkthrough**](09_end_to_end_execution_walkthrough.md) | Exhaustive runtime trace of `cli compare -t google__gson-2158`. | Chronological function calls, parameter passing, subprocess/MCP lifecycles, and FAQ. |
| [**10. Docker-Isolated E2E Working Guide**](10_docker_isolated_end_to_end_guide.md) | Complete end-to-end architecture & operational steps (Docker cache, Java 17 SootUp, Repair, SWE-bench). | `task_cache/{repo_slug}`, `precomputed_facts/{repo_slug}`, container env patches, Stage 1/2/3 workflow, commands. |
| [**11. Fact Extraction, Agent Decisions & Retries**](11_sootup_fact_extraction_and_agent_decisions.md) | Deep dive into push (Cond B, schema `v4`) vs. pull (Cond C, live MCP), guardrails, and the 3 verification attempts. | `_identify_target_elements`, tier budgets, `SUBCLASS PRIORITY`, dead-end hierarchy guard, `sanitized` feedback, `Pass@1` vs `Verified@K`. |
| [**12. SWE-bench Docker & Smoke-Test Notes**](12_swebench_docker_and_smoke_test_notes.md) | SWE-bench Docker behavior by build system, deviations from official harness, Ant vs. Maven `P2P`, and case studies. | `lombok-3052`, `lombok-3486`, `lombok-2792`, `lombok-3571`, `gson-2061`, `JUnit4Provider`, Rosetta/RAM notes. |
| [**13. Zero-Oracle Self-Test Verification & Audit**](13_zero_oracle_self_test_verification_and_audit.md) | Shared frozen self-generated regression tests replacing `Verified@3`, runner fixes, false-positive catalog, and 43-task audit. | `TestSelfRepro_`, `--no-watch-fs`, `-proc:none`, exact-package fallback, 10 false positives, `19/43` audited gold set. |

---

## Quick Navigation by Role

- **Getting Started as a Developer / Evaluator:**
  Start with [Installation & Setup](02_installation_and_troubleshooting.md), then run your first test task using the [CLI Reference](03_cli_reference.md).
- **Understanding the Scientific Framework:**
  Read [Architecture & Flow](01_architecture_and_flow.md), [Running Experiments](05_running_experiments.md), and [Evaluation & Metrics](06_evaluation_and_metrics.md).
- **Working with Static Analysis & MCP:**
  Refer to [SootUp Engine & MCP Bridge](07_sootup_and_mcp_bridge.md).
- **Adding New Tasks or Benchmarks:**
  Follow the instructions in [Benchmark Datasets](04_benchmark_datasets.md).

---

## Current Implementation State Summary

| Feature Area | Status | Implementation Details |
| :--- | :--- | :--- |
| **Java SootUp Engine** | ✅ Implemented | Pinned Maven Central release **SootUp 4.0.0** (`sootup_engine/pom.xml`), 5 primitives in `SootUpAnalyzer.java`, production-class filtering, bounded outputs, Java 17+ bytecode to Jimple IR. |
| **MCP Server** | ✅ Implemented | JSON-RPC 2.0 stdio server in `SootUpMcpServer.java` with per-directory JavaView caching and optional `target_class` wildcard defaulting. |
| **MCP Client** | ✅ Implemented | Python subprocess manager in `llm_augmentation/mcp/client.py` using cached `classpath.txt`. |
| **Repository Navigation Tools** | ✅ Implemented | `find_files`, `list_directory`, `search_source_code`, `read_source_file` for safe repository exploration across all conditions. |
| **Benchmark Loader & Repo Manager** | ✅ Implemented | `TaskLoader` (43 tasks) + `RepoManager` with multi-module `target/classes` discovery, local `workspace/` auto-clone fallback, and verified base commit checkout. |
| **Ground-Truth Diff Parser** | ✅ Implemented | `PatchParser` parsing unified diffs to extract files, classes, methods, and line ranges (categorizing production Java files separately from tests and docs). |
| **Condition A Agent** | ✅ Implemented | `ConditionAAgent` for source-only baseline evaluation with repository navigation tools. |
| **Condition B Agent** | ✅ Implemented | `ConditionBAgent` (schema `v4`, `MAX_FACTS_CHARS = 13000`, `explicit_methods` & `Handle*`/`*Handler` priority) with AOT static facts decoupled from MCP. |
| **Condition C Agent** | ✅ Implemented | `ConditionCAgent` autonomous ReAct loop calling live SootUp MCP (no precomputed facts) + source tools with cross-file enforcement, `SUBCLASS PRIORITY`, dead-end hierarchy follow-up, typo normalization, and read-range dedup. |
| **LLM Gateway** | ✅ Implemented | `LLMGateway` supporting Uni Paderborn AI Gateway, OpenAI, Anthropic, or local endpoints with HTTP `429` (`Retry-After`) and `502/503/504` backoff retries. |
| **Evaluation Suite** | ✅ Implemented | `Evaluator` and `MetricsCalculator` (repo-agnostic across all 6 repos) computing RQ1 (Recall, Precision, F1, `All Files + Fault Region (Method or ≤25L)`) and RQ2 (Source vs MCP tool calls, latency, tokens). |
| **Full Trace Logging** | ✅ Implemented | `JsonLogger` saving step-by-step turn trajectories (`*_trace.json`) and verified 40-character commit hashes. |
| **CLI, Scripts & Output Filing** | ✅ Implemented | `run`, `benchmark`, `compare`, and `tools` CLI commands plus `scripts/run_all_comparisons.py` and `scripts/generate_combined_report.py`, writing repository-scoped comparison matrices (`google/gson` 9/9 and `apache/druid` 5/5 completed). |
| **Batch Concurrency** | ⏳ Planned | Tasks currently execute sequentially in `benchmark` and `run_all_comparisons.py` (`--limit` supported; multi-threading planned). |
