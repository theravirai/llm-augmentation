# CLI Reference Manual

The framework provides a unified Command-Line Interface (CLI) accessible via:
```bash
python3 -m llm_augmentation.cli <subcommand> [options]
```
Or via the entrypoint script if installed with `pip install -e .`:
```bash
llm-aug <subcommand> [options]
```

---

## 1. Overview of Subcommands

| Subcommand | Purpose | Key Flags | Primary Output |
| :--- | :--- | :--- | :--- |
| **`run`** | Executes fault localization on a single benchmark task under a specific condition. | `-c [A\|B\|C]`, `-t <task_id>` | Task Markdown report (`*_report.md`), JSON metrics (`*_eval.json`), and trajectory trace (`*_trace.json`). |
| **`benchmark`** | Runs unattended batch evaluation across an entire dataset file. | `-d <dataset.json>`, `-c [A\|B\|C]` | Aggregated summary report (`*_summary.md`), batch JSON (`*_summary.json`), and per-task traces. |
| **`compare`** | Executes Conditions A, B, and C sequentially on the same task. | `-t <task_id>`, `--target-dir <dir>`, `-r` | Side-by-side comparative table (`results/comparisons/<repo_slug>/<task_id>/*_condition_comparison.md`), individual condition reports, and traces. |
| **`tools`** | Directly executes SootUp static analysis primitives via MCP for debugging. | `<tool_name>`, `--target-dir <dir>` | Formatted Jimple IR / hierarchy facts printed to stdout. |

---

## 2. Subcommand: `run`

Executes fault localization on an individual task instance. Automatically checks out the target repository to `task.base_commit` and verifies the full 40-character commit hash before execution.

### Syntax
```bash
python3 -m llm_augmentation.cli run -c <CONDITION> -t <TASK_ID> [options]
```

### Options & Arguments
| Option | Short | Type | Default | Description |
| :--- | :--- | :--- | :--- | :--- |
| `--condition` | `-c` | Choice (`A`, `B`, `C`) | *Required* | Experimental condition to evaluate. |
| `--task` | `-t` | String | *Required* | SWE-Bench instance ID (e.g. `google__gson-2158`). |
| `--model` | `-m` | String | `gpt-oss-120b` | LLM model identifier. |
| `--dataset` | `-d` | Path | `None` | Optional specific dataset JSON to load from. |
| `--output-dir` | `-o` | Path | `results/single_runs/cond_<C>/<task_id>` | Directory where evaluation logs, reports, and traces are saved. |
| `--target-dir` | | Path | `None` | Path to compiled bytecode (`target/classes`). Overrides auto-detection. |
| `--refresh-facts` | `-r` | Flag | `False` | Force re-extraction of precomputed static facts for Condition B (bypasses cache in `datasets/precomputed_facts/`). |
| `--with-repair` | | Flag | `False` | Synthesize candidate bug-fix patches scoped to Stage-1 localized files and export SWE-bench `.jsonl`. |
| `--compile-retries` | | Integer | `2` (from config) | Max container compile/Checkstyle feedback retries during Stage-2 patch synthesis. |
| `--swebench-eval` | | Flag | `False` | Run official SWE-bench Docker F2P/P2P harness on synthesized patches (implies `--with-repair`). |
| `--swebench-python` | | Path | `None` | Optional path to Python interpreter with `swebench` installed. |
| `--swebench-retries` | | Integer | `2` (from config) | Max Stage-3 SWE-bench verification retries using feedback (Attempt 1 stays zero-oracle; retries track dual metrics). |
| `--verification-feedback` | | Choice (`sanitized`, `full`) | `sanitized` | Stage-3 failure feedback mode sent to LLM on verification retries (`sanitized` redacts assertion literals; neither exposes `test_patch`). |

### Concrete Examples

#### 1. Baseline Run (Condition A - Source Only)
```bash
python3 -m llm_augmentation.cli run \
  -c A \
  -t google__gson-2158
```

