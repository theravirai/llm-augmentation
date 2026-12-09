# End-to-End Working Guide: Task-Isolated Docker Architecture, SootUp Analysis & SWE-bench Evaluation

This guide documents the complete, up-to-date end-to-end workflow for **LLM-Augmented Java Program Analysis**, covering task-isolated Docker compilation, containerized Java 17 SootUp bytecode analysis, the three experimental conditions (A, B, C), Stage-2 scoped patch synthesis, and Stage-3 SWE-bench Docker F2P/P2P verification.

---

## 1. End-to-End Architecture & Data Flow

```mermaid
flowchart TD
    Task["1. Benchmark Task (datasets/*.json)"] --> RM["2. RepoManager.prepare_repo_for_task"]
    RM -->|"Check manifest.json + .complete"| CacheHit{"Cache Valid?"}
    CacheHit -->|Yes| Ctx["RepoContext (Immutable Cache)"]
    CacheHit -->|No| TaskCtr["SWE-bench Task Container (linux/amd64)"]
    TaskCtr -->|"Snapshot container env patch, export HEAD src/, extract JDK runtime, compile production classes & deps/*.jar"| SaveCache["workspace/task_cache/{repo_slug}/{instance_id}/{base_commit}/"]
    SaveCache --> Ctx

    Ctx --> CondA["Condition A: Source Tools Only"]
    Ctx --> CondB["Condition B: AOT SootUp Facts + Source Tools"]
    Ctx --> CondC["Condition C: Live SootUp MCP + Source Tools"]

    CondB -->|"Validates .meta.json / runs --batch if missing"| SootCtr["Java 17 SootUp Container (eclipse-temurin:17-jdk, /task_cache RO)"]
    CondC <-->|"JSON-RPC stdio MCP"| SootCtr

    CondA --> Eval1["Stage 1: Evaluator (Recall, Precision, F1, Method Hit, Line Distance)"]
    CondB --> Eval1
    CondC --> Eval1

    Eval1 --> Synth["Stage 2: PatchSynthesizer (Scoped to Stage-1 localized_files)"]
    Synth -->|"In-container test-compile + targeted base_commit smoke tests"| SWE["Stage 3: SweBenchRunner (Official F2P / P2P Harness)"]
    SWE --> Reports["JSON Traces + Per-Task & Combined Markdown Matrices"]
```

---

## 2. Repository Directory Layout

```text
llm-augmentation/
├── config.yaml                          # Default model, Docker images, timeouts, paths
├── datasets/
│   ├── *_tasks.json                     # 43 SWE-bench Multilingual Java tasks (6 repos)
│   └── precomputed_facts/
│       ├── {repo_slug}/                 # e.g. google__gson/, apache__druid/
│       │   ├── {instance_id}.txt        # Extracted SootUp facts (schema v2)
│       │   └── {instance_id}.meta.json  # Commit, manifest_sha256, facts_sha256
│       └── archive_v2_pre_docker/       # Archived legacy precomputed facts
├── sootup_engine/                       # Java 17 SootUp 3.x analyzer & MCP server
│   ├── pom.xml
│   ├── src/main/java/org/sootup/analyzer/
│   │   ├── SootUpAnalyzer.java
│   │   └── SootUpMcpServer.java
│   └── target/                          # Compiled classes + target/libs/*.jar
├── workspace/
│   ├── runtime_cache/{jdk_fingerprint}/ # Extracted target JDK rt.jar / runtime.jar
│   └── task_cache/{repo_slug}/{instance_id}/{base_commit}/
│       ├── src/                         # Clean git archive of base_commit
│       ├── classes/                     # Exported production .class directories
│       ├── deps/                        # Exported project dependency JARs
│       ├── generated_sources/           # Annotation/code-gen sources if present
│       ├── manifest.json                # Build metadata & verification fields
│       └── .complete                    # Atomic promotion marker
├── llm_augmentation/
│   ├── benchmark/                       # Task, TaskLoader, RepoManager, RepoContext
│   ├── mcp/                             # SootUpContainerRunner, McpClient, tool_schemas
│   ├── agents/                          # ConditionAAgent, ConditionBAgent, ConditionCAgent
│   ├── repair/                          # PatchSynthesizer (Stage 2)
│   ├── evaluation/                      # PatchParser, Evaluator, Metrics, SweBenchRunner
│   ├── reporting/                       # JsonLogger, MarkdownReporter
│   └── cli.py                           # Unified CLI entrypoint
├── scripts/
│   ├── run_all_comparisons.py           # Batch runner across a dataset or --repo
│   └── generate_combined_report.py      # Multi-task repository markdown matrix builder
├── results/comparisons/{repo_slug}/     # Per-task traces/diffs/evals + combined matrix
└── tests/                               # Pytest regression & live Docker test suite
```

---

## 3. Prerequisites & One-Time Setup

1. **Docker Desktop (macOS / Linux):**
   - Docker daemon must be running (`docker info` exits `0`).
   - Task compilation and SWE-bench harnesses use `--platform linux/amd64` task images; SootUp runs in `eclipse-temurin:17-jdk`.
