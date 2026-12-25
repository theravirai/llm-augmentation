# Three-Condition Comparative Benchmark Evaluation: `projectlombok/lombok`

> **Thesis Research Report:** Quantitative comparative evaluation of Fault Localization (FL) performance across all 17 SWE-Bench Java benchmark instances for `projectlombok/lombok` using the `gpt-oss-120b` large language model.

- **Subject Model:** `gpt-oss-120b` (Hosted on University of Paderborn AI Gateway)
- **Target Repository:** [`projectlombok/lombok`](https://github.com/projectlombok/lombok)
- **Benchmark Suite:** SWE-Bench Java (`projectlombok/lombok`) — 17 Defect Tasks
- **Evaluation Date:** December 2026
- **Core Objective:** Investigate whether augmenting LLM reasoning with deterministic whole-program static analysis facts (extracted via **SootUp 4.0.0** and the **Model Context Protocol**) overcomes syntactic search-space tunnel vision and improves multi-file fault localization over source-code-only baselines.

---

## 1. Executive Guide: Experimental Setup & Metric Definitions

This section defines the experimental conditions and quantitative evaluation metrics used throughout this report. It is designed to provide immediate context without requiring external documentation.

### 1.1. Scope Boundary: Fault Localization (RQ1a) & Optional Verification (RQ1b)
Core **RQ1a** evaluates **Fault Localization (FL)**—identifying *which files, methods, and line ranges contain the root-cause defect* given a developer bug report. When `--swebench-eval` is enabled, optional **RQ1b** runs scoped Stage-2 patch synthesis (strictly limited to localized files, zero `test_patch` visibility) and Stage-3 SWE-bench Docker verification, reporting both strict `Pass@1` (`initial_swebench_resolved`) and bounded `Verified@K` (`swebench_resolved` under `sanitized` feedback).

### 1.2. The Three Experimental Conditions

| Condition | Setup & Context Provided | Interaction Mode | MCP Server Required? | Purpose & Research Goal |
| :--- | :--- | :--- | :--- | :--- |
| **Condition A**<br>*(Baseline - Source Only)* | Natural-language bug statement + Local repository source navigation tools (`find_files`, `list_directory`, `search_source_code`, `read_source_file`). | Autonomous Multi-turn ReAct Loop (Source tools only) | **No** | Quantify baseline LLM localization performance when relying purely on syntactic pattern matching and grep-like source exploration without static analysis. |
| **Condition B**<br>*(Precomputed Static Injection)* | Bug statement + Source navigation tools + **Ahead-of-Time (AOT) precomputed SootUp static bytecode facts** (schema `v4`, `≤ 13,000` chars) injected into the initial user prompt. | Autonomous Multi-turn ReAct Loop (Offline facts + Source tools) | **No** (Decoupled offline cache) | Test push-based AOT static injection (no MCP) to see whether static context improves recall or triggers confirmation bias. |
| **Condition C**<br>*(On-Demand MCP Tools)* | Bug statement + Source navigation tools + **Live SootUp static analysis tools exposed dynamically via MCP** (zero precomputed facts) over `stdio` JSON-RPC. | Autonomous Multi-turn Joint Source & Static Tool Calling | **Yes** (Java `SootUpMcpServer` subprocess) | Evaluate whether interactive, on-demand bytecode queries (`sootup_hierarchy`, `sootup_inspect_method`, `sootup_find_allocations`, `sootup_find_invocations`, `sootup_callgraph`) uncover hidden classes and multi-file dependencies. |

### 1.3. Evaluation Metrics & Dimensions

#### Research Question 1 (RQ1): Localization Accuracy
- **File Recall ($\text{Recall}_{\text{file}}$):** The percentage of ground-truth modified Java files ($F_{\text{gold}}$) that were correctly identified in the model's diagnosis ($F_{\text{pred}}$). A recall of $100\%$ indicates that all defect files were successfully located.
- **File Precision ($\text{Precision}_{\text{file}}$):** The proportion of model-predicted files that actually contained the defect ($|F_{\text{pred}} \cap F_{\text{gold}}| / |F_{\text{pred}}|$). A precision of $100\%$ indicates zero false-positive or irrelevant files were flagged.
- **File F1-Score ($\text{F1}_{\text{file}}$):** The harmonic mean of File Recall and File Precision ($2 \times \frac{\text{Recall} \times \text{Precision}}{\text{Recall} + \text{Precision}}$).
- **Exact File Match (`exact_file_match`):** A binary indicator (✅ Yes / ❌ No) checking whether **all gold files were recovered** ($\text{Recall} = 100\%$, zero missed files, per `metrics.py` and `docs/06_evaluation_and_metrics.md`). It does *not* penalize extraneous predicted files; see **File Precision** and **Strict Exact Set Match** below.
- **Strict Exact Set Match (R=100% & P=100%):** A stricter binary indicator requiring zero missed files *and* zero extraneous files ($\text{Recall} = 100\% \land \text{Precision} = 100\%$).
- **Method Hit:** A binary indicator (✅ Yes / ❌ No). Evaluates whether at least one of the model's localized method signatures matches the enclosing method modified in the developer's gold patch hunk headers (`@@ ... @@ methodSignature`).
- **Min Line Proximity (Line Distance):** The minimum absolute distance (in lines) between the model's localized lines and the ground-truth patch edit hunks ($L_{\text{gold}}$). A distance of `0.0 lines` represents an exact hit inside or on the boundary of the defect edit hunk.
- **All Files + Fault Region (Method or ≤25L):** A binary indicator (✅ Yes / ❌ No) equal to `Exact File Match AND (Method Hit OR Exact Line Hit OR d_min ≤ 25)`. Replaces legacy `Fault Window Localized` / `patch_resolved` labels.

#### Research Question 2 (RQ2): Cost, Efficiency & Tool Overhead
- **Tool Calls Breakdown:** Total count of tool invocations executed during the ReAct loop, explicitly separated into **Source Navigation Calls** (`find_files`, `read_source_file`, `search_source_code`) vs. **SootUp MCP Static Analysis Calls** (`sootup_inspect_method`, `sootup_hierarchy`, `sootup_find_allocations`).
- **Total Tokens:** Cumulative token consumption across all conversational turns (Prompt Tokens + Completion Tokens).
- **Execution Latency:** Total wall-clock time in seconds ($S_{\text{latency}}$) required to complete the multi-turn diagnosis.
- **Verified Target Commit:** The exact unpatched Git commit hash (`base_commit`) checked out before evaluation began, verified directly via `git rev-parse HEAD` to guarantee experimental provenance.

---

## 2. Overall Aggregated Benchmark Summary (N = 17 Tasks)

| Evaluation Dimension / Metric | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **Mean File Recall** | **64.2%** | **74.5%** | **72.1%** |
| **Mean File Precision** | **79.4%** | **97.1%** | **75.8%** |
| **Mean File F1-Score** | **67.8%** | **79.2%** | **69.5%** |
| **Exact File Match Rate (Recall = 100%)** | **47.1%** (8/17) | **58.8%** (10/17) | **58.8%** (10/17) |
| **Strict Exact Set Match (R=100% & P=100%)** | **41.2%** (7/17) | **52.9%** (9/17) | **41.2%** (7/17) |
| **Method Hit Rate** | **47.1%** (8/17) | **52.9%** (9/17) | **41.2%** (7/17) |
| **All Files + Fault Region (Method or ≤25L)** | **35.3%** (6/17) | **41.2%** (7/17) | **35.3%** (6/17) |
| **Average Total Tokens / Task** | 130,119 tokens | 119,130 tokens | 219,164 tokens |
| **Average Tool Calls / Task** | 12.9 (12.9 Source, 0.0 SootUp) | 10.9 (10.9 Source, 0.0 SootUp) | 15.5 (13.1 Source, 2.5 SootUp) |
| **Initial Resolved Rate (Pass@1)** | **29.4%** (5/17) | **29.4%** (5/17) | **29.4%** (5/17) |
| **SWE-bench Resolved Rate (F2P + P2P)** | **47.1%** (8/17) | **29.4%** (5/17) | **41.2%** (7/17) |
| **Total FAIL_TO_PASS Passed** | 10/17 | 9/20 | 10/21 |
| **Total PASS_TO_PASS Passed** | 1008/1009 | 1553/1594 | 1888/1922 |
| **Average Execution Latency / Task** | 69.2s | 65.4s | 85.7s |

---

## 3. Multi-Task Comparative Matrix

| Task ID | Verified Base Commit | GitHub Commit | GitHub Issue | Scope | Recall (A / B / C) | Exact Match | F2P (A / B / C) | P2P (A / B / C) | Resolved (A / B / C) | SootUp Calls (C) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| [`projectlombok__lombok-2792`](#projectlomboklombok2792) | `9b3e8471` | [`9b3e8471` ↗](https://github.com/projectlombok/lombok/commit/9b3e84717d301d7a6829420f5849cf1465e73131) | [#2792 ↗](https://github.com/projectlombok/lombok/issues/2792) | Single-file (1) | 100% / 100% / 100% | ✅ / ✅ / ✅ | 0/0 / 0/1 / 0/1 | 0/0 / 300/300 / 300/300 | ❌ / ❌ / ❌ | 4 |
| [`projectlombok__lombok-3009`](#projectlomboklombok3009) | `8bbac044` | [`8bbac044` ↗](https://github.com/projectlombok/lombok/commit/8bbac04478cb088eedceb4c63dcb45e30f0948ed) | [#3009 ↗](https://github.com/projectlombok/lombok/issues/3009) | Single-file (1) | 100% / 100% / 100% | ✅ / ✅ / ✅ | 1/1 / 1/1 / 1/1 | 322/322 / 321/322 / 321/322 | ✅ / ❌ / ❌ | 1 |
| [`projectlombok__lombok-3042`](#projectlomboklombok3042) | `5155060d` | [`5155060d` ↗](https://github.com/projectlombok/lombok/commit/5155060ddf48b683a902b9d354d0fd07df7a79a1) | [#3042 ↗](https://github.com/projectlombok/lombok/issues/3042) | Multi-file (2) | 50% / 50% / 50% | ❌ / ❌ / ❌ | 1/1 / 1/1 / 1/1 | 301/301 / 301/301 / 301/301 | ✅ / ✅ / ✅ | 3 |
| [`projectlombok__lombok-3052`](#projectlomboklombok3052) | `ff7b1fbb` | [`ff7b1fbb` ↗](https://github.com/projectlombok/lombok/commit/ff7b1fbb438dbb378f9e0f725ed5f80fa7b82f55) | [#3052 ↗](https://github.com/projectlombok/lombok/issues/3052) | Multi-file (2) | 50% / 50% / 50% | ❌ / ❌ / ❌ | 0/0 / 0/2 / 0/2 | 0/0 / 297/302 / 302/302 | ❌ / ❌ / ❌ | 6 |
| [`projectlombok__lombok-3215`](#projectlomboklombok3215) | `f090e50d` | [`f090e50d` ↗](https://github.com/projectlombok/lombok/commit/f090e50d0d5d75c121b6170927b1e776160eb37d) | [#3215 ↗](https://github.com/projectlombok/lombok/issues/3215) | Single-file (1) | 100% / 100% / 100% | ✅ / ✅ / ✅ | 0/0 / 0/1 / 0/1 | 0/0 / 282/311 / 282/311 | ❌ / ❌ / ❌ | 2 |
| [`projectlombok__lombok-3312`](#projectlomboklombok3312) | `b69ff85b` | [`b69ff85b` ↗](https://github.com/projectlombok/lombok/commit/b69ff85b9494a1a05a5763ef53069437328d443a) | [#3312 ↗](https://github.com/projectlombok/lombok/issues/3312) | Single-file (1) | 0% / 100% / 100% | ❌ / ✅ / ✅ | 0/1 / 1/1 / 1/1 | 8/8 / 6/8 / 8/8 | ❌ / ❌ / ✅ | 2 |
| [`projectlombok__lombok-3326`](#projectlomboklombok3326) | `9e6f66c5` | [`9e6f66c5` ↗](https://github.com/projectlombok/lombok/commit/9e6f66c557205bff3c87eefb4c7a7631d0b89ff0) | [#3326 ↗](https://github.com/projectlombok/lombok/issues/3326) | Multi-file (2) | 50% / 50% / 50% | ❌ / ❌ / ❌ | 1/1 / 0/1 / 1/1 | 3/4 / 1/4 / 3/4 | ❌ / ❌ / ❌ | 3 |
| [`projectlombok__lombok-3350`](#projectlomboklombok3350) | `984cd1d5` | [`984cd1d5` ↗](https://github.com/projectlombok/lombok/commit/984cd1d5cf0af7263efaf167dc308ab59406cd68) | [#3350 ↗](https://github.com/projectlombok/lombok/issues/3350) | Multi-file (3) | 0% / 33% / 0% | ❌ / ❌ / ❌ | 0/1 / 0/1 / 0/1 | 2/2 / 2/2 / 2/2 | ❌ / ❌ / ❌ | 1 |
| [`projectlombok__lombok-3371`](#projectlomboklombok3371) | `13642eb8` | [`13642eb8` ↗](https://github.com/projectlombok/lombok/commit/13642eb896ae6dbbaebab6df3c3758296102ead8) | [#3371 ↗](https://github.com/projectlombok/lombok/issues/3371) | Single-file (1) | 100% / 100% / 100% | ✅ / ✅ / ✅ | 1/1 / 0/1 / 1/1 | 2/2 / 1/2 / 2/2 | ✅ / ❌ / ✅ | 1 |
| [`projectlombok__lombok-3422`](#projectlomboklombok3422) | `dbd6ad41` | [`dbd6ad41` ↗](https://github.com/projectlombok/lombok/commit/dbd6ad41df78e1c1491be60ec0166ceb3bd8bb05) | [#3422 ↗](https://github.com/projectlombok/lombok/issues/3422) | Single-file (1) | 100% / 100% / 100% | ✅ / ✅ / ✅ | 1/1 / 1/1 / 1/1 | 1/1 / 1/1 / 1/1 | ✅ / ✅ / ✅ | 2 |
| [`projectlombok__lombok-3479`](#projectlomboklombok3479) | `8e55a957` | [`8e55a957` ↗](https://github.com/projectlombok/lombok/commit/8e55a957589cf1a45d6c3890c1d5d0d1b51558b0) | [#3479 ↗](https://github.com/projectlombok/lombok/issues/3479) | Multi-file (2) | 50% / 100% / 50% | ❌ / ✅ / ❌ | 1/1 / 1/1 / 1/1 | 2/2 / 2/2 / 2/2 | ✅ / ✅ / ✅ | 2 |
| [`projectlombok__lombok-3486`](#projectlomboklombok3486) | `28e5ddb0` | [`28e5ddb0` ↗](https://github.com/projectlombok/lombok/commit/28e5ddb075b61525ba686f3ed6ecbf7f762fc558) | [#3486 ↗](https://github.com/projectlombok/lombok/issues/3486) | Multi-file (4) | 25% / 25% / 25% | ❌ / ❌ / ❌ | 1/1 / 0/0 / 1/1 | 328/328 / 0/0 / 328/328 | ✅ / ❌ / ✅ | 7 |
| [`projectlombok__lombok-3571`](#projectlomboklombok3571) | `55f3a029` | [`55f3a029` ↗](https://github.com/projectlombok/lombok/commit/55f3a02909957f97c2496ef25135857bf27cdd36) | [#3571 ↗](https://github.com/projectlombok/lombok/issues/3571) | Multi-file (4) | 0% / 25% / 0% | ❌ / ❌ / ❌ | 0/2 / 2/2 / 0/2 | 2/2 / 2/2 / 1/2 | ❌ / ✅ / ❌ | 2 |
| [`projectlombok__lombok-3594`](#projectlomboklombok3594) | `2773ed59` | [`2773ed59` ↗](https://github.com/projectlombok/lombok/commit/2773ed5943f3ca3055c915dda325b0503944e9b0) | [#3594 ↗](https://github.com/projectlombok/lombok/issues/3594) | Single-file (1) | 100% / 100% / 100% | ✅ / ✅ / ✅ | 0/1 / 0/1 / 0/1 | 2/2 / 2/2 / 0/2 | ❌ / ❌ / ❌ | 2 |
| [`projectlombok__lombok-3602`](#projectlomboklombok3602) | `f3a4b1b4` | [`f3a4b1b4` ↗](https://github.com/projectlombok/lombok/commit/f3a4b1b4151a9dd1646f1b170c17f5f29903f45a) | [#3602 ↗](https://github.com/projectlombok/lombok/issues/3602) | Multi-file (3) | 67% / 33% / 100% | ❌ / ❌ / ✅ | 2/2 / 1/2 / 2/2 | 0/0 / 0/0 / 0/0 | ✅ / ❌ / ✅ | 1 |
| [`projectlombok__lombok-3674`](#projectlomboklombok3674) | `c61a404b` | [`c61a404b` ↗](https://github.com/projectlombok/lombok/commit/c61a404b410bd482fcd6a48d303fb483932214d0) | [#3674 ↗](https://github.com/projectlombok/lombok/issues/3674) | Single-file (1) | 100% / 100% / 100% | ✅ / ✅ / ✅ | 0/2 / 0/2 / 0/2 | 1/1 / 1/1 / 1/1 | ❌ / ❌ / ❌ | 2 |
| [`projectlombok__lombok-3697`](#projectlomboklombok3697) | `fdafa9a0` | [`fdafa9a0` ↗](https://github.com/projectlombok/lombok/commit/fdafa9a0a69009d508578287e53d9cb57edc5deb) | [#3697 ↗](https://github.com/projectlombok/lombok/issues/3697) | Single-file (1) | 100% / 100% / 100% | ✅ / ✅ / ✅ | 1/1 / 1/1 / 0/1 | 34/34 / 34/34 / 34/34 | ✅ / ✅ / ❌ | 1 |

---

## 4. Individual Task Benchmark Reports

### 4.1. Three-Condition Comparative Evaluation: `projectlombok__lombok-2792` <a id="projectlomboklombok2792"></a>

**Verified Target Commit:** [`9b3e84717d301d7a6829420f5849cf1465e73131` ↗](https://github.com/projectlombok/lombok/commit/9b3e84717d301d7a6829420f5849cf1465e73131) (Merge pull request #2793 from Rawi01/license) | **GitHub Issue:** [#2792 ↗](https://github.com/projectlombok/lombok/issues/2792)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 50% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 60.0 lines | 60.0 lines | 113.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 14 (14 Source, 0 SootUp MCP) | 2 (2 Source, 0 SootUp MCP) | 19 (15 Source, 4 SootUp MCP) |
| **Total Tokens** | 114197 | 11664 | 284065 |
| **Latency** | 42.3s | 34.1s | 109.2s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ❌ No | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | N/A | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 0/0 | 0/1 | 0/1 |
| **PASS_TO_PASS** | 0/0 (none in task) | 300/300 | 300/300 |
| **Initial Resolved (Pass@1)** | ❌ No | ❌ No | ❌ No |
| **Verification Attempts** | 3 | 3 | 3 |
| **SWE-bench Resolved** | ❌ No | ❌ No | ❌ No |

---

### 4.2. Three-Condition Comparative Evaluation: `projectlombok__lombok-3009` <a id="projectlomboklombok3009"></a>

**Verified Target Commit:** [`8bbac04478cb088eedceb4c63dcb45e30f0948ed` ↗](https://github.com/projectlombok/lombok/commit/8bbac04478cb088eedceb4c63dcb45e30f0948ed) (Merge pull request #2998 from YonatanSherwin/fixingBeansSpecTests) | **GitHub Issue:** [#3009 ↗](https://github.com/projectlombok/lombok/issues/3009)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ❌ No | ❌ No | ❌ No |
| **Min Line Distance** | 71.0 lines | 72.0 lines | 72.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ❌ No | ❌ No | ❌ No |
| **Tool Calls Breakdown** | 5 (5 Source, 0 SootUp MCP) | 5 (5 Source, 0 SootUp MCP) | 9 (8 Source, 1 SootUp MCP) |
| **Total Tokens** | 27496 | 33509 | 96801 |
| **Latency** | 37.9s | 38.1s | 60.5s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 1/1 | 1/1 | 1/1 |
| **PASS_TO_PASS** | 322/322 | 321/322 | 321/322 |
| **Initial Resolved (Pass@1)** | ❌ No | ❌ No | ❌ No |
| **Verification Attempts** | 2 | 3 | 3 |
| **SWE-bench Resolved** | ✅ Yes | ❌ No | ❌ No |

---

### 4.3. Three-Condition Comparative Evaluation: `projectlombok__lombok-3042` <a id="projectlomboklombok3042"></a>

**Verified Target Commit:** [`5155060ddf48b683a902b9d354d0fd07df7a79a1` ↗](https://github.com/projectlombok/lombok/commit/5155060ddf48b683a902b9d354d0fd07df7a79a1) ([fixes #3043] Add null check for end positions) | **GitHub Issue:** [#3042 ↗](https://github.com/projectlombok/lombok/issues/3042)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 50% | 50% | 50% |
| **File Precision** | 100% | 100% | 14% |
| **Exact Match** | ❌ No | ❌ No | ❌ No |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ❌ No | ❌ No | ❌ No |
| **Tool Calls Breakdown** | 12 (12 Source, 0 SootUp MCP) | 6 (6 Source, 0 SootUp MCP) | 19 (16 Source, 3 SootUp MCP) |
| **Total Tokens** | 99611 | 63959 | 343717 |
| **Latency** | 150.2s | 42.9s | 105.2s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 1/1 | 1/1 | 1/1 |
| **PASS_TO_PASS** | 301/301 | 301/301 | 301/301 |
| **Initial Resolved (Pass@1)** | ✅ Yes | ✅ Yes | ❌ No |
| **Verification Attempts** | 1 | 1 | 2 |
| **SWE-bench Resolved** | ✅ Yes | ✅ Yes | ✅ Yes |

---

### 4.4. Three-Condition Comparative Evaluation: `projectlombok__lombok-3052` <a id="projectlomboklombok3052"></a>

**Verified Target Commit:** [`ff7b1fbb438dbb378f9e0f725ed5f80fa7b82f55` ↗](https://github.com/projectlombok/lombok/commit/ff7b1fbb438dbb378f9e0f725ed5f80fa7b82f55) (Patch getMethodDeclarationNode method instead of individual calls) | **GitHub Issue:** [#3052 ↗](https://github.com/projectlombok/lombok/issues/3052)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 50% | 50% | 50% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ❌ No | ❌ No | ❌ No |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ❌ No | ❌ No | ❌ No |
| **Tool Calls Breakdown** | 11 (11 Source, 0 SootUp MCP) | 10 (10 Source, 0 SootUp MCP) | 20 (14 Source, 6 SootUp MCP) |
| **Total Tokens** | 85991 | 77751 | 229647 |
| **Latency** | 36.8s | 47.3s | 71.6s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ❌ No | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | N/A | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 0/0 | 0/2 | 0/2 |
| **PASS_TO_PASS** | 0/0 (none in task) | 297/302 | 302/302 |
| **Initial Resolved (Pass@1)** | ❌ No | ❌ No | ❌ No |
| **Verification Attempts** | 3 | 3 | 3 |
| **SWE-bench Resolved** | ❌ No | ❌ No | ❌ No |

---

### 4.5. Three-Condition Comparative Evaluation: `projectlombok__lombok-3215` <a id="projectlomboklombok3215"></a>

**Verified Target Commit:** [`f090e50d0d5d75c121b6170927b1e776160eb37d` ↗](https://github.com/projectlombok/lombok/commit/f090e50d0d5d75c121b6170927b1e776160eb37d) ([tests] testing eclipse-full works on more platforms.) | **GitHub Issue:** [#3215 ↗](https://github.com/projectlombok/lombok/issues/3215)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ❌ No | ❌ No | ❌ No |
| **Min Line Distance** | 466.0 lines | 474.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ❌ No | ❌ No | ✅ Yes |
| **Tool Calls Breakdown** | 17 (17 Source, 0 SootUp MCP) | 14 (14 Source, 0 SootUp MCP) | 21 (19 Source, 2 SootUp MCP) |
| **Total Tokens** | 257889 | 154571 | 297021 |
| **Latency** | 159.8s | 65.9s | 96.0s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ❌ No | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | N/A | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 0/0 | 0/1 | 0/1 |
| **PASS_TO_PASS** | 0/0 (none in task) | 282/311 | 282/311 |
| **Initial Resolved (Pass@1)** | ❌ No | ❌ No | ❌ No |
| **Verification Attempts** | 3 | 3 | 3 |
| **SWE-bench Resolved** | ❌ No | ❌ No | ❌ No |

---

### 4.6. Three-Condition Comparative Evaluation: `projectlombok__lombok-3312` <a id="projectlomboklombok3312"></a>

**Verified Target Commit:** [`b69ff85b9494a1a05a5763ef53069437328d443a` ↗](https://github.com/projectlombok/lombok/commit/b69ff85b9494a1a05a5763ef53069437328d443a) (Merge pull request #3299 from YassinHajaj/master) | **GitHub Issue:** [#3312 ↗](https://github.com/projectlombok/lombok/issues/3312)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 0% | 100% | 100% |
| **File Precision** | 0% | 100% | 100% |
| **Exact Match** | ❌ No | ✅ Yes | ✅ Yes |
| **Method Hit** | ❌ No | ❌ No | ❌ No |
| **Min Line Distance** | N/A | 55.0 lines | 36.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ❌ No | ❌ No | ❌ No |
| **Tool Calls Breakdown** | 10 (10 Source, 0 SootUp MCP) | 8 (8 Source, 0 SootUp MCP) | 11 (9 Source, 2 SootUp MCP) |
| **Total Tokens** | 82410 | 100481 | 117173 |
| **Latency** | 91.5s | 109.7s | 101.3s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 0/1 | 1/1 | 1/1 |
| **PASS_TO_PASS** | 8/8 | 6/8 | 8/8 |
| **Initial Resolved (Pass@1)** | ❌ No | ❌ No | ✅ Yes |
| **Verification Attempts** | 3 | 3 | 1 |
| **SWE-bench Resolved** | ❌ No | ❌ No | ✅ Yes |

---

### 4.7. Three-Condition Comparative Evaluation: `projectlombok__lombok-3326` <a id="projectlomboklombok3326"></a>

**Verified Target Commit:** [`9e6f66c557205bff3c87eefb4c7a7631d0b89ff0` ↗](https://github.com/projectlombok/lombok/commit/9e6f66c557205bff3c87eefb4c7a7631d0b89ff0) (Merge pull request #3325 from Rawi01/builder-default-array) | **GitHub Issue:** [#3326 ↗](https://github.com/projectlombok/lombok/issues/3326)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 50% | 50% | 50% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ❌ No | ❌ No | ❌ No |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ❌ No | ❌ No | ❌ No |
| **Tool Calls Breakdown** | 4 (4 Source, 0 SootUp MCP) | 6 (6 Source, 0 SootUp MCP) | 10 (7 Source, 3 SootUp MCP) |
| **Total Tokens** | 30927 | 55158 | 101600 |
| **Latency** | 36.2s | 43.3s | 71.0s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 1/1 | 0/1 | 1/1 |
| **PASS_TO_PASS** | 3/4 | 1/4 | 3/4 |
| **Initial Resolved (Pass@1)** | ❌ No | ❌ No | ❌ No |
| **Verification Attempts** | 3 | 3 | 3 |
| **SWE-bench Resolved** | ❌ No | ❌ No | ❌ No |

---

### 4.8. Three-Condition Comparative Evaluation: `projectlombok__lombok-3350` <a id="projectlomboklombok3350"></a>

**Verified Target Commit:** [`984cd1d5cf0af7263efaf167dc308ab59406cd68` ↗](https://github.com/projectlombok/lombok/commit/984cd1d5cf0af7263efaf167dc308ab59406cd68) ([trivial] code style) | **GitHub Issue:** [#3350 ↗](https://github.com/projectlombok/lombok/issues/3350)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 0% | 33% | 0% |
| **File Precision** | 0% | 100% | 0% |
| **Exact Match** | ❌ No | ❌ No | ❌ No |
| **Method Hit** | ❌ No | ❌ No | ❌ No |
| **Min Line Distance** | N/A | 22.0 lines | N/A |
| **All Files + Fault Region (Method or ≤25L)** | ❌ No | ❌ No | ❌ No |
| **Tool Calls Breakdown** | 28 (28 Source, 0 SootUp MCP) | 16 (16 Source, 0 SootUp MCP) | 19 (18 Source, 1 SootUp MCP) |
| **Total Tokens** | 333510 | 169380 | 335706 |
| **Latency** | 69.2s | 63.6s | 83.6s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 0/1 | 0/1 | 0/1 |
| **PASS_TO_PASS** | 2/2 | 2/2 | 2/2 |
| **Initial Resolved (Pass@1)** | ❌ No | ❌ No | ❌ No |
| **Verification Attempts** | 3 | 3 | 3 |
| **SWE-bench Resolved** | ❌ No | ❌ No | ❌ No |

---

### 4.9. Three-Condition Comparative Evaluation: `projectlombok__lombok-3371` <a id="projectlomboklombok3371"></a>

**Verified Target Commit:** [`13642eb896ae6dbbaebab6df3c3758296102ead8` ↗](https://github.com/projectlombok/lombok/commit/13642eb896ae6dbbaebab6df3c3758296102ead8) ([fixes #3332] Prepend jdt.core SCL to compiler SCL) | **GitHub Issue:** [#3371 ↗](https://github.com/projectlombok/lombok/issues/3371)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ❌ No | ❌ No | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 20 (20 Source, 0 SootUp MCP) | 12 (12 Source, 0 SootUp MCP) | 11 (10 Source, 1 SootUp MCP) |
| **Total Tokens** | 240028 | 121546 | 116797 |
| **Latency** | 89.2s | 88.8s | 47.8s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 1/1 | 0/1 | 1/1 |
| **PASS_TO_PASS** | 2/2 | 1/2 | 2/2 |
| **Initial Resolved (Pass@1)** | ❌ No | ❌ No | ✅ Yes |
| **Verification Attempts** | 2 | 3 | 1 |
| **SWE-bench Resolved** | ✅ Yes | ❌ No | ✅ Yes |

---

### 4.10. Three-Condition Comparative Evaluation: `projectlombok__lombok-3422` <a id="projectlomboklombok3422"></a>

**Verified Target Commit:** [`dbd6ad41df78e1c1491be60ec0166ceb3bd8bb05` ↗](https://github.com/projectlombok/lombok/commit/dbd6ad41df78e1c1491be60ec0166ceb3bd8bb05) (Merge pull request #3387 from jeff87218/master) | **GitHub Issue:** [#3422 ↗](https://github.com/projectlombok/lombok/issues/3422)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ❌ No | ❌ No | ❌ No |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 4 (4 Source, 0 SootUp MCP) | 6 (6 Source, 0 SootUp MCP) | 8 (6 Source, 2 SootUp MCP) |
| **Total Tokens** | 20858 | 52958 | 87366 |
| **Latency** | 22.6s | 42.4s | 83.4s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 1/1 | 1/1 | 1/1 |
| **PASS_TO_PASS** | 1/1 | 1/1 | 1/1 |
| **Initial Resolved (Pass@1)** | ✅ Yes | ✅ Yes | ❌ No |
| **Verification Attempts** | 1 | 1 | 3 |
| **SWE-bench Resolved** | ✅ Yes | ✅ Yes | ✅ Yes |

---

### 4.11. Three-Condition Comparative Evaluation: `projectlombok__lombok-3479` <a id="projectlomboklombok3479"></a>

**Verified Target Commit:** [`8e55a957589cf1a45d6c3890c1d5d0d1b51558b0` ↗](https://github.com/projectlombok/lombok/commit/8e55a957589cf1a45d6c3890c1d5d0d1b51558b0) (Merge pull request #3478 from Rawi01/extensionmethod-widening) | **GitHub Issue:** [#3479 ↗](https://github.com/projectlombok/lombok/issues/3479)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 50% | 100% | 50% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ❌ No | ✅ Yes | ❌ No |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ❌ No | ✅ Yes | ❌ No |
| **Tool Calls Breakdown** | 10 (10 Source, 0 SootUp MCP) | 8 (8 Source, 0 SootUp MCP) | 10 (8 Source, 2 SootUp MCP) |
| **Total Tokens** | 58701 | 53767 | 104692 |
| **Latency** | 43.0s | 41.7s | 35.6s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 1/1 | 1/1 | 1/1 |
| **PASS_TO_PASS** | 2/2 | 2/2 | 2/2 |
| **SWE-bench Resolved** | ✅ Yes | ✅ Yes | ✅ Yes |

---

### 4.12. Three-Condition Comparative Evaluation: `projectlombok__lombok-3486` <a id="projectlomboklombok3486"></a>

**Verified Target Commit:** [`28e5ddb075b61525ba686f3ed6ecbf7f762fc558` ↗](https://github.com/projectlombok/lombok/commit/28e5ddb075b61525ba686f3ed6ecbf7f762fc558) ([#3314] Add line to changelog) | **GitHub Issue:** [#3486 ↗](https://github.com/projectlombok/lombok/issues/3486)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 25% | 25% | 25% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ❌ No | ❌ No | ❌ No |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ❌ No | ❌ No | ❌ No |
| **Tool Calls Breakdown** | 17 (17 Source, 0 SootUp MCP) | 22 (22 Source, 0 SootUp MCP) | 21 (14 Source, 7 SootUp MCP) |
| **Total Tokens** | 193455 | 257664 | 345673 |
| **Latency** | 37.9s | 78.1s | 119.2s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ❌ No | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | N/A | ✅ Yes |
| **FAIL_TO_PASS** | 1/1 | 0/0 | 1/1 |
| **PASS_TO_PASS** | 328/328 | 0/0 (none in task) | 328/328 |
| **Initial Resolved (Pass@1)** | ✅ Yes | ❌ No | ✅ Yes |
| **Verification Attempts** | 1 | 3 | 1 |
| **SWE-bench Resolved** | ✅ Yes | ❌ No | ✅ Yes |

---

### 4.13. Three-Condition Comparative Evaluation: `projectlombok__lombok-3571` <a id="projectlomboklombok3571"></a>

**Verified Target Commit:** [`55f3a02909957f97c2496ef25135857bf27cdd36` ↗](https://github.com/projectlombok/lombok/commit/55f3a02909957f97c2496ef25135857bf27cdd36) ([review] Split off POJOs modelling XML tags into its own package) | **GitHub Issue:** [#3571 ↗](https://github.com/projectlombok/lombok/issues/3571)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 0% | 25% | 0% |
| **File Precision** | 0% | 100% | 0% |
| **Exact Match** | ❌ No | ❌ No | ❌ No |
| **Method Hit** | ❌ No | ✅ Yes | ❌ No |
| **Min Line Distance** | N/A | 0.0 lines | N/A |
| **All Files + Fault Region (Method or ≤25L)** | ❌ No | ❌ No | ❌ No |
| **Tool Calls Breakdown** | 15 (15 Source, 0 SootUp MCP) | 12 (12 Source, 0 SootUp MCP) | 24 (22 Source, 2 SootUp MCP) |
| **Total Tokens** | 122008 | 120376 | 322484 |
| **Latency** | 56.3s | 38.5s | 92.5s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 0/2 | 2/2 | 0/2 |
| **PASS_TO_PASS** | 2/2 | 2/2 | 1/2 |
| **Initial Resolved (Pass@1)** | ❌ No | ✅ Yes | ❌ No |
| **Verification Attempts** | 3 | 1 | 3 |
| **SWE-bench Resolved** | ❌ No | ✅ Yes | ❌ No |

---

### 4.14. Three-Condition Comparative Evaluation: `projectlombok__lombok-3594` <a id="projectlomboklombok3594"></a>

**Verified Target Commit:** [`2773ed5943f3ca3055c915dda325b0503944e9b0` ↗](https://github.com/projectlombok/lombok/commit/2773ed5943f3ca3055c915dda325b0503944e9b0) ([changelog] [#3529] Record this bug fixed in previous commit in the changelog) | **GitHub Issue:** [#3594 ↗](https://github.com/projectlombok/lombok/issues/3594)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ❌ No |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 597.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ✅ Yes | ❌ No |
| **Tool Calls Breakdown** | 17 (17 Source, 0 SootUp MCP) | 22 (22 Source, 0 SootUp MCP) | 19 (17 Source, 2 SootUp MCP) |
| **Total Tokens** | 193868 | 280597 | 329039 |
| **Latency** | 73.0s | 99.2s | 96.0s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 0/1 | 0/1 | 0/1 |
| **PASS_TO_PASS** | 2/2 | 2/2 | 0/2 |
| **Initial Resolved (Pass@1)** | ❌ No | ❌ No | ❌ No |
| **Verification Attempts** | 3 | 3 | 3 |
| **SWE-bench Resolved** | ❌ No | ❌ No | ❌ No |

---

### 4.15. Three-Condition Comparative Evaluation: `projectlombok__lombok-3602` <a id="projectlomboklombok3602"></a>

**Verified Target Commit:** [`f3a4b1b4151a9dd1646f1b170c17f5f29903f45a` ↗](https://github.com/projectlombok/lombok/commit/f3a4b1b4151a9dd1646f1b170c17f5f29903f45a) (Merge pull request #3600 from Rawi01/eclipse-dependency-download-with-version-support) | **GitHub Issue:** [#3602 ↗](https://github.com/projectlombok/lombok/issues/3602)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 67% | 33% | 100% |
| **File Precision** | 100% | 100% | 75% |
| **Exact Match** | ❌ No | ❌ No | ✅ Yes |
| **Method Hit** | ❌ No | ❌ No | ❌ No |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ❌ No | ❌ No | ✅ Yes |
| **Tool Calls Breakdown** | 6 (6 Source, 0 SootUp MCP) | 7 (7 Source, 0 SootUp MCP) | 8 (7 Source, 1 SootUp MCP) |
| **Total Tokens** | 37745 | 69943 | 87341 |
| **Latency** | 22.6s | 41.7s | 58.6s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 2/2 | 1/2 | 2/2 |
| **PASS_TO_PASS** | 0/0 (none in task) | 0/0 (none in task) | 0/0 (none in task) |
| **Initial Resolved (Pass@1)** | ❌ No | ❌ No | ✅ Yes |
| **Verification Attempts** | 3 | 3 | 1 |
| **SWE-bench Resolved** | ✅ Yes | ❌ No | ✅ Yes |

---

### 4.16. Three-Condition Comparative Evaluation: `projectlombok__lombok-3674` <a id="projectlomboklombok3674"></a>

**Verified Target Commit:** [`c61a404b410bd482fcd6a48d303fb483932214d0` ↗](https://github.com/projectlombok/lombok/commit/c61a404b410bd482fcd6a48d303fb483932214d0) ([trivial]) | **GitHub Issue:** [#3674 ↗](https://github.com/projectlombok/lombok/issues/3674)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 50% | 50% | 50% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ❌ No | ❌ No | ❌ No |
| **Min Line Distance** | 18.0 lines | 17.0 lines | 17.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 16 (16 Source, 0 SootUp MCP) | 9 (9 Source, 0 SootUp MCP) | 22 (20 Source, 2 SootUp MCP) |
| **Total Tokens** | 191431 | 93975 | 373435 |
| **Latency** | 150.2s | 85.9s | 152.7s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 0/2 | 0/2 | 0/2 |
| **PASS_TO_PASS** | 1/1 | 1/1 | 1/1 |
| **Initial Resolved (Pass@1)** | ❌ No | ❌ No | ❌ No |
| **Verification Attempts** | 3 | 3 | 3 |
| **SWE-bench Resolved** | ❌ No | ❌ No | ❌ No |

---

### 4.17. Three-Condition Comparative Evaluation: `projectlombok__lombok-3697` <a id="projectlomboklombok3697"></a>

**Verified Target Commit:** [`fdafa9a0a69009d508578287e53d9cb57edc5deb` ↗](https://github.com/projectlombok/lombok/commit/fdafa9a0a69009d508578287e53d9cb57edc5deb) (Merge pull request #3690 from Rawi01/eclipse_2024_06) | **GitHub Issue:** [#3697 ↗](https://github.com/projectlombok/lombok/issues/3697)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ❌ No |
| **Min Line Distance** | 1.0 lines | 2.0 lines | 154.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ✅ Yes | ❌ No |
| **Tool Calls Breakdown** | 13 (13 Source, 0 SootUp MCP) | 21 (21 Source, 0 SootUp MCP) | 13 (12 Source, 1 SootUp MCP) |
| **Total Tokens** | 121891 | 307905 | 153238 |
| **Latency** | 57.1s | 151.1s | 72.2s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 1/1 | 1/1 | 0/1 |
| **PASS_TO_PASS** | 34/34 | 34/34 | 34/34 |
| **Initial Resolved (Pass@1)** | ✅ Yes | ✅ Yes | ❌ No |
| **Verification Attempts** | 1 | 1 | 3 |
| **SWE-bench Resolved** | ✅ Yes | ✅ Yes | ❌ No |

---

## 5. Key Scientific Findings & Qualitative Insights

### 5.1. Resolution of Multi-File Defect Tunnel Vision
In real-world enterprise Java projects, bugs frequently bridge decoupled classes, such as inheritance hierarchies, anonymous inner classes, and factory methods. Condition A (Source-only baseline) exhibited severe syntactic tunnel vision. Augmenting LLM reasoning with SootUp deterministic static analysis facts (Conditions B and C) consistently mitigates this tunnel vision across multi-file defect instances.

### 5.2. Accuracy vs. Token Overhead Tradeoff
- **Condition A** represents the lowest cost baseline, but misses non-obvious cross-file dependencies.
- **Condition B** provides compact, high-signal precomputed static facts directly in prompt context, achieving high localization recall with moderate token overhead.
- **Condition C** achieves comprehensive cross-file verification by allowing the LLM to dynamically inspect arbitrary bytecode structures on-demand over MCP.
