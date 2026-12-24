# End-to-End Architecture & Operational Guide (Docker-Isolated Pipeline, SootUp, Patch Synthesis & SWE-bench)

This document is the complete technical and operational reference for the **LLM-Augmented Java Program Analysis via SootUp Integration** project. It covers every subsystem, file layout, configuration knob, Docker isolation layer, SootUp bytecode primitive, experimental condition (A, B, C), Stage-2 scoped patch synthesizer, Stage-3 SWE-bench verification loop, reporting schema, and CLI/script command needed to understand, run, reproduce, and debug the entire pipeline end-to-end.

---

## 1. Research Objective & Design Guarantees

The project evaluates whether augmenting a Large Language Model (`gpt-oss-120b` by default, `temperature=0.0`) with deterministic whole-program static analysis facts extracted from compiled Java bytecode (**SootUp 3.x** + **Jimple IR**) improves multi-file Java defect localization and downstream bug repair compared with source-only exploration.

### Research Questions & Metrics Scope
- **RQ1a (Fault Localization Accuracy):** Recall, Precision, F1, Exact File Match, Method Hit, Minimum Line Distance, and Fault Window Localized ($\le 25$ lines) against production Java hunks in developer gold patches (`PatchParser`).
- **RQ1b (Downstream Scoped Repair & SWE-bench Execution Verification):** Strictly scoped bug-fix patch generation (`PatchSynthesizer`) and containerized `FAIL_TO_PASS` / `PASS_TO_PASS` verification (`SweBenchRunner`), separated cleanly into:
  - **`initial_swebench_resolved` (`Pass@1`):** Attempt 1 with zero visibility into test failures or `test_patch`.
  - **`swebench_resolved` (`Verified@K`):** Final outcome after up to `--swebench-retries` (default `2`) verification-feedback retries.
- **RQ2 (Cost-Benefit & Overhead):** Prompt/completion/total tokens, latency across Stage 1 / Stage 2 / Stage 3, and tool call breakdown (Source navigation calls vs. SootUp MCP calls).

### Core Isolation & Provenance Guarantees
1. **Never mutates shared `workspace/{repo}` clones:** Every task is exported and compiled inside its own task-isolated SWE-bench Docker container and sealed into an immutable cache keyed by `(repo_slug, instance_id, base_commit)`.
2. **Verified `base_commit` SHA:** Every build asserts `git rev-parse HEAD == task.base_commit` and logs the full 40-character SHA and subject in reports/traces.
3. **Cross-JDK Docker separation:** Benchmark repos target JDK 8, 11, or 17 (`linux/amd64` SWE-bench containers), while SootUp 3.x requires Java 17+. SootUp therefore runs in a dedicated `eclipse-temurin:17-jdk` container mounting the task's exported `.class` files, dependency JARs, and **exact container JDK runtime artifacts** (`rt.jar` / `runtime.jar` / `jimage` modules) read-only (`ro`).
4. **Zero `test_patch` leakage:** Neither Stage 1 (localization), Stage 2 (`PatchSynthesizer`), nor Stage 3 feedback (`extract_test_output_section`) ever shows `test_patch` diffs to the LLM.

---

## 2. End-to-End Pipeline Architecture

```mermaid
flowchart TD
    Task["Task Definition: datasets/*_tasks.json (43 tasks)"] --> RM["Stage 0: RepoManager.prepare_repo_for_task()"]
    RM -->|"Validate manifest.json + .complete + deps + runtime"| CacheHit{"Immutable Cache Valid?"}
    CacheHit -->|Yes| Ctx["RepoContext: workspace/task_cache/{repo}/{id}/{commit}/"]
    CacheHit -->|No| BuildCtr["SWE-bench Task Container (linux/amd64): llm_aug.prep.*"]
    BuildCtr -->|"Export src/, compile classes/ + deps/, cache JDK runtime"| Ctx

    Ctx --> Router{"Experimental Condition Router (cli.py)"}
    Router -->|"A"| CondA["ConditionAAgent (Source Tools Only)"]
    Router -->|"B"| CondB["ConditionBAgent (AOT Facts schema v3 + Source)"]
    Router -->|"C"| CondC["ConditionCAgent (Live SootUp MCP + Source)"]

    CondB -->|"Cache miss or -r: SootUpAnalyzer --batch"| SootCtr["Java 17 Container (eclipse-temurin:17-jdk, -Xmx4g, RO mounts)"]
    CondC <-->|"JSON-RPC 2.0 stdio (McpClient / SootUpMcpServer)"| SootCtr

    CondA --> Eval1["Stage 1 Eval: Evaluator + PatchParser + MetricsCalculator"]
    CondB --> Eval1
    CondC --> Eval1

    Eval1 -->|"Default (localization only)"| Reports["JsonLogger & MarkdownReporter (_eval.json, _trace.json, _report.md)"]
    Eval1 -->|"--with-repair or --swebench-eval"| S2["Stage 2: PatchSynthesizer scoped to base_commit localized_files"]

    S2 -->|"Search/replace edits -> clean git diff"| CCheck{"Container Compile & Baseline Tests (reused llm_aug.compile.*)"}
    CCheck -->|"invalid_json / search mismatch / compile_failed"| S2
    CCheck -->|"exit 99: diff patched vs unpatched base_commit logs"| RegCheck{"New baseline failures?"}
    RegCheck -->|Yes| S2
    RegCheck -->|"No (pre-existing base_commit issue)"| ExportPatch
    CCheck -->|"exit 0 (passed)"| ExportPatch["Export *_patch.diff & *_pred.jsonl"]

    ExportPatch -->|"If --swebench-eval"| S3["Stage 3: SweBenchRunner (swebench.harness.run_evaluation)"]
    S3 -->|"Attempt 1 (zero-oracle Pass@1)"| Resolved{"Resolved?"}
    Resolved -->|Yes| Reports
    Resolved -->|"No & attempts remain"| FB["build_verification_feedback(sanitized|full) + prev diff"] --> S2
    Resolved -->|"Exhausted or infra error"| Reports
```

---

## 3. Complete Repository Directory Layout