#### 2. Passive Static Injection Run (Condition B)
```bash
python3 -m llm_augmentation.cli run \
  -c B \
  -t google__gson-2158
```

#### 3. Active On-Demand MCP Run (Condition C)
```bash
python3 -m llm_augmentation.cli run \
  -c C \
  -t google__gson-2158 \
  --model gpt-oss-120b
```

#### 4. Explicit Bytecode Directory Override
```bash
python3 -m llm_augmentation.cli run \
  -c C \
  -t google__gson-2158 \
  --target-dir workspace/gson/gson/target/classes
```

---

## 3. Subcommand: `benchmark`

Runs unattended, automated evaluation over a dataset file containing multiple task instances without human intervention. Automatically switches repository state for each task.

### Syntax
```bash
python3 -m llm_augmentation.cli benchmark -d <DATASET_FILE> -c <CONDITION> [options]
```

### Options & Arguments
| Option | Short | Type | Default | Description |
| :--- | :--- | :--- | :--- | :--- |
| `--dataset` | `-d` | Path | *Required* | Path to task dataset JSON (e.g. `datasets/gson_tasks.json`). |
| `--condition` | `-c` | Choice (`A`, `B`, `C`) | *Required* | Experimental condition to evaluate across all tasks. |
| `--model` | `-m` | String | `gpt-oss-120b` | LLM model identifier. |
| `--output-dir` | `-o` | Path | `results/benchmarks/<dataset>/cond_<C>` | Directory to store summary tables and task logs. |
| `--timeout-per-task` | | Integer | `300` | Per-task execution budget in seconds. |
| `--limit` | | Integer | `None` | Max number of tasks to execute (useful for dry runs). |
| `--refresh-facts` | `-r` | Flag | `False` | Force re-extraction of precomputed static facts for Condition B (bypasses cache in `datasets/precomputed_facts/`). |
| `--with-repair` | | Flag | `False` | Synthesize candidate bug-fix patches scoped to Stage-1 localized files and export SWE-bench `.jsonl`. |
| `--compile-retries` | | Integer | `2` (from config) | Max container compile/Checkstyle feedback retries during Stage-2 patch synthesis. |
| `--swebench-eval` | | Flag | `False` | Run official SWE-bench Docker F2P/P2P harness on synthesized patches (implies `--with-repair`). |
| `--swebench-python` | | Path | `None` | Optional path to Python interpreter with `swebench` installed. |
| `--swebench-retries` | | Integer | `2` (from config) | Max Stage-3 SWE-bench verification retries using feedback (Attempt 1 stays zero-oracle; retries track dual metrics). |
| `--verification-feedback` | | Choice (`sanitized`, `full`) | `sanitized` | Stage-3 failure feedback mode sent to LLM on verification retries (`sanitized` redacts assertion literals; neither exposes `test_patch`). |

> [!NOTE]
> Tasks are executed sequentially per dataset run with automated repository checkout and timeout protection.

### Concrete Examples

#### 1. Quick Verification Dry-Run (First 2 tasks)
```bash
python3 -m llm_augmentation.cli benchmark \
  -d datasets/gson_tasks.json \
  -c C \
  --limit 2
```

#### 2. Full Benchmark Evaluation (Gson - Condition C)
```bash
python3 -m llm_augmentation.cli benchmark \
  -d datasets/gson_tasks.json \
  -c C \
  --timeout-per-task 600
```

#### 3. Full Benchmark Evaluation (Druid - Condition A Baseline)
```bash
python3 -m llm_augmentation.cli benchmark \
  -d datasets/druid_tasks.json \
  -c A
```

---

## 4. Subcommand: `compare`

Runs Conditions A, B, and C sequentially on the same task instance on the verified base commit, producing an aligned comparative Markdown table, individual condition reports, and complete turn-by-turn trajectory traces.

