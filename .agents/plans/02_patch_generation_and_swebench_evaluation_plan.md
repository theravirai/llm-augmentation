# Phase 2 Implementation Plan: Patch Synthesis & SWE-bench Multilingual Execution Verification (`F2P` / `P2P`)

> **Status:** Proposed Plan — Awaiting Explicit Approval Before Code Implementation  
> **Builds Upon:** [`.agents/plans/01_automated_localization_framework_plan.md`](01_automated_localization_framework_plan.md)  
> **Reference Standard:** [SWE-bench Multilingual](https://www.swebench.com/multilingual.html) (`swebench.harness.run_evaluation`)

---

## 1. Motivation & Empirical Justification

Static diff-based Fault Localization (FL) metrics (`Recall`, `Precision`, `Exact File Match`) measure overlap against the developer's pull request diff ($F_{\text{gold}}$), which creates two evaluation blindspots observed directly in our `google/gson` and `apache/druid` experiments:

1. **Tangled PR Refactorings vs. Functional Bug Fixes (`apache__druid-14136`):**
   - The gold PR touched 3 files (`VersionedIntervalTimeline.java`, `JodaUtils.java`, `MultipleIntervalSegmentSpec.java`), so localizing only `VersionedIntervalTimeline.java` scores **33% File Recall** (`Exact Match = ❌ No`).
   - However, our live Docker ablation (`timeline-only-ablation`) proved that fixing **only `VersionedIntervalTimeline.java`** passes **100% of SWE-bench Multilingual's tests** (`3/3 FAIL_TO_PASS`, `2/2 PASS_TO_PASS`, `resolved: true` in `509.6s`), confirming the other two files are non-essential refactoring/cleanup.
   - Similarly, git diff hunk headers (`@@ -722,6 +723,10 @@ private void remove(`) caused `PatchParser` to misattribute the modified method (`remove` instead of `lookup`), lowering `method_hit` artificially.

2. **Connecting SootUp Localization to Working Patches (`google__gson-2158`):**
   - Condition A (Source Only) missed `Gson.java` (50% FL Recall) and failed `FAIL_TO_PASS` (`resolved: false`).
   - Condition B (Precomputed SootUp) localized both `Gson.java` and `TypeAdapters.java` (100% Exact Match) and produced a patch passing **all `6/6 FAIL_TO_PASS` + `4/4 PASS_TO_PASS` tests** (`resolved: true` in `92.4s`).

3. **Why Historical Docker Containers + Bounded Build Feedback Are Required:**
   - Benchmark instances span **2017–2024** across Maven, `mvnd`, Gradle, and Ant/Ivy toolchains. Host JDKs (e.g., OpenJDK 26 on macOS `arm64`) cannot reliably run legacy test suites. Official **SWE-bench Docker images** isolate the exact historical JDK, build tool, and dependencies.
   - Single-shot patch synthesis *without* compiler/checkstyle feedback fails on mechanical errors even after correct localization (e.g., `druid-14136` Cond A failed Maven Checkstyle; Cond C hallucinated non-existent `Interval.isEmpty()`).

---

## 2. Target Architecture: Preserving FL Isolation + Adding Downstream Proof

To avoid confounding Condition A vs. B vs. C localization with interactive bash/test debugging, the pipeline stays strictly separated into **two sequential stages** followed by **hidden-test Docker evaluation**:

```mermaid
flowchart TD
    subgraph Stage1["Stage 1: Controlled Fault Localization (Existing A / B / C)"]
        S1["Condition A (Source) / B (AOT Facts) / C (MCP)"] --> FL["LocalizationResult<br/>(localized_files, localized_lines, explanation)"]
        FL --> RQ1a["RQ1a Metrics<br/>(File Recall, Precision, Exact Match, Method Hit, Line Proximity)"]
    end

    subgraph Stage2["Stage 2: Localized Patch Synthesis & Compile/Style Guard"]
        FL --> PS["PatchSynthesizer (LLM)<br/>Strictly scoped to localized_files (no test_patch visibility)"]
        PS --> Diff["Isolated Git Diff Builder<br/>(produces candidate model_patch)"]
        Diff --> CompileGate{"Optional Container<br/>Compile / Checkstyle Check<br/>(≤2 retries, no test_patch)"}
        CompileGate -->|Build/Style Error| PS
        CompileGate -->|Clean Compile| Jsonl["Export SWE-bench Prediction<br/>(predictions_cond_X.jsonl)"]
    end

    subgraph Stage3["Stage 3: Official SWE-bench Docker Verification"]
        Jsonl --> PrePull["Platform Guard:<br/>docker pull --platform linux/amd64 <image>"]
        PrePull --> Harness["swebench.harness.run_evaluation<br/>(applies model_patch + hidden test_patch)"]
        Harness --> RQ1b["RQ1b Metrics<br/>(F2P Passed, P2P Passed, Resolved: true/false)"]
    end
```

### Key Scientific Design Decisions

1. **File-Scoped Repair by Default (Preserving Causal Attribution):**
   - `PatchSynthesizer` may **only edit the files identified by that condition in Stage 1 (`localized_files`)**.
   - Consequently, if Condition A misses `Gson.java` in Stage 1, it cannot accidentally repair `Gson.java` in Stage 2—ensuring `resolved` directly reflects localization completeness alongside patch synthesis.
2. **Bounded Compile/Checkstyle Verification Loop (`max_repair_retries = 2`, Optional):**
   - Runs `mvn test-compile` (or build-system compile + Checkstyle) inside the SWE-bench container **without `test_patch` applied**.
   - Feeds only compiler/checkstyle diagnostics back to `PatchSynthesizer` (eliminating false negatives like `Interval.isEmpty()` or brace style errors without leaking `FAIL_TO_PASS` answers).
   - Tracks repair attempts and extra tokens separately under **RQ2 (`repair_tokens`, `repair_latency`)** so Stage-1 FL costs remain cleanly comparable with prior experiments.

---

## 3. Concrete Implementation Components

### 3.1 `PatchParser` Hunk Attribution Fix
* **Target File:** [`llm_augmentation/evaluation/patch_parser.py`](../../llm_augmentation/evaluation/patch_parser.py)
* **Change:** Supplement diff hunk header parsing (`@@ ... @@ sig`) with base-commit source scanning when the diff insertion begins on or before a method signature line (resolving the `remove` vs. `lookup` misattribution on `apache__druid-14136`).

### 3.2 New Package: `llm_augmentation/repair/`
* **[NEW] `llm_augmentation/repair/__init__.py`**
* **[NEW] `llm_augmentation/repair/patch_synthesizer.py`**
  - `PatchSynthesisResult` dataclass: `model_patch`, `edited_files`, `compile_passed`, `repair_attempts`, `token_usage`, `latency_seconds`, `error_log`.
  - `PatchSynthesizer`:
    - Accepts `(task, repo_context, localization_result, max_compile_retries=0)`.
    - Loads source windows (with generous line padding / full method context) from exact `base_commit` blobs via `git show`, strictly filtered to `localization_result.localized_files`.
    - Prompts `LLMGateway` (same model as Stage 1) to output strict JSON `edits` (`file`, `search`, `replace`), with resilient fallback matching (exact string → normalized indentation).
    - Builds a clean unified diff in an isolated temporary Git directory without mutating `workspace/`.
    - Optional container compile/style feedback loop: applies diff temporarily inside the task's Docker image, runs compilation/style command (`compile` / `test-compile`), and retries up to `max_compile_retries` if `javac` or `checkstyle` fails.

### 3.3 New Module: SWE-bench Harness Bridge
* **[NEW] `llm_augmentation/evaluation/swebench_runner.py`**
  - `SweBenchResult` dataclass: `patch_applied`, `f2p_passed`, `f2p_total`, `p2p_passed`, `p2p_total`, `resolved`, `eval_duration_seconds`, `report_path`, `failure_reason`.
  - Functions:
    - `export_swebench_predictions(predictions, output_jsonl_path)`: Writes standard JSONL (`instance_id`, `model_name_or_path`, `model_patch`).
    - `ensure_docker_image(instance_id, dataset_name="SWE-bench/SWE-bench_Multilingual")`: Checks local Docker cache (`docker.from_env().images.get`); on missing image on `arm64`/`aarch64`, explicitly runs `docker pull --platform linux/amd64 <image>` so Apple Silicon Docker Desktop does not fail with `no matching manifest for linux/arm64/v8`.
    - `run_swebench_evaluation(...)`: Executes `swebench.harness.run_evaluation` (using configurable `swebench_python` venv path in `config.yaml`, `--max_workers 1` default on `<= 8 GiB` Docker VMs), parses `<run_dir>/report.json`, and returns `SweBenchResult`.

### 3.4 Extended Metrics, Reporting & Configuration
* **[MODIFY] `llm_augmentation/evaluation/metrics.py`**
  - Extend `EvaluationReport` with optional `rq1b_repair` fields (`patch_generated`, `patch_applied`, `f2p_passed`, `f2p_total`, `p2p_passed`, `p2p_total`, `swebench_resolved`, `repair_tokens`, `repair_latency_seconds`), preserving backward compatibility with all existing `*_eval.json` files.
* **[MODIFY] `llm_augmentation/reporting/markdown_reporter.py` & `scripts/generate_combined_report.py`**
  - Add an **RQ1b: Downstream Patch Resolution (F2P / P2P)** section to task and combined comparison reports whenever repair/SWE-bench metrics are present, and save `<task_id>_cond_<X>_patch.diff` + `<task_id>_cond_<X>_pred.jsonl`.
* **[MODIFY] `config.yaml` & `llm_augmentation/cli.py`**
  - Add `swebench:` settings in `config.yaml` (`python_bin`, `dataset_name`, `max_workers: 1`, `timeout: 900`, `docker_platform: "linux/amd64"`, `max_compile_retries: 2`).
  - Add opt-in CLI flags to `run` and `compare`:
    - `--with-repair` (enable Stage-2 patch synthesis + export `.jsonl`)
    - `--compile-retries <int>` (override container compile/style feedback retries)
    - `--swebench-eval` (run `swebench.harness.run_evaluation` for Stage-3 `F2P`/`P2P` grading)
  - Existing default invocations (`cli run`, `cli compare` without flags) remain **100% unchanged** in behavior and cost.

### 3.5 Unit Tests & Documentation
* **[NEW] `tests/test_patch_synthesizer_and_swebench.py`**: Mocked unit tests covering JSONL export, isolated `git diff` creation, `PatchParser` brace-boundary method attribution, `EvaluationReport` serialization, and `SweBenchRunner` report parsing (without requiring live Docker).
* **[MODIFY] `docs/` (`03_cli_reference.md`, `06_evaluation_and_metrics.md`, `08_output_reports_and_interpretation.md`)**: Document the new flags and RQ1a vs. RQ1b metric distinction.

---

## 4. Platform & Operational Guardrails (macOS Apple Silicon vs. Linux `x86_64`)

| Risk / Constraint | Observed Behavior in Pilot | Planned Mitigation |
| :--- | :--- | :--- |
| **`arm64` Manifest 404** | `swebench` auto-pull failed (`no matching manifest for linux/arm64/v8`). | `ensure_docker_image()` inspects `platform.machine()` and executes `docker pull --platform linux/amd64` when absent locally. |
| **Memory Limits (`7.75 GiB` Docker VM)** | Single `apache/druid` `mvnd` container consumed `3.48 GiB` (~45% RAM). | Enforce `max_workers = 1` when Docker host memory `< 16 GiB` to prevent concurrent OOM kills. |
| **Emulation Latency (`x86_64` on `arm64`)** | `google__gson-2158` runs in `44–92s`; `apache__druid-14136` runs in `152–556s`. | Default `timeout = 900s` per container; support `--with-repair` only (`.jsonl` export) so bulk evaluation can also be offloaded to an `x86_64` Linux server. |

---

## 5. Phased Execution Plan

1. **Phase A (Core Plumbing & Metrics):**
   - Fix `PatchParser` method attribution; add `rq1b_repair` fields to `EvaluationReport`; add `swebench_runner.py` with `.jsonl` exporter and `linux/amd64` pre-pull wrapper.
2. **Phase B (Patch Synthesizer & Container Compile Gate):**
   - Implement `PatchSynthesizer` with isolated git diff builder and bounded Docker compile/Checkstyle feedback loop (`--compile-retries 2`).
   - Wire `--with-repair` and `--swebench-eval` flags into `cli.py` and reporting.
3. **Phase C (Pilot & Full Verification):**
   - Run unit tests (`pytest`).
   - Re-verify `google__gson-2158` and `apache__druid-14136` across Conditions A, B, and C with `--with-repair --compile-retries 2 --swebench-eval` to measure whether bounded compile/style feedback flips `gson-2158` Cond C and `druid-14136` Cond B/C to `resolved: true`.
   - Roll out across `google/gson` (9 tasks) and `apache/druid` (5 tasks), then extend to `apache/lucene`, `projectlombok/lombok`, and `javaparser/javaparser`.