```text
llm-augmentation/
├── config.yaml                             # Model, timeouts, Docker images, retries, feedback defaults
├── pyproject.toml                          # Package metadata & pytest configuration
├── .env / .env.example                     # OPENAI_API_BASE, OPENAI_API_KEY, OPENAI_MODEL
│
├── datasets/
│   ├── gson_tasks.json                     # 9 tasks (google/gson)
│   ├── druid_tasks.json                    # 5 tasks (apache/druid)
│   ├── lucene_tasks.json                   # 9 tasks (apache/lucene)
│   ├── lombok_tasks.json                   # 17 tasks (projectlombok/lombok)
│   ├── javaparser_tasks.json               # 2 tasks (javaparser/javaparser)
│   ├── rxjava_tasks.json                   # 1 task (reactivex/rxjava) — 43 total
│   └── precomputed_facts/
│       ├── {repo_slug}/
│       │   ├── {instance_id}.txt           # Condition B AOT static facts
│       │   └── {instance_id}.meta.json     # Sidecar validation digest (schema_version=3)
│       └── archive/                        # Archived historical facts (v1/v2/v3)
│           ├── archive_v1_stale/           # Archived pre-Docker v1 facts
│           ├── archive_v2_pre_docker/      # Archived pre-Docker v2 facts
│           └── archive_v3_sootup3/         # Archived SootUp 3.x v3 facts
│
├── sootup_engine/                          # Java 17+ / SootUp 4.0.0 analyzer
│   ├── pom.xml                             # Builds classes & copies deps to target/libs/
│   ├── src/main/java/org/sootup/analyzer/
│   │   ├── SootUpAnalyzer.java             # 5 primitives + CLI + --batch stdin/stdout loop
│   │   └── SootUpMcpServer.java            # JSON-RPC 2.0 stdio MCP server with JavaView cache
│   └── target/
│       ├── classes/                        # Compiled analyzer bytecode
│       └── libs/                           # Bundled runtime dependency JARs
│
├── llm_augmentation/
│   ├── config.py                           # YAML config loader (`load_config`)
│   ├── cli.py                              # CLI (`run`, `benchmark`, `compare`, `tools`)
│   ├── benchmark/
│   │   ├── task.py                         # `Task` dataclass
│   │   ├── task_loader.py                  # `TaskLoader` across datasets/*.json
│   │   └── repo_manager.py                 # `RepoManager`, `RepoContext`, Docker cache builder
│   ├── tools/
│   │   └── source_tools.py                 # `SOURCE_TOOLS` & `SourceToolsExecutor`
│   ├── mcp/
│   │   ├── tool_schemas.py                 # `SOOTUP_TOOLS` schemas (5 tools)
│   │   ├── sootup_runner.py                # `SootUpContainerRunner`, `SootUpBatchSession`
│   │   └── client.py                       # `McpClient` (JSON-RPC 2.0 over Docker stdio)
│   ├── agents/
│   │   ├── llm_gateway.py                  # OpenAI-compatible HTTP client (`temperature=0.0`)
│   │   ├── base_agent.py                   # `LocalizationResult`, resilient JSON extractor
│   │   ├── condition_a_agent.py            # `ConditionAAgent` (Source only)
│   │   ├── condition_b_agent.py            # `ConditionBAgent` (AOT facts + Source tools)
│   │   └── condition_c_agent.py            # `ConditionCAgent` (Live MCP + Source tools)
│   ├── repair/
│   │   └── patch_synthesizer.py            # `PatchSynthesizer`, `RepairSession`, `VerifiedRepairOutcome`
│   ├── evaluation/
│   │   ├── patch_parser.py                 # `PatchParser` (production Java vs tests vs docs)
│   │   ├── metrics.py                      # `EvaluationReport`, `MetricsCalculator`
│   │   ├── evaluator.py                    # `Evaluator` (single & batch aggregation)
│   │   └── swebench_runner.py              # `SweBenchRunner`, `SweBenchResult`, feedback builder
│   └── reporting/
│       ├── json_logger.py                  # `JsonLogger` (`_eval.json`, `_trace.json`, batch JSON)
│       └── markdown_reporter.py            # `MarkdownReporter` (task, batch & comparison tables)
│
├── scripts/
│   ├── run_all_comparisons.py              # Sequential 3-condition dataset/repo runner
│   └── generate_combined_report.py         # Builds {repo_prefix}_combined_condition_comparison.md
│
├── workspace/                              # Ignored runtime artifacts & local caches
│   ├── runtime_cache/{jdk_fingerprint}/    # Extracted rt.jar / runtime.jar / modules/ + .complete
│   └── task_cache/{repo_slug}/{instance_id}/{base_commit}/
│       ├── src/                            # Clean git archive of base_commit
│       ├── classes/                        # Exported production .class directories
│       ├── deps/                           # Exported compile dependency JARs
│       ├── generated_sources/              # Exported generated sources (if any)
│       ├── manifest.json                   # Build metadata (schema_version=1)
│       └── .complete                       # Atomic promotion marker
│
├── results/
│   ├── comparisons/{repo_slug}/{task_id}/  # A/B/C reports, evals, traces, diffs, .jsonl, comparison.md
│   ├── single_runs/cond_{C}/{task_id}/     # Default output for `cli run`
│   └── benchmarks/{dataset}/cond_{C}/      # Default output for `cli benchmark`
│
├── scratch/swebench_runs/                  # SWE-bench harness work dir, logs/run_evaluation/, swebench_reports/
└── tests/                                  # 11 pytest test suites (unit, isolation, cache & live Docker)
```

---

## 4. Configuration, Environments & Prerequisites