### Syntax
```bash
python3 -m llm_augmentation.cli compare -t <TASK_ID> [options]
```

### Options & Arguments
| Option | Short | Type | Default | Description |
| :--- | :--- | :--- | :--- | :--- |
| `--task` | `-t` | String | *Required* | SWE-Bench instance ID to compare. |
| `--model` | `-m` | String | `gpt-oss-120b` | LLM model identifier. |
| `--output-dir` | `-o` | Path | `results/comparisons/<repo_slug>/<task_id>` | Directory where comparison Markdown report, condition reports, and traces are saved. |
| `--target-dir` | | Path | `None` | Optional explicit path to `target/classes` directory or comma-separated directories. Overrides auto-detection. |
| `--refresh-facts` | `-r` | Flag | `False` | Force re-extraction of precomputed static facts for Condition B (bypasses cache in `datasets/precomputed_facts/`). |
| `--with-repair` | | Flag | `False` | Synthesize candidate bug-fix patches scoped to Stage-1 localized files and export SWE-bench `.jsonl`. |
| `--compile-retries` | | Integer | `2` (from config) | Max container compile/Checkstyle feedback retries during Stage-2 patch synthesis. |
| `--swebench-eval` | | Flag | `False` | Run official SWE-bench Docker F2P/P2P harness on synthesized patches (implies `--with-repair`). |
| `--swebench-python` | | Path | `None` | Optional path to Python interpreter with `swebench` installed. |
| `--swebench-retries` | | Integer | `2` (from config) | Max Stage-3 SWE-bench verification retries using feedback (Attempt 1 stays zero-oracle; retries track dual metrics). |
| `--verification-feedback` | | Choice (`sanitized`, `full`) | `sanitized` | Stage-3 failure feedback mode sent to LLM on verification retries (`sanitized` redacts assertion literals; neither exposes `test_patch`). |
| `--with-repair` | | Flag | `False` | Synthesize candidate bug-fix patches scoped to Stage-1 localized files and export SWE-bench `.jsonl`. |
| `--compile-retries` | | Integer | `2` (from config) | Max container compile/Checkstyle feedback retries during Stage-2 patch synthesis. |
| `--swebench-eval` | | Flag | `False` | Run official SWE-bench Docker F2P/P2P harness on synthesized patches (implies `--with-repair`). |
| `--swebench-python` | | Path | `None` | Optional path to Python interpreter with `swebench` installed. |
| `--swebench-retries` | | Integer | `2` (from config) | Max Stage-3 SWE-bench verification retries using feedback (Attempt 1 stays zero-oracle; retries track dual metrics). |
| `--verification-feedback` | | Choice (`sanitized`, `full`) | `sanitized` | Stage-3 failure feedback mode sent to LLM on verification retries (`sanitized` redacts assertion literals; neither exposes `test_patch`). |

### Concrete Examples

```bash
# Compare Conditions A, B, and C on Google Gson #2158
python3 -m llm_augmentation.cli compare -t google__gson-2158

# Compare Conditions A, B, and C forcing fresh static facts re-extraction for Condition B
python3 -m llm_augmentation.cli compare -t google__gson-2158 -r

# Compare Conditions A, B, and C on Google Gson #1014
python3 -m llm_augmentation.cli compare -t google__gson-1014

# Compare Conditions A, B, and C on Apache Druid #14136
python3 -m llm_augmentation.cli compare -t apache__druid-14136

# Compare overriding compiled bytecode target directories (comma-separated)
python3 -m llm_augmentation.cli compare -t apache__druid-14136 \
  --target-dir workspace/druid/processing/target/classes,workspace/druid/server/target/classes

# Compare with Stage-2 scoped patch synthesis + container compile check + Stage-3 SWE-bench F2P/P2P verification
python3 -m llm_augmentation.cli compare -t google__gson-2158 --with-repair --compile-retries 2 --swebench-eval
```

