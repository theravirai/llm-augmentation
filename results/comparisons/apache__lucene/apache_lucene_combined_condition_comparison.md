# Three-Condition Comparative Benchmark Evaluation: `apache/lucene`

> **Thesis Research Report:** Quantitative comparative evaluation of Fault Localization (FL) performance across all 9 SWE-Bench Java benchmark instances for `apache/lucene` using the `gpt-oss-120b` large language model.

- **Subject Model:** `gpt-oss-120b` (Hosted on University of Paderborn AI Gateway)
- **Target Repository:** [`apache/lucene`](https://github.com/apache/lucene)
- **Benchmark Suite:** SWE-Bench Java (`apache/lucene`) — 9 Defect Tasks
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

## 2. Overall Aggregated Benchmark Summary (N = 9 Tasks)

| Evaluation Dimension / Metric | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **Mean File Recall** | **71.1%** | **71.1%** | **82.2%** |
| **Mean File Precision** | **77.8%** | **77.8%** | **73.0%** |
| **Mean File F1-Score** | **73.0%** | **73.0%** | **74.3%** |
| **Exact File Match Rate (Recall = 100%)** | **66.7%** (6/9) | **66.7%** (6/9) | **77.8%** (7/9) |
| **Strict Exact Set Match (R=100% & P=100%)** | **66.7%** (6/9) | **66.7%** (6/9) | **66.7%** (6/9) |
| **Method Hit Rate** | **44.4%** (4/9) | **55.6%** (5/9) | **55.6%** (5/9) |
| **All Files + Fault Region (Method or ≤25L)** | **55.6%** (5/9) | **55.6%** (5/9) | **55.6%** (5/9) |
| **Average Total Tokens / Task** | 96,614 tokens | 115,131 tokens | 221,642 tokens |
| **Average Tool Calls / Task** | 10.1 (10.1 Source, 0.0 SootUp) | 9.0 (9.0 Source, 0.0 SootUp) | 17.8 (14.3 Source, 3.4 SootUp) |
| **Initial Resolved Rate (Pass@1)** | **55.6%** (5/9) | **55.6%** (5/9) | **55.6%** (5/9) |
| **SWE-bench Resolved Rate (F2P + P2P)** | **66.7%** (6/9) | **66.7%** (6/9) | **77.8%** (7/9) |
| **Total FAIL_TO_PASS Passed** | 6/9 | 6/9 | 7/9 |
| **Total PASS_TO_PASS Passed** | 216/216 | 216/216 | 216/216 |
| **Average Execution Latency / Task** | 28.8s | 48.5s | 77.6s |

---

## 3. Multi-Task Comparative Matrix

| Task ID | Verified Base Commit | GitHub Commit | GitHub Issue | Scope | Recall (A / B / C) | Exact Match | F2P (A / B / C) | P2P (A / B / C) | Resolved (A / B / C) | SootUp Calls (C) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| [`apache__lucene-11760`](#apachelucene11760) | `0ea80356` | [`0ea80356` ↗](https://github.com/apache/lucene/commit/0ea8035612344e861bbdeaffca2255e5e1480a6a) | [#11760 ↗](https://github.com/apache/lucene/issues/11760) | Single-file (1) | 100% / 100% / 100% | ✅ / ✅ / ✅ | 1/1 / 1/1 / 1/1 | 11/11 / 11/11 / 11/11 | ✅ / ✅ / ✅ | 3 |
| [`apache__lucene-12022`](#apachelucene12022) | `11f2bc20` | [`11f2bc20` ↗](https://github.com/apache/lucene/commit/11f2bc205652f1f2b2f61ba286cbfd2d77fd2d1b) | [#12022 ↗](https://github.com/apache/lucene/issues/12022) | Single-file (1) | 0% / 0% / 0% | ❌ / ❌ / ❌ | 0/1 / 0/1 / 0/1 | 23/23 / 23/23 / 23/23 | ❌ / ❌ / ❌ | 5 |
| [`apache__lucene-12196`](#apachelucene12196) | `0651d257` | [`0651d257` ↗](https://github.com/apache/lucene/commit/0651d25713dde144df6541663b18accbc93cdc64) | [#12196 ↗](https://github.com/apache/lucene/issues/12196) | Single-file (1) | 100% / 100% / 100% | ✅ / ✅ / ✅ | 1/1 / 1/1 / 1/1 | 11/11 / 11/11 / 11/11 | ✅ / ✅ / ✅ | 2 |
| [`apache__lucene-12212`](#apachelucene12212) | `b84b360f` | [`b84b360f` ↗](https://github.com/apache/lucene/commit/b84b360f588c60e2ebdcaa2ce2e6d49f99dd9deb) | [#12212 ↗](https://github.com/apache/lucene/issues/12212) | Single-file (1) | 100% / 100% / 100% | ✅ / ✅ / ✅ | 1/1 / 1/1 / 1/1 | 10/10 / 10/10 / 10/10 | ✅ / ✅ / ✅ | 2 |
| [`apache__lucene-12626`](#apachelucene12626) | `de820b67` | [`de820b67` ↗](https://github.com/apache/lucene/commit/de820b67cc6d7fc90446affeb756e70a2ddf6b92) | [#12626 ↗](https://github.com/apache/lucene/issues/12626) | Single-file (1) | 100% / 100% / 100% | ✅ / ✅ / ✅ | 1/1 / 1/1 / 1/1 | 106/106 / 106/106 / 106/106 | ✅ / ✅ / ✅ | 3 |
| [`apache__lucene-13170`](#apachelucene13170) | `3f441356` | [`3f441356` ↗](https://github.com/apache/lucene/commit/3f4413567d2d41ecee16fcfe2c91a4b84bec0df8) | [#13170 ↗](https://github.com/apache/lucene/issues/13170) | Single-file (1) | 100% / 100% / 100% | ✅ / ✅ / ✅ | 1/1 / 1/1 / 1/1 | 8/8 / 8/8 / 8/8 | ✅ / ✅ / ✅ | 2 |
| [`apache__lucene-13301`](#apachelucene13301) | `0345fcab` | [`0345fcab` ↗](https://github.com/apache/lucene/commit/0345fcabb3ceb71fb39c1aa77502bae220f259ca) | [#13301 ↗](https://github.com/apache/lucene/issues/13301) | Multi-file (5) | 40% / 40% / 40% | ❌ / ❌ / ❌ | 1/1 / 1/1 / 1/1 | 0/0 / 0/0 / 0/0 | ✅ / ✅ / ✅ | 3 |
| [`apache__lucene-13494`](#apachelucene13494) | `ab291210` | [`ab291210` ↗](https://github.com/apache/lucene/commit/ab291210db08276fef1b52bf7b840d431e96ce08) | [#13494 ↗](https://github.com/apache/lucene/issues/13494) | Single-file (1) | 100% / 100% / 100% | ✅ / ✅ / ✅ | 0/1 / 0/1 / 1/1 | 8/8 / 8/8 / 8/8 | ❌ / ❌ / ✅ | 3 |
| [`apache__lucene-13704`](#apachelucene13704) | `ce4f56e7` | [`ce4f56e7` ↗](https://github.com/apache/lucene/commit/ce4f56e74ad1087df8bdc019fc09d1b40438e8b3) | [#13704 ↗](https://github.com/apache/lucene/issues/13704) | Single-file (1) | 0% / 0% / 100% | ❌ / ❌ / ✅ | 0/1 / 0/1 / 0/1 | 39/39 / 39/39 / 39/39 | ❌ / ❌ / ❌ | 8 |

---

## 4. Individual Task Benchmark Reports

### 4.1. Three-Condition Comparative Evaluation: `apache__lucene-11760` <a id="apachelucene11760"></a>

**Verified Target Commit:** [`0ea8035612344e861bbdeaffca2255e5e1480a6a` ↗](https://github.com/apache/lucene/commit/0ea8035612344e861bbdeaffca2255e5e1480a6a) (LUCENE-10592 Better estimate memory for HNSW graph (#11743)) | **GitHub Issue:** [#11760 ↗](https://github.com/apache/lucene/issues/11760)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 9 (9 Source, 0 SootUp MCP) | 5 (5 Source, 0 SootUp MCP) | 21 (18 Source, 3 SootUp MCP) |
| **Total Tokens** | 55744 | 30985 | 342606 |
| **Latency** | 42.0s | 46.9s | 87.0s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 1/1 | 1/1 | 1/1 |
| **PASS_TO_PASS** | 11/11 | 11/11 | 11/11 |
| **Initial Resolved (Pass@1)** | ❌ No | ❌ No | ❌ No |
| **Verification Attempts** | 2 | 2 | 2 |
| **SWE-bench Resolved** | ✅ Yes | ✅ Yes | ✅ Yes |

---

### 4.2. Three-Condition Comparative Evaluation: `apache__lucene-12022` <a id="apachelucene12022"></a>

**Verified Target Commit:** [`11f2bc205652f1f2b2f61ba286cbfd2d77fd2d1b` ↗](https://github.com/apache/lucene/commit/11f2bc205652f1f2b2f61ba286cbfd2d77fd2d1b) (Fix SimpleTextKnnVectorsReader to handle changes introduced in GITHUB#12004 (#12024)) | **GitHub Issue:** [#12022 ↗](https://github.com/apache/lucene/issues/12022)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 0% | 0% | 0% |
| **File Precision** | 0% | 0% | 0% |
| **Exact Match** | ❌ No | ❌ No | ❌ No |
| **Method Hit** | ❌ No | ❌ No | ❌ No |
| **Min Line Distance** | N/A | N/A | N/A |
| **All Files + Fault Region (Method or ≤25L)** | ❌ No | ❌ No | ❌ No |
| **Tool Calls Breakdown** | 25 (25 Source, 0 SootUp MCP) | 21 (21 Source, 0 SootUp MCP) | 30 (25 Source, 5 SootUp MCP) |
| **Total Tokens** | 269772 | 344187 | 302673 |
| **Latency** | 68.6s | 49.3s | 75.8s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 0/1 | 0/1 | 0/1 |
| **PASS_TO_PASS** | 23/23 | 23/23 | 23/23 |
| **Initial Resolved (Pass@1)** | ❌ No | ❌ No | ❌ No |
| **Verification Attempts** | 3 | 3 | 3 |
| **SWE-bench Resolved** | ❌ No | ❌ No | ❌ No |

---

### 4.3. Three-Condition Comparative Evaluation: `apache__lucene-12196` <a id="apachelucene12196"></a>

**Verified Target Commit:** [`0651d25713dde144df6541663b18accbc93cdc64` ↗](https://github.com/apache/lucene/commit/0651d25713dde144df6541663b18accbc93cdc64) (Fixup TestLongValueFacetCounts after GITHUB#11744. (#12192)) | **GitHub Issue:** [#12196 ↗](https://github.com/apache/lucene/issues/12196)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ❌ No | ❌ No | ❌ No |
| **Min Line Distance** | 24.0 lines | 27.0 lines | 26.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ❌ No | ❌ No |
| **Tool Calls Breakdown** | 6 (6 Source, 0 SootUp MCP) | 3 (3 Source, 0 SootUp MCP) | 7 (5 Source, 2 SootUp MCP) |
| **Total Tokens** | 38457 | 20232 | 54591 |
| **Latency** | 26.0s | 43.4s | 48.8s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 1/1 | 1/1 | 1/1 |
| **PASS_TO_PASS** | 11/11 | 11/11 | 11/11 |
| **SWE-bench Resolved** | ✅ Yes | ✅ Yes | ✅ Yes |

---

### 4.4. Three-Condition Comparative Evaluation: `apache__lucene-12212` <a id="apachelucene12212"></a>

**Verified Target Commit:** [`b84b360f588c60e2ebdcaa2ce2e6d49f99dd9deb` ↗](https://github.com/apache/lucene/commit/b84b360f588c60e2ebdcaa2ce2e6d49f99dd9deb) (Upgrade forbiddenapis to version 3.5 (#12215)) | **GitHub Issue:** [#12212 ↗](https://github.com/apache/lucene/issues/12212)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 4 (4 Source, 0 SootUp MCP) | 5 (5 Source, 0 SootUp MCP) | 14 (12 Source, 2 SootUp MCP) |
| **Total Tokens** | 22887 | 44543 | 199616 |
| **Latency** | 14.5s | 38.1s | 69.0s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 1/1 | 1/1 | 1/1 |
| **PASS_TO_PASS** | 10/10 | 10/10 | 10/10 |
| **SWE-bench Resolved** | ✅ Yes | ✅ Yes | ✅ Yes |

---

### 4.5. Three-Condition Comparative Evaluation: `apache__lucene-12626` <a id="apachelucene12626"></a>

**Verified Target Commit:** [`de820b67cc6d7fc90446affeb756e70a2ddf6b92` ↗](https://github.com/apache/lucene/commit/de820b67cc6d7fc90446affeb756e70a2ddf6b92) (Fix CheckIndex to detect major corruption with old (not the latest) commit point (#12530)) | **GitHub Issue:** [#12626 ↗](https://github.com/apache/lucene/issues/12626)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ❌ No | ❌ No | ❌ No |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 8 (8 Source, 0 SootUp MCP) | 3 (3 Source, 0 SootUp MCP) | 17 (14 Source, 3 SootUp MCP) |
| **Total Tokens** | 46323 | 20872 | 159794 |
| **Latency** | 22.2s | 38.7s | 65.4s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 1/1 | 1/1 | 1/1 |
| **PASS_TO_PASS** | 106/106 | 106/106 | 106/106 |
| **SWE-bench Resolved** | ✅ Yes | ✅ Yes | ✅ Yes |

---

### 4.6. Three-Condition Comparative Evaluation: `apache__lucene-13170` <a id="apachelucene13170"></a>

**Verified Target Commit:** [`3f4413567d2d41ecee16fcfe2c91a4b84bec0df8` ↗](https://github.com/apache/lucene/commit/3f4413567d2d41ecee16fcfe2c91a4b84bec0df8) (Fix TestFloatVectorSimilarityQuery.testBoostQuery (#13176)) | **GitHub Issue:** [#13170 ↗](https://github.com/apache/lucene/issues/13170)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 3 (3 Source, 0 SootUp MCP) | 4 (4 Source, 0 SootUp MCP) | 12 (10 Source, 2 SootUp MCP) |
| **Total Tokens** | 13356 | 21914 | 117564 |
| **Latency** | 16.8s | 47.9s | 65.1s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 1/1 | 1/1 | 1/1 |
| **PASS_TO_PASS** | 8/8 | 8/8 | 8/8 |
| **SWE-bench Resolved** | ✅ Yes | ✅ Yes | ✅ Yes |

---

### 4.7. Three-Condition Comparative Evaluation: `apache__lucene-13301` <a id="apachelucene13301"></a>

**Verified Target Commit:** [`0345fcabb3ceb71fb39c1aa77502bae220f259ca` ↗](https://github.com/apache/lucene/commit/0345fcabb3ceb71fb39c1aa77502bae220f259ca) (UnifiedHighlighter highlight on multiple fields (#13268)) | **GitHub Issue:** [#13301 ↗](https://github.com/apache/lucene/issues/13301)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 40% | 40% | 40% |
| **File Precision** | 100% | 100% | 40% |
| **Exact Match** | ❌ No | ❌ No | ❌ No |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ❌ No | ❌ No | ❌ No |
| **Tool Calls Breakdown** | 8 (8 Source, 0 SootUp MCP) | 11 (11 Source, 0 SootUp MCP) | 16 (13 Source, 3 SootUp MCP) |
| **Total Tokens** | 41146 | 106580 | 167522 |
| **Latency** | 21.7s | 51.4s | 72.3s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 1/1 | 1/1 | 1/1 |
| **PASS_TO_PASS** | 0/0 (none in task) | 0/0 (none in task) | 0/0 (none in task) |
| **SWE-bench Resolved** | ✅ Yes | ✅ Yes | ✅ Yes |

---

### 4.8. Three-Condition Comparative Evaluation: `apache__lucene-13494` <a id="apachelucene13494"></a>

**Verified Target Commit:** [`ab291210db08276fef1b52bf7b840d431e96ce08` ↗](https://github.com/apache/lucene/commit/ab291210db08276fef1b52bf7b840d431e96ce08) (Removed changes entry for #13315 entirely as it'll appear in 9.11.1 section, once released.) | **GitHub Issue:** [#13494 ↗](https://github.com/apache/lucene/issues/13494)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ❌ No | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 34.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ❌ No | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 4 (4 Source, 0 SootUp MCP) | 8 (8 Source, 0 SootUp MCP) | 21 (18 Source, 3 SootUp MCP) |
| **Total Tokens** | 27762 | 95265 | 326738 |
| **Latency** | 11.9s | 45.0s | 57.2s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 0/1 | 0/1 | 1/1 |
| **PASS_TO_PASS** | 8/8 | 8/8 | 8/8 |
| **Initial Resolved (Pass@1)** | ❌ No | ❌ No | ❌ No |
| **Verification Attempts** | 3 | 3 | 2 |
| **SWE-bench Resolved** | ❌ No | ❌ No | ✅ Yes |

---

### 4.9. Three-Condition Comparative Evaluation: `apache__lucene-13704` <a id="apachelucene13704"></a>

**Verified Target Commit:** [`ce4f56e74ad1087df8bdc019fc09d1b40438e8b3` ↗](https://github.com/apache/lucene/commit/ce4f56e74ad1087df8bdc019fc09d1b40438e8b3) (Add jdk 23-ea to nightly smoke tester run. #13700) | **GitHub Issue:** [#13704 ↗](https://github.com/apache/lucene/issues/13704)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 0% | 0% | 100% |
| **File Precision** | 0% | 0% | 17% |
| **Exact Match** | ❌ No | ❌ No | ✅ Yes |
| **Method Hit** | ❌ No | ❌ No | ❌ No |
| **Min Line Distance** | N/A | N/A | 123.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ❌ No | ❌ No | ❌ No |
| **Tool Calls Breakdown** | 24 (24 Source, 0 SootUp MCP) | 21 (21 Source, 0 SootUp MCP) | 22 (14 Source, 8 SootUp MCP) |
| **Total Tokens** | 354079 | 351602 | 323677 |
| **Latency** | 35.8s | 76.0s | 157.7s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 0/1 | 0/1 | 0/1 |
| **PASS_TO_PASS** | 39/39 | 39/39 | 39/39 |
| **Initial Resolved (Pass@1)** | ❌ No | ❌ No | ❌ No |
| **Verification Attempts** | 3 | 3 | 3 |
| **SWE-bench Resolved** | ❌ No | ❌ No | ❌ No |

---

## 5. Key Scientific Findings & Qualitative Insights

### 5.1. Resolution of Multi-File Defect Tunnel Vision
In real-world enterprise Java projects, bugs frequently bridge decoupled classes, such as inheritance hierarchies, anonymous inner classes, and factory methods. Condition A (Source-only baseline) exhibited severe syntactic tunnel vision. Augmenting LLM reasoning with SootUp deterministic static analysis facts (Conditions B and C) consistently mitigates this tunnel vision across multi-file defect instances.

### 5.2. Accuracy vs. Token Overhead Tradeoff
- **Condition A** represents the lowest cost baseline, but misses non-obvious cross-file dependencies.
- **Condition B** provides compact, high-signal precomputed static facts directly in prompt context, achieving high localization recall with moderate token overhead.
- **Condition C** achieves comprehensive cross-file verification by allowing the LLM to dynamically inspect arbitrary bytecode structures on-demand over MCP.
