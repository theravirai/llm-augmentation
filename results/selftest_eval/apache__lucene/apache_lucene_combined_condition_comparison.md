# Zero-Oracle Self-Test Evaluation (`v2.0`): `apache/lucene`

> **Protocol:** Reuses frozen Stage-1 localizations (`A/B/C`) from `v1.0-thesis-43tasks-aligned` with **ONE shared, frozen self-generated JUnit test per task** (`gpt-oss-120b`, blind to `test_patch` and `A/B/C`), bounded implementation retries (`max_self_test_retries = 2`), zero test files in `model_patch`, and a **single-shot official hidden SWE-bench evaluation (`max_verification_retries = 0`)**.

- **Repository:** [`apache/lucene`](https://github.com/apache/lucene)
- **Audited-Valid Tasks Evaluated:** 5
- **Report Date:** December 2026
- **Companion Analysis:** [`apache_lucene_analysis_and_notes.md`](apache_lucene_analysis_and_notes.md) · **New here?** [`../README.md` (reader guide & glossary)](../README.md) · [`docs/13`](../../../docs/13_zero_oracle_self_test_verification_and_audit.md)

---

## 1. Aggregated Summary (`N = 5` Audited-Valid Tasks)

| Metric | Cond A (Source Only) | Cond B (AOT SootUp `v4`) | Cond C (Live SootUp MCP) |
| :--- | :---: | :---: | :---: |
| Mean File Recall (reused Stage-1) | 88.0% | 88.0% | 88.0% |
| Mean File Precision (reused Stage-1) | 100.0% | 100.0% | 88.0% |
| Mean File F1 (reused Stage-1) | 91.4% | 91.4% | 88.0% |
| All Gold Files (`R=100%`) / Strict Exact | 4/5 / 4/5 | 4/5 / 4/5 | 4/5 / 4/5 |
| **`v1.0` `Pass@1` (no self-test, zero-oracle)** | 3/5 (60.0%) | 3/5 (60.0%) | 3/5 (60.0%) |
| **`v2.0` `Pass@1 + Self-Test` (single-shot hidden)** | **1/5** (20.0%) | **2/5** (40.0%) | **2/5** (40.0%) |
| Frozen Self-Test Passed on Patch | 4/5 | 5/5 | 4/5 |
| Avg Self-Test Impl Retries | 1.40 | 1.00 | 1.40 |
| Total `FAIL_TO_PASS` Passed | 1/5 | 2/5 | 2/5 |
| Total `PASS_TO_PASS` Passed | 37/38 | 38/38 | 38/38 |
| Avg Stage-2 Repair Tokens / Task | 16,649 | 14,797 | 23,811 |
| Avg Stage-2 Repair / Stage-3 Eval Latency | 690.5s / 285.5s | 567.2s / 270.0s | 700.2s / 256.0s |

---

## 2. Multi-Task Comparative Matrix

| Task ID | Commit | Scope | Shared Self-Test (`kind`, `gen_att`) | `v1.0` `P@1` (A/B/C) | Self-Test Passed (A/B/C) | `v2.0` `P@1` (A/B/C) | F2P (A/B/C) | P2P (A/B/C) |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| [`apache__lucene-11760`](#apachelucene11760) | [`0ea80356` ↗](https://github.com/apache/lucene/commit/0ea8035612344e861bbdeaffca2255e5e1480a6a) | Single-file (1) | `TestSelfRepro_11760` (`assertion`, att 1) | ❌ / ❌ / ❌ | ✅ / ✅ / ✅ | ❌ / ❌ / ❌ | 0/1 / 0/1 / 0/1 | 11/11 / 11/11 / 11/11 |
| [`apache__lucene-12196`](#apachelucene12196) | [`0651d257` ↗](https://github.com/apache/lucene/commit/0651d25713dde144df6541663b18accbc93cdc64) | Single-file (1) | `TestSelfRepro_12196` (`assertion`, att 2) | ✅ / ✅ / ✅ | ✅ / ✅ / ✅ | ✅ / ✅ / ✅ | 1/1 / 1/1 / 1/1 | 11/11 / 11/11 / 11/11 |
| [`apache__lucene-13170`](#apachelucene13170) | [`3f441356` ↗](https://github.com/apache/lucene/commit/3f4413567d2d41ecee16fcfe2c91a4b84bec0df8) | Single-file (1) | `TestSelfRepro_13170` (`exception`, att 2) | ✅ / ✅ / ✅ | — / ✅ / ✅ | ❌ / ✅ / ✅ | 0/1 / 1/1 / 1/1 | 7/8 / 8/8 / 8/8 |
| [`apache__lucene-13301`](#apachelucene13301) | [`0345fcab` ↗](https://github.com/apache/lucene/commit/0345fcabb3ceb71fb39c1aa77502bae220f259ca) | Multi-file (5) | `TestSelfRepro_13301` (`assertion`, att 2) | ✅ / ✅ / ✅ | ✅ / ✅ / ❌ | ❌ / ❌ / ❌ | 0/1 / 0/1 / 0/1 | 0/0 / 0/0 / 0/0 |
| [`apache__lucene-13494`](#apachelucene13494) | [`ab291210` ↗](https://github.com/apache/lucene/commit/ab291210db08276fef1b52bf7b840d431e96ce08) | Single-file (1) | `TestSelfRepro_13494` (`exception`, att 2) | ❌ / ❌ / ❌ | ✅ / ✅ / ✅ | ❌ / ❌ / ❌ | 0/1 / 0/1 / 0/1 | 8/8 / 8/8 / 8/8 |

---

## 3. Individual Task Comparative Tables

<details>
<summary><strong>Quick Glossary — What do these table rows mean?</strong> (click to expand, or see <a href="../README.md"><code>results/selftest_eval/README.md</code></a>)</summary>

| Term | Plain-English Meaning |
| :--- | :--- |
| `gen_tokens` | One-time LLM tokens spent generating & verifying the shared test across A/B/C (separate from `Total Tokens`). |
| `File Recall` / `File Precision` | % of real gold files found / % of predicted files that were actually in the gold patch. |
| `Exact Match` | `✅ Yes` if **all** gold files were found (`Recall = 100%`; `Strict Exact` in Section 1 also requires `Precision = 100%`). |
| `Method Hit` / `Min Line Distance` | Whether a predicted method name matches the gold patch / closest line gap (`0.0` = exact line hit). |
| `All Files + Fault Region (Method or ≤25L)` | `Exact Match` **and** (`Method Hit`, exact line hit, or within `25` lines of a gold edit). |
| `Tool Calls Breakdown` / `Total Tokens` / `Latency` | Stage-1 localization tool calls (`Source` vs `SootUp MCP`), tokens, and seconds (Stage-2 repair cost is in Section 1). |
| `Patch Generated` / `Container Compile Pass` | Non-empty diff produced / final patch compiled cleanly in Docker. |
| `Self-Test Valid (Base Fail)` | Shared test compiled & **failed** on unpatched buggy code, and passed manual audit. |
| `Self-Test Passed (Patch)` | Whether the patch passed the frozen test (`N/A` / `—` = stopped at compile or baseline check first). |
| `Self-Test Impl Retries` | Code-revision retries after compile, baseline, or self-test failure (`0`–`2`). |
| `FAIL_TO_PASS` / `PASS_TO_PASS` | Hidden tests proving the bug is fixed (`F2P`) / no existing behavior broke (`P2P`). |
| `SWE-bench Resolved` | Final single-shot verdict: `✅ Yes` only when **all** F2P and **all** P2P tests pass. |

</details>

### 3.1. `apache__lucene-11760` <a id="apachelucene11760"></a>

**Verified Base Commit:** [`0ea8035612344e861bbdeaffca2255e5e1480a6a` ↗](https://github.com/apache/lucene/commit/0ea8035612344e861bbdeaffca2255e5e1480a6a) (LUCENE-10592 Better estimate memory for HNSW graph (#11743)) | **Shared Test:** `org.apache.lucene.queries.intervals.TestSelfRepro_11760` (`lucene/queries/src/test/org/apache/lucene/queries/intervals/TestSelfRepro_11760.java`, `gen_tokens=98,893`)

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
| **Self-Test Valid (Base Fail)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Passed (Patch)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Impl Retries** | 1 | 1 | 1 |
| **FAIL_TO_PASS** | 0/1 | 0/1 | 0/1 |
| **PASS_TO_PASS** | 11/11 | 11/11 | 11/11 |
| **SWE-bench Resolved** | ❌ No | ❌ No | ❌ No |

---

### 3.2. `apache__lucene-12196` <a id="apachelucene12196"></a>

**Verified Base Commit:** [`0651d25713dde144df6541663b18accbc93cdc64` ↗](https://github.com/apache/lucene/commit/0651d25713dde144df6541663b18accbc93cdc64) (Fixup TestLongValueFacetCounts after GITHUB#11744. (#12192)) | **Shared Test:** `org.apache.lucene.queryparser.classic.TestSelfRepro_12196` (`lucene/queryparser/src/test/org/apache/lucene/queryparser/classic/TestSelfRepro_12196.java`, `gen_tokens=237,450`)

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
| **Self-Test Valid (Base Fail)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Passed (Patch)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Impl Retries** | 1 | 1 | 1 |
| **FAIL_TO_PASS** | 1/1 | 1/1 | 1/1 |
| **PASS_TO_PASS** | 11/11 | 11/11 | 11/11 |
| **SWE-bench Resolved** | ✅ Yes | ✅ Yes | ✅ Yes |

---

### 3.3. `apache__lucene-13170` <a id="apachelucene13170"></a>

**Verified Base Commit:** [`3f4413567d2d41ecee16fcfe2c91a4b84bec0df8` ↗](https://github.com/apache/lucene/commit/3f4413567d2d41ecee16fcfe2c91a4b84bec0df8) (Fix TestFloatVectorSimilarityQuery.testBoostQuery (#13176)) | **Shared Test:** `org.apache.lucene.analysis.opennlp.TestSelfRepro_13170` (`lucene/analysis/opennlp/src/test/org/apache/lucene/analysis/opennlp/TestSelfRepro_13170.java`, `gen_tokens=113,764`)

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
| **Baseline Smoke Test** | ❌ No | ✅ Yes | ✅ Yes |
| **Self-Test Valid (Base Fail)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Passed (Patch)** | N/A | ✅ Yes | ✅ Yes |
| **Self-Test Impl Retries** | 1 | 1 | 1 |
| **FAIL_TO_PASS** | 0/1 | 1/1 | 1/1 |
| **PASS_TO_PASS** | 7/8 | 8/8 | 8/8 |
| **SWE-bench Resolved** | ❌ No | ✅ Yes | ✅ Yes |

---

### 3.4. `apache__lucene-13301` <a id="apachelucene13301"></a>

**Verified Base Commit:** [`0345fcabb3ceb71fb39c1aa77502bae220f259ca` ↗](https://github.com/apache/lucene/commit/0345fcabb3ceb71fb39c1aa77502bae220f259ca) (UnifiedHighlighter highlight on multiple fields (#13268)) | **Shared Test:** `org.apache.lucene.geo.TestSelfRepro_13301` (`lucene/core/src/test/org/apache/lucene/geo/TestSelfRepro_13301.java`, `gen_tokens=43,952`)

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
| **Self-Test Valid (Base Fail)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Passed (Patch)** | ✅ Yes | ✅ Yes | ❌ No |
| **Self-Test Impl Retries** | 2 | 1 | 2 |
| **FAIL_TO_PASS** | 0/1 | 0/1 | 0/1 |
| **PASS_TO_PASS** | 0/0 (none in task) | 0/0 (none in task) | 0/0 (none in task) |
| **SWE-bench Resolved** | ❌ No | ❌ No | ❌ No |

---

### 3.5. `apache__lucene-13494` <a id="apachelucene13494"></a>

**Verified Base Commit:** [`ab291210db08276fef1b52bf7b840d431e96ce08` ↗](https://github.com/apache/lucene/commit/ab291210db08276fef1b52bf7b840d431e96ce08) (Removed changes entry for #13315 entirely as it'll appear in 9.11.1 section, once released.) | **Shared Test:** `org.apache.lucene.facet.TestSelfRepro_13494` (`lucene/facet/src/test/org/apache/lucene/facet/TestSelfRepro_13494.java`, `gen_tokens=138,184`)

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
| **Self-Test Valid (Base Fail)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Passed (Patch)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Impl Retries** | 2 | 1 | 2 |
| **FAIL_TO_PASS** | 0/1 | 0/1 | 0/1 |
| **PASS_TO_PASS** | 8/8 | 8/8 | 8/8 |
| **SWE-bench Resolved** | ❌ No | ❌ No | ❌ No |

---