2. **Python Environments:**
   - Main framework Python (e.g., `/Library/Frameworks/Python.framework/Versions/3.13/bin/python3`) with project dependencies installed.
   - SWE-bench Python environment configured with `swebench` (configured via `--swebench-python`, `SWEBENCH_PYTHON`, or `config.yaml`).
3. **LLM Gateway Credentials (`.env`):**
   - Copy `.env.example` to `.env` and configure your gateway URL / API key (default model in `config.yaml`: `gpt-oss-120b`).
4. **Compile `sootup_engine` (Java 17 bytecode + `target/libs/`):**
   ```bash
   cd sootup_engine
   mvn -o compile
   ```

---

## 4. Step-by-Step Pipeline Execution

### Step 1: Task Ingestion (`TaskLoader`)
`TaskLoader` (`llm_augmentation/benchmark/task_loader.py`) loads task JSON definitions from `datasets/*_tasks.json` (43 Java tasks across `google/gson`, `apache/druid`, `apache/lucene`, `projectlombok/lombok`, `javaparser/javaparser`, and `reactivex/rxjava`). Each `Task` provides `instance_id`, `repo`, `base_commit`, `problem_statement`, `image`, `eval_script`, and ground-truth `patch` / `test_patch`.

### Step 2: Task-Isolated Docker Compilation & Immutable Cache (`RepoManager`)
Calling `RepoManager.prepare_repo_for_task(task)`:
1. Computes the immutable cache path:
   `workspace/task_cache/{repo_slug}/{instance_id}/{base_commit}`.
2. If `manifest.json` + `.complete` pass strict schema, commit, class-dir, dep-JAR, and runtime validation, returns the cached `RepoContext` immediately.
3. Otherwise starts the task's SWE-bench Docker image (`linux/amd64`) cleanly:
   - Records any pre-compiled Maven modules (`PREBUILT_MODULES`) before cleaning.
   - Snapshots any container-level build compatibility diff (e.g., pinned plugin versions in `pom.xml`) into `/tmp/_container_env.patch` if `HEAD == base_commit`.
   - Exports exact `git archive HEAD` sources into `staging/src/`.
   - Checks out `base_commit`, cleans build artifacts, and re-applies `/tmp/_container_env.patch`.
   - Extracts and caches the container JDK runtime (`rt.jar` on JDK 8 or `runtime.jar` via `jimage` + `jar` on JDK 11+) into `workspace/runtime_cache/{jdk_fingerprint}/` once per JDK fingerprint.
   - Detects the native build system (`mvnw`, `mvnd`, `mvn`, `gradlew`, `ant`), compiles production bytecode (using offline `-o -pl <PREBUILT_MODULES> -am` first on large multi-module Maven repos with `> 10` POMs), exports production `.class` directories (`classes/`) and compile dependency JARs (`deps/`), writes `manifest.json` + `.complete`, and atomically promotes staging into `workspace/task_cache/`.
   - **Never modifies shared `workspace/{repo}` directories** and **never marks failed or zero-class builds as compilable**.

### Step 3: Dockerized Java 17 SootUp Analysis (`SootUpContainerRunner`, `McpClient`, `SootUpAnalyzer`)
Because benchmark containers may use JDK 8 or JDK 11 while SootUp 3.x requires Java 17+, SootUp runs inside a separate `eclipse-temurin:17-jdk` Docker container with `-Xmx4g` and read-only (`ro`) mounts:
- Target compiled bytecode directories mapped under `/task_cache/classes/...` (loaded as `SourceType.Application`)
- Project dependency JARs mapped under `/task_cache/deps/...` (loaded as `SourceType.Library`)
- Exact container JDK runtime mapped under `/runtime_cache/...` (never host JDK classes)

The 5 exposed tools (identical names in `tool_schemas.py` and `SootUpMcpServer.java`) work repository-agnostically:
1. **`sootup_hierarchy(target_class, [target_method])`**: Lists superclasses, interfaces, and subclasses/anonymous inner classes grouped by declaring outer class (`Declaring outer files/classes:`). Optional `target_method` highlights classes declaring/overriding that method (`[declares <method>]`).
2. **`sootup_find_invocations(target_class, target_method, [scope_class], [signature_filter])`**: Traces caller sites (including subtype receivers of `target_class` and inner `$` classes when `scope_class` is set), outputting a `Containers summary:` across all declaring outer files so one noisy file cannot hide others.
3. **`sootup_find_allocations(target_class, [scope_class])`**: Locates `JNewExpr` instantiation sites of `target_class` and subtypes grouped by outer container.
4. **`sootup_inspect_method(target_class, target_method)`**: Disassembles Jimple 3-address IR with source line numbers.
5. **`sootup_callgraph(algorithm, entry_class, entry_method, return_type, [param_types])`**: Computes CHA, RTA, or SPARK interprocedural call graphs.