---

## 5. Subcommand: `tools`

Directly executes the 5 SootUp static analysis primitives via the MCP client from the terminal. Useful for interactive inspection, debugging, and prompt preparation.

### Syntax
```bash
python3 -m llm_augmentation.cli tools <PRIMITIVE> --target-dir <DIR> [primitive_options]
```

### Primitive 1: `hierarchy`
Retrieves superclasses, subclasses (including compiler-generated anonymous classes), and interfaces:
```bash
python3 -m llm_augmentation.cli tools hierarchy \
  --target-class com.google.gson.TypeAdapter \
  --target-dir sootup_engine/target/classes
```

### Primitive 2: `inspect-method`
Disassembles method bytecode into Jimple 3-address IR with source line numbers:
```bash
python3 -m llm_augmentation.cli tools inspect-method \
  --target-class org.sootup.analyzer.SootUpAnalyzer \
  --target-method getHierarchy \
  --target-dir sootup_engine/target/classes
```

### Primitive 3: `find-allocations`
Scans Jimple bodies for `JNewExpr` statements to find instantiation sites:
```bash
python3 -m llm_augmentation.cli tools find-allocations \
  --target-class com.google.gson.Gson\$1 \
  --scope-class com.google.gson.Gson \
  --target-dir /Volumes/BrainStorm/Github/SootUp-Store/thesis-experiments/google-gson/gson/gson/target/classes
```

### Primitive 4: `find-invocations`
Scans Jimple bodies for `InvokableStmt` to trace callers (`--target-class` can be a FQCN, simple name, or omitted/`*` to search across all classes):
```bash
python3 -m llm_augmentation.cli tools find-invocations \
  --target-class org.apache.druid.java.util.common.JodaUtils \
  --target-method condenseIntervals \
  --target-dir /Volumes/BrainStorm/Github/SootUp-Store/thesis-experiments/apache/druid/processing/target/classes

# Wildcard global invocation search across all declaring classes
python3 -m llm_augmentation.cli tools find-invocations \
  --target-method overlaps \
  --target-dir workspace/druid/processing/target/classes
```

### Primitive 5: `callgraph`
Constructs an interprocedural Call Graph using CHA, RTA, or SPARK:
```bash
python3 -m llm_augmentation.cli tools callgraph \
  --algorithm cha \
  --entry-class org.sootup.analyzer.SootUpAnalyzer \
  --entry-method getHierarchy \
  --return-type java.lang.String \
  --target-dir sootup_engine/target/classes
```

---

## 6. Batch Scripts (`scripts/`)

Two helper scripts automate 3-condition comparison sweeps and repository-level matrix aggregation:

### `scripts/run_all_comparisons.py`
Runs `cli compare` sequentially across every task in a dataset (or repo filter) and automatically regenerates the combined report upon completion:
```bash
# Run 3-condition comparison across all Apache Druid tasks
python3 scripts/run_all_comparisons.py --dataset datasets/druid_tasks.json

# Filter by repo name or cap task count for a quick run
python3 scripts/run_all_comparisons.py --repo gson --limit 2
```
Options: `--dataset` (default `datasets/gson_tasks.json`), `--repo`, `--target-dir`, `--limit`.

### `scripts/generate_combined_report.py`
Aggregates all completed per-task evaluations under `results/comparisons/<repo_slug>/` into a single combined report `<repo_prefix>_combined_condition_comparison.md`:
```bash
python3 scripts/generate_combined_report.py --repo google__gson
python3 scripts/generate_combined_report.py --repo apache__druid
```

---

## Related Documents
- [Architecture & Execution Flow](01_architecture_and_flow.md)
- [Running Experiments Manual](05_running_experiments.md)
- [SootUp Engine & MCP Bridge Guide](07_sootup_and_mcp_bridge.md)
- [Output Reports & Interpretation](08_output_reports_and_interpretation.md)