### 4.1 `config.yaml` Specification
[`load_config`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/llm_augmentation/config.py#L8-L27) reads [`config.yaml`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/config.yaml) from the project root:

```yaml
defaults:
  model: "gpt-oss-120b"
  timeout_per_task: 600               # seconds
  max_tool_iterations: 30             # max ReAct turns across A, B, and C
  token_budget: 100000

paths:
  sootup_engine_dir: "sootup_engine"
  datasets_dir: "datasets"
  results_dir: "results"
  task_cache_dir: "workspace/task_cache"
  runtime_cache_dir: "workspace/runtime_cache"

sootup:
  java_home: null
  docker_image: "eclipse-temurin:17-jdk"
  jvm_memory: "-Xmx4g"
  default_callgraph_algorithm: "cha"  # cha, rta, or spark

swebench:
  python_bin: null                    # null -> auto-resolved via SWEBENCH_PYTHON / venvs
  dataset_name: "SWE-bench/SWE-bench_Multilingual"
  docker_platform: "linux/amd64"
  max_workers: 1
  timeout: 900                        # Stage-3 evaluation container timeout (seconds)
  compile_timeout: 900                # Stage-0 Docker build cache timeout (seconds)
  max_compile_retries: 2              # Stage-2 compile/Checkstyle/baseline retries per round
  max_verification_retries: 2         # Stage-3 SWE-bench feedback retries after Attempt 1
  verification_feedback_mode: "sanitized"  # "sanitized" or "full"
```

### 4.2 LLM Gateway Credentials (`.env`) & Retry Behavior
[`LLMGateway`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/llm_augmentation/agents/llm_gateway.py#L26-L182) checks active environment variables first, then `.env` in order:
1. `./.env`
2. `<repo_root>/.env`
3. `/Volumes/BrainStorm/Github/SootUp-Store/swebench-thesis/.env`

Important gateway behavior:
- **Endpoint normalization:** Targets `OPENAI_API_BASE` or `OPENAI_BASE_URL` (defaults to `https://api.openai.com/v1`), appending `/v1/chat/completions` unless the URL ends with `/v1` or contains `ai-gateway` (in which case `/chat/completions` is appended directly).
- **UPB AI Gateway alias:** If `ai-gateway.uni-paderborn.de` is in `base_url` and `model == "gpt-oss-120b"`, `LLMGateway` maps it automatically to `kiconnect.openai-gpt-oss-120b`.
- **Determinism & fault tolerance:** Uses `temperature=0.0`, `timeout=120`, up to `5` retries with `1.8x` exponential backoff starting at `3.0s` on HTTP `502`/`503`/`504`, connection errors, or request timeouts, and falls back to `message.reasoning_content` if `message.content` is empty.

### 4.3 Python Environments & SWE-bench Resolution
Two Python interpreters can coexist cleanly:
- **Framework Python:** Any Python 3.10+ with `llm_augmentation` dependencies (`pyyaml`, `requests`, `pytest`, etc.).
- **SWE-bench Python (`swebench`):** Resolved automatically by [`SweBenchRunner.resolve_swebench_python`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/llm_augmentation/evaluation/swebench_runner.py#L64-L93) in priority order:
  1. `--swebench-python` CLI flag / `swebench.python_bin` in `config.yaml`
  2. `SWEBENCH_PYTHON` environment variable
  3. Current `sys.executable` (if `swebench` is importable in the active venv, e.g. `/Volumes/BrainStorm/Github/SootUp-Store/swebench-thesis/venv/bin/python`)
  4. `<repo>/.venv_swebench/bin/python`, `<repo>/.venv/bin/python`, `<repo>/venv/bin/python`
  5. Sibling `python` next to `which swebench`

### 4.4 Docker Desktop & macOS Apple Silicon (ARM64) Notes
- **SootUp container (`eclipse-temurin:17-jdk`):** Pulled natively for the host architecture (`docker_platform=None` — native `linux/arm64` on Apple Silicon).
- **SWE-bench task containers (`linux/amd64`):** Task images are `x86_64` images (`docker_platform="linux/amd64"`). On Apple Silicon, Docker Desktop's Virtualization framework (`--rosetta`) runs them efficiently while still displaying a `⚠️ AMD64` UI badge in Docker Desktop whenever an image is `linux/amd64`.
- **Memory safety clamping:** [`SweBenchRunner.effective_max_workers`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/llm_augmentation/evaluation/swebench_runner.py#L200-L215) queries `docker info --format '{{.MemTotal}}'` and clamps `max_workers` to `1` whenever Docker VM RAM is `< 16 GiB` to avoid OOM kills.
- **SootUp Java build:** [`SootUpContainerRunner.ensure_ready`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/llm_augmentation/mcp/sootup_runner.py#L23-L36) automatically runs `mvn -o compile -q` (falling back to `mvn compile -q`) in `sootup_engine/` if `target/classes` or `target/libs/*.jar` are missing, and pulls `eclipse-temurin:17-jdk` if absent. *(Note: `sootup_engine/pom.xml` pins Maven Central release `org.soot-oss:sootup.*:4.0.0`.)*

---

## 5. Deep Technical Walkthrough (Stage by Stage)

### 5.1 Stage 0: Task Ingestion & Immutable Docker Compilation Cache
Implemented in [`TaskLoader`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/llm_augmentation/benchmark/task_loader.py) and [`RepoManager`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/llm_augmentation/benchmark/repo_manager.py).

1. **Cache Lookup & Validation (`MANIFEST_SCHEMA_VERSION = 1`):**
   [`prepare_repo_for_task`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/llm_augmentation/benchmark/repo_manager.py#L148-L283) computes `cache_dir = workspace/task_cache/{repo_slug}/{instance_id}/{base_commit}`. A cached entry is reused **only** if `manifest.json` + `.complete` exist and pass every check:
   - `schema_version == 1`, matching `instance_id`, `base_commit`, and `verified_head_commit == task.base_commit`
   - `compile_succeeded is True`
   - `src/` exists, every listed directory in `class_dirs` stays inside `classes/` and contains `>= 1` `.class` file, every JAR in `dependency_jars` exists inside `deps/`, and if `jdk_fingerprint` is recorded, `workspace/runtime_cache/{jdk_fingerprint}/.complete` and all listed `runtime_artifacts` exist.

2. **Dockerized Clean Build & Export (`_build_in_docker`):**
   On cache miss (`or force_rebuild=True`):
   - Resolves the SWE-bench image via [`SweBenchRunner.resolve_task_image`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/llm_augmentation/evaluation/swebench_runner.py#L131-L147) (fast-path using `task.image` if populated in JSON, else `make_test_spec` cached in `_image_name_cache`), pre-pulls for `linux/amd64`, and starts detached container `llm_aug.prep.<id>.<pid>.<ts>` with RW mounts: `staging_dir -> /export` and `runtime_cache_dir -> /runtime_cache`.
   - Executes [`_build_container_script`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/llm_augmentation/benchmark/repo_manager.py#L517-L819) inside `/testbed`:
     1. **Pre-warmed modules:** Scans `*/target/classes` *before* cleaning to discover `PREBUILT_MODULES` (essential for multi-module repos with `> 10` POMs such as `apache/druid` and `apache/lucene`).
     2. **Container env patch preservation:** If `HEAD == base_commit`, captures `git diff > /tmp/_container_env.patch` (preserving image-baked POM/plugin fixes), runs `git checkout -f base_commit && git clean -fdx`, reapplies `_container_env.patch`, and verifies `HEAD_COMMIT == base_commit`.
     3. **Clean source export:** Exports tracked sources at `HEAD` via `git archive --format=tar HEAD | tar -xf - -C /export/src`.
     4. **Target JDK runtime caching:** Computes `JDK_FP` from `java -version` + `uname -m` and caches once under `workspace/runtime_cache/{JDK_FP}/`:
        - JDK 8 (`jre/lib/rt.jar` + optional `jce.jar`/`jsse.jar`, or `lib/rt.jar`) -> `rt_jar`
        - JDK 9+ (`bin/jimage extract` on `lib/modules`, packed via `jar cf runtime.jar`, or raw `modules/` fallback) -> `rt_jar` / `jimage_modules`.
     5. **Build tool detection & compile:** Detects `./mvnw` -> `mvnd` -> `mvn` -> `./gradlew` -> `build.xml` (`ant`). On Maven repos with `> 10` POMs and `PREBUILT_MODULES`, runs `$MVN_TOOL compile -o -DskipTests -B -pl $PREBUILT_MODULES -am` offline first before online retry.
     6. **Artifact export:** Copies production `.class` trees (`target/classes`, excluding `test-classes` and `/src/target/classes`; Gradle `build/classes/{java,kotlin,groovy}/main`; Ant `build/lombok-*` / non-test `build/**/classes`), generated sources, and compile dependency JARs (`dependency:build-classpath -Dmdep.includeScope=compile`, Gradle `exportCompileDeps` init script, or Ant non-test `lib/*.jar` excluding JUnit/Hamcrest/stub JARs).
     7. **Atomic promotion:** Writes `manifest.json` + `.complete` and renames `staging_dir` -> `cache_dir` atomically in the `finally`-guarded cleanup block (always stopping `llm_aug.prep.*`). Failed or zero-class builds never write `.complete`.

### 5.2 Stage 1A: Containerized Java 17 SootUp Engine & 5 Primitives
[`SootUpContainerRunner`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/llm_augmentation/mcp/sootup_runner.py#L9-L266) runs `sootup_engine` inside `eclipse-temurin:17-jdk` (`-Xmx4g`, `-cp /engine/target/classes:/engine/target/libs/*`) with **all mounts read-only**:
- `sootup_engine` -> `/engine:ro`
- `cache_dir` -> `/task_cache:ro`
- `runtime_dir` -> `/jdk_runtime:ro`
- Env vars: `SOOTUP_LIBRARY_PATHS=/task_cache/deps/...` and `SOOTUP_RUNTIME_PATHS=/jdk_runtime/...`

Inside [`SootUpAnalyzer`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/sootup_engine/src/main/java/org/sootup/analyzer/SootUpAnalyzer.java#L49-L113), `JavaView` loads inputs in strict precedence:
1. Target `classes/` directories as `SourceType.Application`
2. Dependency JARs as `SourceType.Library`
3. Target container JDK runtime artifacts as `SourceType.Library` (never host JDK unless none was provided)

| Primitive Name | CLI Mode (`SootUpAnalyzer`) | MCP Tool Name (`SootUpMcpServer`) | Required / Optional Args | Capability & Output Format |
| :--- | :--- | :--- | :--- | :--- |
| Hierarchy | `hierarchy` | `sootup_hierarchy` | `target_class`, `[target_method]` | Superclasses, interfaces, subclasses/implementers grouped under `Declaring outer files/classes:`, annotating `[declares <targetMethod>]` on both overriding subclasses **and** declaring superclasses/interfaces. |
| Invocations | `find-invocations` | `sootup_find_invocations` | `target_method`, `[target_class="*"]`, `[scope_class]`, `[signature_filter]` | Scans `InvokableStmt` across application classes (walking both subtypes and declaring superclasses/interfaces of `target_class`), emitting `Containers summary:` and `Container sites overview:` (annotating anonymous/inner sites with `(via outerFactoryMethod)`). |
| Allocations | `find-allocations` | `sootup_find_allocations` | `target_class`, `[scope_class]` | Scans `JNewExpr` across application classes (and subtypes) to locate factory instantiation sites grouped by outer container. |
| Method IR | `inspect-method` | `sootup_inspect_method` | `target_class`, `target_method`, `[include_inner]` | Disassembles bytecode into Jimple 3-address IR with `[Line N]` source line numbers, declaring class, and outer class. Set `include_inner=true` on an outer class to inspect nested/anonymous `$*` classes in one call. |
| Call Graph | `callgraph` | `sootup_callgraph` | `algorithm` (`cha`\|`rta`\|`spark`), `entry_class`, `entry_method`, `return_type`, `[param_types]` | Constructs interprocedural call graph from entry method and reports outgoing/incoming edges. |

**Dependency-JAR Isolation (`SafeTypeHierarchy`):** Inside `SootUpAnalyzer`, hierarchy resolution (`SafeTypeHierarchy`) indexes application `.class` directories (`applicationClassNames`) and resolves superclasses/interfaces lazily via `safeGetClass(...)`, avoiding SootUp's global `ViewTypeHierarchy` `view.getClasses()` scan across dependency JARs (which can throw ASM `IndexOutOfBoundsException` on third-party dependency bytecode, e.g., Lombok's 20 dep JARs, and break subsequent MCP calls in the session).

Two execution transports share this exact analyzer core:
- **`SootUpAnalyzer --batch` (Condition B):** Reads tab-delimited commands (`mode\targ1\targ2...`) on `stdin`, writes output followed by `__SOOTUP_END__` on `stdout`, reusing one initialized `JavaView` across all queries.
- **`SootUpMcpServer` (Condition C):** JSON-RPC 2.0 `stdio` server handling `initialize` (`protocolVersion: "2024-11-05"`, `initializationOptions`), `notifications/initialized`, `tools/list`, and `tools/call` with per-target `ConcurrentHashMap` caching.

### 5.3 Stage 1B: The Three Experimental Conditions (A, B, C)
All three agents share `max_tool_iterations = 30` (from `config.yaml` via `cli.get_agent`), `LLMGateway` (`temperature = 0.0`), [`BaseAgent.extract_json_diagnosis`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/llm_augmentation/agents/base_agent.py#L68-L130) (stripping JS comments/trailing commas with regex fallback), and the four sandboxed [`SourceToolsExecutor`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/llm_augmentation/tools/source_tools.py#L88-L323) tools (`search_source_code`, `read_source_file`, `find_files`, `list_directory`) running on the clean `cache_dir/src/` tree:

1. **Condition A (`ConditionAAgent`) — Source-Only Baseline** ([condition_a_agent.py](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/llm_augmentation/agents/condition_a_agent.py)):
   - Receives `task.repo`, `task.base_commit`, `task.problem_statement`, and `SOURCE_TOOLS` only.
   - Stops as soon as the model returns text with no tool calls (or requests final JSON if all `max_iterations` finish).

2. **Condition B (`ConditionBAgent`) — Ahead-of-Time Static Injection** ([condition_b_agent.py](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/llm_augmentation/agents/condition_b_agent.py)):
   - **Zero MCP dependency.** Checks `datasets/precomputed_facts/{repo_slug}/{instance_id}.txt` + `.meta.json` (`FACTS_CACHE_SCHEMA_VERSION = 4`).
   - Validates `schema_version`, `task_id`, `base_commit`, `verified_head_commit`, `manifest_sha256`, and `facts_sha256` (pass `-r` / `--refresh-facts` to force regeneration).
   - On cache miss, [`_identify_target_elements`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/llm_augmentation/agents/condition_b_agent.py#L638-L760) maps production Java classes in `src/` and extracts repo-agnostic targets (top 4 classes, top 4 non-accessor methods, top 4 explicit `Class.method(Arg)` specs) from explicit FQCNs, `Class.method(...)` / `Class#method` calls, `@annotation` / `pkg.annotation` tokens (mapped to repo-local `Tag` / `HandleTag` / `TagHandler` classes), CamelCase stems, and spaced CamelCase phrases—prioritizing repo-local production classes ahead of external JDK classes.
   - Opens one [`SootUpBatchSession`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/llm_augmentation/mcp/sootup_runner.py#L144-L169) and queries with tiered block budgets so Jimple bodies cannot crowd out structural summaries:
     - Up to 3 `hierarchy` blocks (capped at `28` lines each, auto-adding up to 2 discovered local superclasses/interfaces)
     - Up to 8 `find-invocations` blocks (`36` lines each for explicit specs & global `*` method queries + up to 3 1-hop helper targets and up to 2 intra-class wrapper expansions at `30` lines each)
     - Up to 2 `find-allocations` blocks (`18` lines each)
     - Up to 4 `inspect-method` Jimple slices (`16` lines each)
     - Final prompt block capped at `400` lines total, injected under `### Deterministic Static Analysis Facts (SootUp Bytecode Extractor):` alongside `SOURCE_TOOLS`.

3. **Condition C (`ConditionCAgent`) — Active On-Demand SootUp MCP** ([condition_c_agent.py](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/llm_augmentation/agents/condition_c_agent.py)):
   - Opens `McpClient(repo_context=repo_context)` exposing `SOOTUP_TOOLS + SOURCE_TOOLS`.
   - Normalizes minor model tool typos (`soothup_*` -> `sootup_*`), injects `target_dir` when omitted, and appends an `[Analysis Tip]` if the model inspects multiple anonymous inner `$` classes sequentially instead of using `sootup_find_invocations`.
   - **Verification guardrails inside the ReAct loop ([`condition_c_agent.py`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/llm_augmentation/agents/condition_c_agent.py#L230-L315)):**
     - **SootUp enforcement gate:** If the model tries to conclude with zero `sootup_*` calls, sends a `MANDATORY` prompt enforcing SootUp consultation.
     - **Surfaced companion-container gate (`need_companion_check`):** Tracks outer container stems surfaced by `sootup_find_invocations` / `sootup_find_allocations` (`Containers summary:`, `Container sites overview:`); if unchecked companion containers (`unchecked_companions`) were omitted from `localized_files` and not yet inspected (`read_source_file` / `sootup_inspect_method`), prompts one `CROSS-FILE VERIFICATION STEP` (and warns against an overly narrow `signature_filter` hiding sibling overloads).
     - **Single-file invocation audit (`need_inv_query`):** If still single-file with zero `sootup_find_invocations` / `sootup_find_allocations` calls, triggers one cross-file invocation audit prompt before accepting the JSON diagnosis.

### 5.4 Stage 1C: Localization Evaluation (`PatchParser` & `MetricsCalculator`)
- [`PatchParser.parse`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/llm_augmentation/evaluation/patch_parser.py#L120-L150+) classifies diff paths into `production_java`, `test`, `documentation`, or `other`. Only `production_java` hunks count as ground truth (`F_gold`, `M_gold`, `L_gold`).
- [`MetricsCalculator.compute`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/llm_augmentation/evaluation/metrics.py#L158-L262) compares predicted outputs by normalized basename:
  - `file_recall`, `file_precision`, `file_f1`, `exact_file_match`
  - `method_hit` (case-insensitive short method name intersection)
  - `min_line_distance`, `exact_line_hit`
  - `fault_window_localized`: `exact_file_match and (method_hit or exact_line_hit or min_line_distance <= 25)` (legacy property alias: `patch_resolved`)
  - Note on current implementation: `metrics.py` line 184 currently computes `exact_file_match = (len(missed_base) == 0 and len(matched_base) == total_gold)` without checking `len(spurious_base) == 0`.

### 5.5 Stage 2: Scoped Patch Synthesis & Container Compile Verification
Implemented in [`PatchSynthesizer`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/llm_augmentation/repair/patch_synthesizer.py). Enabled via `--with-repair` or `--swebench-eval`.

1. **Strict Base-Commit Scoping (`create_session`):**
   - Loads file contents exclusively from `base_commit` blobs (via `git show` or `src/` cache) for Stage-1 `localized_files` (`_load_localized_sources`, with unique-basename fallback strictly inside `repo_path`).
   - Builds `Localized line anchors:` (showing target lines + nearest enclosing signature) and `±110`-line windows (`_read_raw_window`, or top `450` lines if no lines localized).
   - Never accesses `test_patch` or non-localized files (`apply_search_replace_edits` explicitly skips any edit targeting a non-localized file).

2. **Search/Replace Diff Generation & Fail-Fast Guards (`run_round`):**
   - Requests strict JSON `{"edits": [{"file", "search", "replace"}]}`.
   - Matches each `search` block verbatim (`str.replace(..., 1)`), or via indentation-tolerant line-sequence fallback (`_replace_stripped_lines`).
   - **Fail-fast before Docker:** If JSON fails (`invalid_json`), nothing matches (`no_search_match`), **or any edit in a multi-edit batch fails to match** (`partial_search_match`), immediately retries with the unmatched warnings up to `1 + max_compile_retries` before wasting a Docker compile cycle.
   - Builds a clean unified diff in a temporary git directory (`build_git_diff`).

3. **Containerized Compile, Style & Unpatched Baseline Regression Check (`_run_container_compile_check`):**
   - Lazily starts one container named `llm_aug.compile.<instance_id>.<condition>.<ts>` (kept open via `keep_container_open=True` / `tail -f /dev/null` across all Stage-3 verification retries so the **same warm compile container** is reused immediately whenever Stage 3 triggers a new repair round, then stopped in `finally`). Note that this container never receives `test_patch`.
   - Inside `/testbed`: captures `/tmp/_container_env.patch` once, resets to `base_commit`, reapplies `_container_env.patch`, runs `git apply --verbose /tmp/candidate.patch`, scopes `-pl <modules>` for Maven builds (`./mvnw`, `mvnd`, `mvn`, offline `-o` -> `-o -am` -> online fallback) or `./gradlew testClasses` / `ant compile`.
   - **Multi-compiler error extraction (`_format_compile_error_lines`):** Extracts actionable compiler error blocks with `[i-1 .. i+5]` context across **ECJ / Ant** (`\d+\. ERROR in ...`), **javac** (`*.java:\d+: error:`), **Maven** (`[ERROR]`), and **Gradle** (`Task :... FAILED`) so retries receive the exact type/method diagnostic instead of a bare `BUILD FAILED` line.
   - Discovers up to `4` stem-matched existing `base_commit` test classes (`*Test.java` / `Test*.java` under `*/test/*`) and runs targeted smoke tests (`timeout 180`).
   - **Unpatched `base_commit` regression diffing (`exit 99` -> `_has_new_baseline_regressions`):** If patched baseline tests exit non-zero, runs (and caches per `MODULES|TEST_CLASSES` inside `/tmp/_unpatched_*`) the exact same test command on unpatched `base_commit`, normalizing failing `ClassName.methodName` IDs. Pre-existing `base_commit` test failures or identical missing offline test-runner failures pass cleanly (`return True, ""`); only **newly introduced regressions** trigger a Stage-2 compile retry.

### 5.6 Stage 3: Official SWE-bench Docker Verification & Dual-Metric Retries
Implemented in [`SweBenchRunner`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/llm_augmentation/evaluation/swebench_runner.py) and [`PatchSynthesizer.synthesize_with_verification`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/llm_augmentation/repair/patch_synthesizer.py#L422-L610). Enabled via `--swebench-eval` (implies `--with-repair`).

#### Two-Container Lifecycle During `--swebench-eval` (`llm_aug.compile.*` vs. `sweb.eval.*`)
During `--swebench-eval`, Docker Desktop displays two SWE-bench image containers:
- **`llm_aug.compile.<id>.<cond>.<ts>` (Stage 2, ours):** Holds `base_commit` + candidate `model_patch` **without `test_patch`**; parked idle (`tail -f /dev/null`) while Stage 3 scores Attempt 1 so verification retries (Attempts 2–3) can compile-check revised patches without container startup overhead. Cleaned up automatically when `synthesize_with_verification` exits.
- **`sweb.eval.<id>.<run_id>` (Stage 3, official `swebench` harness):** Created fresh for each verification attempt (`<id>_cond_<C>[_v2|_v3]_<ts>`), applies **both** `model_patch` and the benchmark's `test_patch`, executes all `FAIL_TO_PASS` and `PASS_TO_PASS` tests, writes logs/`report.json`, and removes itself once scoring completes.

1. **Docker Image Resolution & Harness Execution (`run_evaluation`):**
   - Resolves image name via `task.image` fast-path (or cached `make_test_spec` lookup in `_image_name_cache`), pre-pulls `linux/amd64`, exports `scratch/swebench_runs/{instance_id}_{model_label}_pred.jsonl`, clamps `--max_workers`, and runs:
     ```bash
     <swebench_python> -m swebench.harness.run_evaluation \
       --dataset_name <dataset_name> \
       --split test \
       --instance_ids <instance_id> \
       --predictions_path <pred_jsonl> \
       --max_workers <workers> \
       --timeout <timeout> \
       --run_id <instance_id>_cond_<C>[_v2|_v3]_<timestamp> \
       --report_dir scratch/swebench_runs/swebench_reports
     ```
   - Parses `scratch/swebench_runs/logs/run_evaluation/<run_id>/<model_label>/<instance_id>/report.json` + sibling `test_output.txt`.

2. **Dual-Metric Retry Loop (`Pass@1` vs. `Verified@K`):**
   - **Attempt 1 (`v_attempt = 1`):** Pure zero-oracle result stored in `initial_swebench_resolved`, `initial_f2p_*`, `initial_p2p_*`.
   - **Attempts `2 .. 1 + max_verification_retries`** (runs only if Attempt 1 did not resolve, patch was non-empty, and failure was not an unrecoverable infra error such as missing `swebench` env or Docker pull failure):
     - Reads `test_output.txt`, slices **strictly** between `>>>>> Start Test Output` and `>>>>> End Test Output` via [`extract_test_output_section`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/llm_augmentation/evaluation/swebench_runner.py#L272-L288) (never exposes `git apply test_patch` output).
     - Builds feedback via [`build_verification_feedback`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/llm_augmentation/evaluation/swebench_runner.py#L291-L404) (`max_lines=45`):
       - **`sanitized` (default):** Includes patch-apply status, `F2P`/`P2P` counts, failing test names, exception classes, non-assertion stack frames, and line numbers, while **redacting** `expected:` / `but was:` / `value of:` literals and `AssertionError` / `ComparisonFailure` expectation strings.
       - **`full`:** Includes the unfiltered Surefire/Maven/Gradle failure lines and assertion expectation strings from after `>>>>> Start Test Output`.
     - Appends the `Previous patch that was evaluated` unified diff + verification feedback to the ongoing `RepairSession` conversation, instructing the LLM to keep needed edits and revise against unpatched `base_commit` `orig_contents`. Stops early as soon as `resolved == True` (and stops the reused compile container in `finally`).

3. **Persisted Outputs per Task Condition:**
   - `{output_dir}/{task_id}_cond_{C}_report.md` (RQ1, RQ2, RQ1b, Step-by-step tool trace, LLM diagnosis JSON, Stage-2 Repair Attempts table + prompts/patches/errors, Stage-3 Verification Attempts table + feedback + evaluated patches, Turn-1 prompts)
   - `{output_dir}/{task_id}_cond_{C}_eval.json` (`EvaluationReport.to_dict()`)
   - `{output_dir}/{task_id}_cond_{C}_trace.json` (Stage-1 prompts/traces + `patch_synthesis` + `swebench_evaluation` + `verification_attempts`)
   - `{output_dir}/{task_id}_cond_{C}_patch.diff` and `{output_dir}/{task_id}_cond_{C}_pred.jsonl` (when `--with-repair` or `--swebench-eval`)
   - `{output_dir}/{task_id}_condition_comparison.md` (written by `cli compare`)

---

## 6. Complete CLI, Script, Docker & Test Command Reference

Assume your working directory is `/Volumes/BrainStorm/Github/Thesis/llm-augmentation` and Docker Desktop is running:

```bash
# Set Python interpreter (must have project deps; use the swebench venv directly or pass --swebench-python)
PY=/Volumes/BrainStorm/Github/SootUp-Store/swebench-thesis/venv/bin/python
# Or if running from system/repo Python + separate swebench venv:
# PY=python3
# SBPY=/Volumes/BrainStorm/Github/SootUp-Store/swebench-thesis/venv/bin/python
```

### 6.1 `compare` — Run Conditions A, B, and C on One Task
```bash
# Full end-to-end (Stage 1 FL + Stage 2 scoped repair + Stage 3 SWE-bench, default sanitized feedback & retries=2)
"$PY" -m llm_augmentation.cli compare -t google__gson-2158 --swebench-eval

# Compare with explicit swebench Python, full assertion feedback, and 1 verification retry
"$PY" -m llm_augmentation.cli compare -t google__gson-2479 \
  --swebench-eval \
  --swebench-python "$PY" \
  --verification-feedback full \
  --swebench-retries 1

# Pass@1 only (zero Stage-3 feedback retries)
"$PY" -m llm_augmentation.cli compare -t google__gson-2311 \
  --swebench-eval \
  --swebench-retries 0

# Force regenerate Condition B SootUp facts (-r) on a multi-module repo + override model & output dir
"$PY" -m llm_augmentation.cli compare -t apache__druid-14136 \
  -r \
  --swebench-eval \
  --compile-retries 2 \
  -m gpt-oss-120b \
  -o results/comparisons/apache__druid/apache__druid-14136

# Localization + Stage-2 patch synthesis & container compile check ONLY (no Stage-3 SWE-bench)
"$PY" -m llm_augmentation.cli compare -t google__gson-1014 --with-repair

# Pure Stage-1 Fault Localization comparison ONLY (fastest baseline)
"$PY" -m llm_augmentation.cli compare -t google__gson-1014

# Override target/classes bytecode directories explicitly (comma-separated)
"$PY" -m llm_augmentation.cli compare -t apache__druid-14136 \
  --target-dir path/to/processing/target/classes,path/to/server/target/classes
```

### 6.2 `run` — Execute a Single Condition on One Task
```bash
# Run Condition C only and write directly into an existing comparison folder (without re-running A or B)
"$PY" -m llm_augmentation.cli run -c C -t google__gson-1100 \
  --swebench-eval \
  -o results/comparisons/google__gson/google__gson-1100

# Run Condition B standalone into default results/single_runs/cond_B/google__gson-2158 (refreshing facts)
"$PY" -m llm_augmentation.cli run -c B -t google__gson-2158 -r --with-repair

# Run Condition A Stage-1 localization only
"$PY" -m llm_augmentation.cli run -c A -t apache__druid-13704
```

### 6.3 `benchmark` — Sequential Single-Condition Batch Sweep
*(Note: [`handle_benchmark`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/llm_augmentation/cli.py#L425-L475) currently runs Stage-1 localization & evaluation across a dataset file; use [`scripts/run_all_comparisons.py`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/scripts/run_all_comparisons.py) for multi-task sweeps with `--with-repair` / `--swebench-eval`.)*
```bash
"$PY" -m llm_augmentation.cli benchmark \
  -d datasets/gson_tasks.json \
  -c C \
  --limit 2 \
  --timeout-per-task 600 \
  -o results/benchmarks/gson/cond_C
```

### 6.4 `tools` — Direct Interactive SootUp MCP Queries (Inside Java 17 Container)
```bash
CACHE=workspace/task_cache/google__gson/google__gson-2158/796193d0326a2f44bc314bf24262732ea3e64014/classes/gson/target/classes

# 1. Class/interface hierarchy (highlighting subclasses declaring target method)
"$PY" -m llm_augmentation.cli tools hierarchy \
  --target-class com.google.gson.TypeAdapter \
  --target-dir "$CACHE"

# 2. Global or scoped method invocations (`--target-class` defaults to/accepts '*' via analyzer)
"$PY" -m llm_augmentation.cli tools find-invocations \
  --target-class com.google.gson.Gson \
  --target-method doubleAdapter \
  --target-dir "$CACHE"

# 3. Object allocation sites (JNewExpr)
"$PY" -m llm_augmentation.cli tools find-allocations \
  --target-class com.google.gson.TypeAdapter \
  --scope-class com.google.gson.Gson \
  --target-dir "$CACHE"

# 4. Method bytecode to Jimple IR
"$PY" -m llm_augmentation.cli tools inspect-method \
  --target-class com.google.gson.Gson \
  --target-method doubleAdapter \
  --target-dir "$CACHE"

# 5. Interprocedural call graph (cha | rta | spark)
"$PY" -m llm_augmentation.cli tools callgraph \
  --algorithm cha \
  --entry-class com.google.gson.Gson \
  --entry-method toJson \
  --return-type java.lang.String \
  --target-dir "$CACHE"
```

### 6.5 Batch Comparison Scripts (`scripts/`)
```bash
# Run 3-condition comparison across all tasks in a repo (or dataset) with Stage 2 + Stage 3,
# then automatically generate results/comparisons/{repo_slug}/{repo_prefix}_combined_condition_comparison.md
"$PY" scripts/run_all_comparisons.py --repo gson --swebench-eval
"$PY" scripts/run_all_comparisons.py --dataset datasets/druid_tasks.json --with-repair --swebench-eval

# Limit to first N tasks and pass custom verification flags
"$PY" scripts/run_all_comparisons.py --repo gson --limit 3 \
  --swebench-eval --swebench-retries 2 --verification-feedback sanitized

# Regenerate combined markdown matrix only from existing *_eval.json & *_condition_comparison.md files
"$PY" scripts/generate_combined_report.py --repo google__gson
"$PY" scripts/generate_combined_report.py --repo apache__druid
```

### 6.6 Maintenance, SootUp Build, Test Suite & Docker Inspection
```bash
# Rebuild Java 17 SootUp analyzer & target/libs/ after editing Java sources
cd sootup_engine && mvn -o compile && cd ..

# Run full fast unit & isolation test suite (skips live Docker integration check)
"$PY" -m pytest -v -k "not live_dockerized"

# Run targeted Stage-2 / Stage-3 / evaluation / Phase-2 suites
"$PY" -m pytest -v \
  tests/test_patch_synthesizer_and_swebench.py \
  tests/test_evaluation_engine.py \
  tests/test_phase2_docker_sootup.py \
  -k "not live_dockerized"

# Run EVERY test across all 11 test files (including live Docker SootUp execution)
"$PY" -m pytest -v

# Check Docker status, VM memory/architecture, and clean up orphaned containers if a run was killed
docker info --format 'Arch={{.Architecture}} OS={{.OSType}} Mem={{.MemTotal}} CPUs={{.NCPU}}'
docker ps -a --format '{{.Names}}\t{{.Status}}'
docker ps -a --format '{{.Names}}' | grep -E '^(llm_aug\.|sweb\.eval\.)' | xargs -r docker rm -f
```

---

## 7. Verification & Test Evidence on Disk

To audit and prove that both framework unit tests and Dockerized Java benchmark tests execute properly end-to-end, inspect the two layers of evidence persisted in the repository.

### 7.1 Automated Pytest Suite Inventory (`50 Tests` Across `11 Files`)
Latest verified full run (with Docker daemon active and `sootup_engine` compiled via `mvn -o compile`): **`50 passed in 24.33s`**, zero failures, zero skips.

| Test Module | Tests | Verified Scope |
| :--- | :---: | :--- |
| [`test_agents.py`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/tests/test_agents.py) | 4 | JSON diagnosis extraction, Condition A/C ReAct loops, smart cross-file reflection gates |
| [`test_benchmark_and_patch.py`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/tests/test_benchmark_and_patch.py) | 5 | Task loading, `PatchParser` hunk/classification on `gson` & `druid`, `RepoManager` |
| [`test_condition_b_cache_phase3.py`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/tests/test_condition_b_cache_phase3.py) | 3 | Condition B schema validation, stale cache rejection, live fact regeneration on `google__gson-2158` |
| [`test_evaluation_engine.py`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/tests/test_evaluation_engine.py) | 1 | Condition A vs. C metric computation (`MetricsCalculator`) |
| [`test_isolation_and_build_systems_phase4.py`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/tests/test_isolation_and_build_systems_phase4.py) | 4 | Immutable cache isolation, manifest tamper checks, build scripts (`mvnw`, `gradlew`, `ant`) |
| [`test_mcp.py`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/tests/test_mcp.py) | 1 | Live Docker JSON-RPC 2.0 MCP handshake + tool execution on `sootup_engine` |
| [`test_patch_synthesizer_and_swebench.py`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/tests/test_patch_synthesizer_and_swebench.py) | 11 | Search/replace edits, compile retries, ECJ/javac error extraction, `test_patch` stripping, baseline regression diffing, `Pass@1` / `Verified@K` accounting |
| [`test_phase2_docker_sootup.py`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/tests/test_phase2_docker_sootup.py) | 3 | RO mount mapping, clean source tools, live Docker SootUp MCP & Condition B on `google__gson-2158` |
| [`test_repo_manager_phase1.py`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/tests/test_repo_manager_phase1.py) | 4 | All 43 task Docker metadata presence, build detection, manifest reuse, zero `.complete` on failure |
| [`test_sootup_multifile_agnostic.py`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/tests/test_sootup_multifile_agnostic.py) | 8 | Repo-agnostic prompt/schema guards, `@annotation`/`Handle*` prioritization, multi-file SootUp grouping & filters |
| [`test_source_tools.py`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/tests/test_source_tools.py) | 6 | Schemas and execution of `search_source_code`, `read_source_file`, `find_files`, `list_directory` |

### 7.2 Raw Per-Task Container Test Execution Logs (Stage 2 & Stage 3 Proof)
For every `--swebench-eval` run, exact container execution evidence is saved to disk across two directories:

1. **Official SWE-bench Harness Per-Run Directory** (`scratch/swebench_runs/logs/run_evaluation/<run_id>/<model_label>/<instance_id>/`):
   - `eval.sh`: Exact shell command run inside the `sweb.eval.*` Docker container (`git apply`, build/test runner invocation).
   - `patch.diff`: Exact candidate patch scored in that attempt.
   - `test_output.txt`: Full raw JUnit / Surefire / Gradle / Ant test log (`>>>>> Start Test Output` ... `>>>>> End Test Output`).
   - `report.json`: Machine-verifiable per-test-method results listing every test under `tests_status.FAIL_TO_PASS.{success,failure}` and `tests_status.PASS_TO_PASS.{success,failure}`.
   - `run_instance.log`: Container start, patch application, timeout/exit status, and cleanup log.

2. **Aggregated Experiment Reports & Traces** (`results/comparisons/{repo_slug}/{task_id}/`):
   - `{task_id}_cond_{C}_report.md` & `_trace.json`: Records every Stage-2 compile attempt (`compile_checked`, `compile_passed`, compiler error output) and every Stage-3 verification attempt (`verification_attempts`), separating `Initial SWE-bench Resolved (Pass@1)` from final `SWE-bench Resolved`.
   - `{repo_prefix}_combined_condition_comparison.md`: Cross-task matrix aggregating all metrics.

**Quick Inspection Commands & Recorded Benchmarks on Disk:**
```bash
# Inspect exact executed F2P/P2P test names & pass/fail counts from a real Stage-3 run
cat scratch/swebench_runs/logs/run_evaluation/reactivex__rxjava-7597_cond_C_1797452733/*/*/report.json

# View raw container JUnit/Gradle/Maven/Ant test runner log
sed -n '1,120p' scratch/swebench_runs/logs/run_evaluation/reactivex__rxjava-7597_cond_C_1797452733/*/*/test_output.txt
```

- **`google/gson` 9-Task Suite ([`google_gson_combined_condition_comparison.md`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/results/comparisons/google__gson/google_gson_combined_condition_comparison.md)):** Condition B & C achieved **`9/9 (100.0%)` SWE-bench Resolved** (`20/20` `FAIL_TO_PASS`, `18/18` `PASS_TO_PASS`; Pass@1 `6/9 = 66.7%`) vs. Condition A **`7/9 (77.8%)`** (`17/20` F2P, `10/18` P2P; Pass@1 `5/9 = 55.6%`).
- **`reactivex__rxjava-7597` ([`reactivex__rxjava-7597_cond_C_report.md`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/results/comparisons/reactivex__rxjava/reactivex__rxjava-7597/reactivex__rxjava-7597_cond_C_report.md)):** Resolved on **Pass@1** (`1/1` F2P `innerOnSubscribeOuterCancelRace`, `56/56` P2P) across Conditions A, B, and C (verified by Gradle inside `sweb.eval.*`: `58 tests, 57 passed, 0 failed, 1 skipped` in [`test_output.txt`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/scratch/swebench_runs/logs/run_evaluation/reactivex__rxjava-7597_cond_C_1797452733/gpt-oss-120b-cond-C/reactivex__rxjava-7597/test_output.txt) and [`report.json`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/scratch/swebench_runs/logs/run_evaluation/reactivex__rxjava-7597_cond_C_1797452733/gpt-oss-120b-cond-C/reactivex__rxjava-7597/report.json)).
- **`projectlombok__lombok-2792` ([`projectlombok__lombok-2792_condition_comparison.md`](file:///Volumes/BrainStorm/Github/Thesis/llm-augmentation/results/comparisons/projectlombok__lombok/projectlombok__lombok-2792/projectlombok__lombok-2792_condition_comparison.md)):** Condition C achieved `100%` File Recall/Precision, `Container Compile Pass: ✅ Yes`, and **`300/300` P2P** (`0/1` F2P) using `15` tool calls (`13` Source, `2` MCP).

---

## 8. Practical Operational Notes & Troubleshooting

1. **Docker Desktop `⚠️ AMD64` Warning on Apple Silicon:**
   Even with Apple Rosetta enabled (`--rosetta` in Docker Desktop Virtualization), Docker Desktop displays `⚠️ AMD64` on `sweb.eval.x86_64.*` and `llm_aug.compile.*` containers because SWE-bench task images are built for `linux/amd64`. Verify Rosetta and CPU/RAM allocation with `docker info` rather than removing `--platform linux/amd64`.
2. **`P2P` Shown as `0/0 (none in task)`:**
   Several SWE-bench Multilingual Java tasks (e.g., `google__gson-1014`, `google__gson-2024`) contain `FAIL_TO_PASS` test targets only and `PASS_TO_PASS = []`. `MarkdownReporter` displays `0/0 (none in task)` instead of implying a missing run.
3. **Pre-existing `base_commit` Test Failures vs. Compiler Failures in Stage 2:**
   Older commits (e.g., `google__gson-2311` with Error Prone, or historical Surefire plugin resolution issues) can fail baseline `mvn test` in Stage 2 even when `test-compile` succeeded. `_has_new_baseline_regressions` diffs patched vs. cached unpatched `base_commit` test output so identical runner/pre-existing failures do not cause false Stage-2 retries, whereas actual `compile_failed` / Checkstyle / Error Prone errors still trigger targeted repair retries.
4. **`sanitized` vs. `full` Feedback Tradeoffs:**
   Some tasks assert exact unstated exception strings in `test_patch` (for example `google__gson-2479` checking `"Cannot override built-in adapter for class java.lang.Object"`). Under default `sanitized` feedback, assertion string literals are intentionally redacted to preserve blind evaluation integrity; `--verification-feedback full` lets you run controlled feedback ablation studies while still withholding `test_patch` source diffs.
5. **Rebuilding Stale Task or Condition B Caches:**
   - Remove `workspace/task_cache/<repo_slug>/<instance_id>/<base_commit>` (or invoke `RepoManager.prepare_repo_for_task(..., force_rebuild=True)`) if a Docker image or `manifest.json` changed.
   - Pass `-r` / `--refresh-facts` on `run` or `compare` to bypass `datasets/precomputed_facts/{repo_slug}/{instance_id}.meta.json` (`FACTS_CACHE_SCHEMA_VERSION = 4`).