### Step 4: Three Experimental Conditions
- **Condition A (`ConditionAAgent`) — Source Only Baseline:** ReAct agent equipped only with `find_files`, `list_directory`, `search_source_code`, and `read_source_file` operating on the clean exported `src/` snapshot.
- **Condition B (`ConditionBAgent`) — Precomputed Static Injection (AOT):**
  - Checks `datasets/precomputed_facts/{repo_slug}/{instance_id}.txt` + `.meta.json` (`FACTS_CACHE_SCHEMA_VERSION = 2`), validating `schema_version`, `task_id`, `base_commit`, `verified_head_commit`, `manifest_sha256`, and `facts_sha256` (pass `-r` / `--refresh-facts` to force regeneration).
  - On cache miss, runs `SootUpAnalyzer --batch` inside Java 17 Docker using repository-agnostic extraction (CamelCase phrase matching, FQCNs, `Class.method(Param)` signatures, tiered line quotas across hierarchies, grouped invocations, allocations, and Jimple method bodies) and injects those facts into the initial prompt alongside source tools.
- **Condition C (`ConditionCAgent`) — On-Demand SootUp MCP:** Autonomous ReAct loop calling both source tools and live SootUp MCP tools, enforcing SootUp consultation, discouraging sequential `$1, $2, ...` `inspect_method` loops in favor of container-grouped `sootup_find_invocations`, and triggering a cross-file verification check if only 1 file is initially reported.

### Step 5: Stage-1 Fault Localization Evaluation (`Evaluator`)
Parses the structured JSON output (`localized_files`, `localized_classes`, `localized_methods`, `localized_lines`, `root_cause_explanation`) against production Java hunks extracted by `PatchParser` from the gold `patch`, computing RQ1 metrics (File Recall, File Precision, F1, Exact File Match, Method Hit, Min Line Distance, Fault Window Localized `<= 25 lines`) and RQ2 metrics (Source vs MCP tool calls, tokens, latency).

### Step 6: Stage-2 Scoped Patch Synthesis (`PatchSynthesizer`)
Enabled with `--with-repair` (or implied by `--swebench-eval`):
- Reads only `base_commit` blobs of the Stage-1 `localized_files`, constructs raw code windows prefixed with `Localized line anchors`, and generates search/replace JSON edits (strictly isolated from `test_patch`).
- Starts a task Docker container, preserves container build-environment diffs, applies the candidate diff, runs `test-compile` (with offline `-o ... -am` fallback), and executes up to 6 targeted `base_commit` baseline tests matching edited class stems (`timeout 90`) to catch regressions such as missing `null` checks before finishing. Retries up to `--compile-retries` (default `2`) on failures.

### Step 7: Stage-3 SWE-bench Verification & Reporting (`SweBenchRunner`, `MarkdownReporter`)
Enabled with `--swebench-eval`:
- Invokes the configured `swebench.harness.run_evaluation` environment in Docker (`--max_workers 1` on `< 16 GiB` Docker memory) against `scratch/swebench_runs/`.
- Records `FAIL_TO_PASS`, `PASS_TO_PASS`, and `Resolved` status (`0/0 (none in task)` when a task has zero P2P assertions).
- Saves artifacts in `results/comparisons/{repo_slug}/{instance_id}/`:
  - `*_cond_{A,B,C}_eval.json`, `*_cond_{A,B,C}_trace.json`, `*_cond_{A,B,C}_report.md`
  - `*_cond_{A,B,C}_patch.diff`, `*_cond_{A,B,C}_pred.jsonl`
  - `{instance_id}_condition_comparison.md`
- `scripts/generate_combined_report.py --repo {repo_slug}` aggregates all evaluated tasks in a repository into `{repo_slug}_combined_condition_comparison.md`.

---

## 5. Common Commands Reference

```bash
PY=/Library/Frameworks/Python.framework/Versions/3.13/bin/python3
SBPY=/Volumes/BrainStorm/Github/SootUp-Store/swebench-thesis/venv/bin/python

# 1. Run full pytest verification suite (unit + isolation + live Docker checks)
"$PY" -m pytest -v

# 2. Evaluate a single task across Conditions A, B, C (with Stage-2 repair & Stage-3 SWE-bench)
"$PY" -m llm_augmentation.cli compare -t google__gson-2158 \
  --with-repair --swebench-eval --swebench-python "$SBPY"

# 3. Force Condition B fact regeneration while comparing a task
"$PY" -m llm_augmentation.cli compare -t apache__druid-13704 -r \
  --with-repair --swebench-eval --swebench-python "$SBPY"

# 4. Run all tasks in a repository sequentially and auto-build combined report
"$PY" scripts/run_all_comparisons.py --repo gson \
  --with-repair --swebench-eval --swebench-python "$SBPY"

# 5. Regenerate combined repository comparison markdown from saved eval JSONs
"$PY" scripts/generate_combined_report.py --repo google__gson
"$PY" scripts/generate_combined_report.py --repo apache__druid
```
