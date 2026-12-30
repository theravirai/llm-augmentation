# Master 43-Task Thesis Evaluation Summary (`schema_version = 4`, Prompt-Aligned)

> **Benchmark Status:** **43 / 43 tasks (100.0%)**, **129 / 129 condition runs (`A`, `B`, `C`)**, **all `compilation_status = OK`**, **all 43 Condition B `.meta.json` verified at `schema_version = 4`**, **all 43/43 tasks share identical final `system_prompt` hashes** (`A: ee6874cf3e9c`, `B: 7aa75b82ec8c`, `C: 0d5848964b85`), **`baseline_test_passed` recorded on all 129/129 runs**, and **`verification_feedback_mode = sanitized` on all 129/129 runs** (`SootUp 4.0.0`, `MAX_FACTS_CHARS = 13000`, `gpt-oss-120b`, `max_tool_iterations = 30`, `token_budget = 300000`).

---

## 1. Overall Results Across All 6 Repositories (`N = 43`)

| Metric | Cond A (Source Only) | Cond B (AOT SootUp `v4`) | Cond C (Live SootUp MCP) |
| :--- | :---: | :---: | :---: |
| **Mean File Recall** | 77.1% | 82.3% *(+5.2 pp)* | **82.5%** *(+5.4 pp)* |
| **Mean File Precision** | 87.2% | **93.0%** *(+5.8 pp)* | 83.6% |
| **Mean File F1-Score** | 79.7% | **84.2%** *(+4.5 pp)* | 80.2% *(+0.5 pp)* |
| **All Gold Files (`exact_file_match`, R=100%)** | 67.4% (29/43) | **74.4% (32/43)** | **74.4% (32/43)** |
| **Strict Exact Set Match (R=100% & P=100%)** | 65.1% (28/43) | **69.8% (30/43)** | 65.1% (28/43) |
| **Method Hit Rate** | 58.1% (25/43) | **62.8% (27/43)** | 55.8% (24/43) |
| **All Files + Fault Region (Method or ≤25L)** | 60.5% (26/43) | **65.1% (28/43)** | 58.1% (25/43) |
| **`Pass@1` (`v1.0`, no self-test, zero-oracle ✅)** | 48.8% (21/43) | **53.5% (23/43)** *(+4.7 pp)* | 48.8% (21/43) |
| **`Pass@1 + Self-Test` (`v2.0`, zero-oracle ✅, 19/43 w/ frozen test\*\*)** | 46.5% (20/43) | 46.5% (20/43) | **51.2% (22/43)** *(+2.4 pp vs A/B)* |
| **Final Resolved (`Verified@3`, sanitized ⚠️ non-compliant diagnostic\*)** | 65.1% (28/43) | 60.5% (26/43) | 62.8% (27/43) |
| **Total F2P / P2P Passed** | 41/56 / 1302/1310 | **42/59** / 1851/1895 | 35/60 / 2180/2223 |
| **Avg Tool Calls (Src / MCP)** | 10.3 (10.3 / 0.0) | **8.9 (8.9 / 0.0)** | 15.1 (12.4 / 2.7) |
| **Avg Total Tokens / Task** | **91,838** | 96,174 *(+4.7%)* | 194,851 *(2.12× A)* |
| **Avg Execution Latency / Task** | **45.4s** | 50.2s | 71.0s |

---

## 2. Stratified by Gold-Patch Scope (Distinct `.java` Paths)

### 2.1 Multi-File Tasks (`N = 16`, ≥2 distinct `.java` paths)
| Metric | Cond A | Cond B (`v4`) | Cond C (MCP) |
| :--- | :---: | :---: | :---: |
| Mean Recall / Precision / F1 | 57.2% / 84.4% / 64.2% | **65.0% / 96.9% / 72.1%** | 59.3% / 70.6% / 59.7% |
| All Gold Files (`R=100%`) | 31.2% (5/16) | **43.8% (7/16)** *(+12.6 pp)* | 37.5% (6/16) *(+6.3 pp)* |
| Strict Exact Set (`R=100% & P=100%`) | 25.0% (4/16) | **37.5% (6/16)** *(1.5× A)* | 25.0% (4/16) |
| All Files + Fault Region (Method or ≤25L) | 18.8% (3/16) | **31.2% (5/16)** *(1.67× A)* | **31.2% (5/16)** *(1.67× A)* |
| **`Pass@1` (`v1.0`, no self-test, zero-oracle ✅)** | 31.2% (5/16) | **43.8% (7/16)** *(+12.6 pp)* | 37.5% (6/16) *(+6.3 pp)* |
| **`Pass@1 + Self-Test` (`v2.0`, zero-oracle ✅\*\*)** | 25.0% (4/16) | **31.2% (5/16)** *(+6.2 pp)* | **31.2% (5/16)** *(+6.2 pp)* |
| Final Resolved (`Verified@3` ⚠️\*) | 56.2% (9/16) | 43.8% (7/16) | 43.8% (7/16) |
| Avg Tool Calls (Src / MCP) | 11.9 (11.9 / 0.0) | **10.6 (10.6 / 0.0)** | 15.8 (12.9 / 2.9) |
| Avg Tokens / Latency | 116,084 / 61.8s | **107,111 (-7.7%) / 51.8s (-16.2%)** | 210,479 / 74.3s |

### 2.2 Single-File Tasks (`N = 27`, 1 distinct `.java` path)
| Metric | Cond A | Cond B (`v4`) | Cond C (MCP) |
| :--- | :---: | :---: | :---: |
| Mean Recall / Precision / F1 | 88.9% / 88.9% / 88.9% | 92.6% / 90.7% / 91.4% | **96.3% / 91.4% / 92.4%** |
| All Gold Files (`R=100%`) | 88.9% (24/27) | 92.6% (25/27) | **96.3% (26/27)** |
| Strict Exact Set (`R=100% & P=100%`) | **88.9% (24/27)** | **88.9% (24/27)** | **88.9% (24/27)** |
| All Files + Fault Region (Method or ≤25L) | **85.2% (23/27)** | **85.2% (23/27)** | 74.1% (20/27) |
| `Pass@1` (`v1.0` ✅) / `Pass@1 + Self-Test` (`v2.0` ✅\*\*) | **59.3% (16/27)** / 59.3% (16/27) | **59.3% (16/27)** / 55.6% (15/27) | 55.6% (15/27) / **63.0% (17/27)** |
| Final (`Verified@3` ⚠️\*) | 70.4% (19/27) | 70.4% (19/27) | 74.1% (20/27) |
| Avg Tool Calls (Src / MCP) | 9.3 (9.3 / 0.0) | **7.9 (7.9 / 0.0)** | 14.7 (12.1 / 2.6) |
| Avg Tokens / Latency | **77,469 / 35.6s** | 89,693 / 49.2s | 185,590 / 69.0s |

### 2.3 Full-Path Sensitivity (Without Lombok Basename Deduplication)
`MetricsCalculator` deduplicates paths by filename stem, collapsing Lombok's parallel `eclipse/` and `javac/` twins on 5 tasks (`3009`, `3215`, `3371`, `3486`, `3674`). Re-scoring saved `raw_output` `localized_files` by exact relative `.java` path highlights Cond C's twin discovery (`3215`, `3371`):

| Subset | Metric | Cond A | Cond B (`v4`) | Cond C (MCP) |
| :--- | :--- | :---: | :---: | :---: |
| **All (`N = 43`)** | Mean Recall / Precision / F1 | 74.6% / 87.2% / 78.3% | 78.6% / **93.0% / 82.0%** | **81.2%** / 83.6% / 79.6% |
| | All Gold Files (`R=100%`) / Strict Exact | 62.8% (27/43) / 62.8% (27/43) | 67.4% (29/43) / **65.1% (28/43)** | **72.1% (31/43)** / **65.1% (28/43)** |
| **Multi-File (`N = 16`)** | Mean Recall / Precision / F1 | 50.4% / 84.4% / 60.4% | 55.1% / **96.9% / 66.2%** | **55.6%** / 70.6% / 57.9% |
| | All Gold Files (`R=100%`) / Strict Exact | 18.8% (3/16) / 18.8% (3/16) | 25.0% (4/16) / **25.0% (4/16)** | **31.2% (5/16)** / **25.0% (4/16)** |

### 2.4 Zero-Oracle Shared Self-Test Results (`v2.0`, 19/43 Audited Gold Subset)
Reusing Stage-1 traces with **one shared frozen JUnit test per task** (blind to `test_patch` and `A/B/C`; single-shot official hidden SWE-bench eval, `max_verification_retries = 0`; zero `SelfRepro` diff leaks across all 57 runs). Full audit & false-positive catalog: [`docs/13_zero_oracle_self_test_verification_and_audit.md`](../../docs/13_zero_oracle_self_test_verification_and_audit.md).

| Subset | Cond A | Cond B (`v4`) | Cond C (MCP) |
| :--- | :---: | :---: | :---: |
| **`v1.0` `Pass@1` (no self-test, `N=19`)** | 52.6% (10/19) | **63.2% (12/19)** | 52.6% (10/19) |
| **`v2.0` `Pass@1 + Self-Test` (`N=19`)** | 47.4% (9/19) | 47.4% (9/19) | **57.9% (11/19)** |
| **Frozen Self-Test Passed (`N=19`)** | 73.7% (14/19) | **84.2% (16/19)** | 73.7% (14/19) |
| **Avg Self-Test Impl Retries / Repair Tokens** | 0.74 / **13,958** | **0.53** / 14,446 | 0.63 / 17,056 |
| **Combined `v2.0` F2P / P2P (`N=43`)** | 32/58 / 1588/1612 | 33/56 / 1556/1579 | **33/60 / 2169/2223** |

*(Flips `v1.0 → v2.0`: Cond A `+1` [`gson-2311`] / `-2` [`lucene-13170`, `lucene-13301`]; Cond B `0` / `-3` [`druid-14136`, `lucene-13301`, `lombok-3422`]; Cond C `+2` [`gson-2311`, `lombok-3422`] / `-1` [`lucene-13301`]. On `v2.0`, `**` combines the 19 newly evaluated tasks with the 24 tasks retaining their zero-oracle `v1.0` `Pass@1` since no valid reproducing test was produced within 2 attempts.)*

---

## 3. Per-Repository Breakdown

| Repository | `N` | Recall (A / B / C) | Precision (A / B / C) | Strict Exact (A / B / C) | `Pass@1` (A / B / C) | Final (A / B / C) | Avg Tok (A / B / C) | Reports |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `apache/druid` | 5 | 86.7% / 86.7% / 86.7% | 100.0% / 100.0% / 100.0% | 4/5 / 4/5 / 4/5 | 3/5 / **4/5** / 3/5 | **4/5** / **4/5** / 3/5 | 49.3k / 93.7k / 178.5k | [combined](apache__druid/apache_druid_combined_condition_comparison.md) · [notes](apache__druid/apache_druid_analysis_and_notes.md) |
| `apache/lucene` | 9 | 71.1% / 71.1% / **82.2%** | **77.8%** / **77.8%** / 73.0% | 6/9 / 6/9 / 6/9 | 5/9 / 5/9 / 5/9 | 6/9 / 6/9 / **7/9** | 96.6k / 115.1k / 221.6k | [combined](apache__lucene/apache_lucene_combined_condition_comparison.md) · [notes](apache__lucene/apache_lucene_analysis_and_notes.md) |
| `google/gson` | 9 | 94.4% / **100.0%** / 94.4% | **100.0%** / **100.0%** / 94.4% | 8/9 / **9/9** / 8/9 | 5/9 / **6/9** / 5/9 | 7/9 / **8/9** / 7/9 | 38.9k / 49.3k / 126.8k | [combined](google__gson/google_gson_combined_condition_comparison.md) · [notes](google__gson/google_gson_analysis_and_notes.md) |
| `javaparser/javaparser` | 2 | 100.0% / 100.0% / 100.0% | **100.0%** / 75.0% / **100.0%** | **2/2** / 1/2 / **2/2** | 2/2 / 2/2 / 2/2 | 2/2 / 2/2 / 2/2 | 73.0k / **64.9k** / 192.9k | [combined](javaparser__javaparser/javaparser_javaparser_combined_condition_comparison.md) · [notes](javaparser__javaparser/javaparser_javaparser_analysis_and_notes.md) |
| `projectlombok/lombok` | 17 | 64.2% / **74.5%** / 72.1% | 79.4% / **97.1%** / 75.8% | 7/17 / **9/17** / 7/17 | 5/17 / 5/17 / 5/17 | **8/17** / 5/17 / 7/17 | 130.1k / **119.1k** / 219.2k | [combined](projectlombok__lombok/projectlombok_lombok_combined_condition_comparison.md) · [notes](projectlombok__lombok/projectlombok_lombok_analysis_and_notes.md) |
| `reactivex/rxjava` | 1 | 100.0% / 100.0% / 100.0% | 100.0% / 100.0% / 100.0% | 1/1 / 1/1 / 1/1 | 1/1 / 1/1 / 1/1 | 1/1 / 1/1 / 1/1 | 124.5k / **32.6k** / 238.9k | [combined](reactivex__rxjava/reactivex_rxjava_combined_condition_comparison.md) · [notes](reactivex__rxjava/reactivex_rxjava_analysis_and_notes.md) |

---

## 4. Thesis Takeaways (Push vs. Pull vs. Source-Only)

1. **Static analysis unambiguously improves multi-file Java fault localization and zero-oracle `Pass@1`:** On the 16 multi-file tasks, **Condition B (AOT SootUp `v4`)** improves Recall (`+7.8 pp`), Precision (`+12.5 pp`), F1 (`+7.9 pp`), All Gold Files (`31.2% → 43.8%`), Strict Exact Set (`25.0% → 37.5%`), All Files + Fault Region (`18.8% → 31.2%`), and `Pass@1` (`31.2% → 43.8%`) — while using **7.7% fewer tokens (`107.1k` vs `116.1k`) and 16.2% less latency (`51.8s` vs `61.8s`)** than Condition A.
2. **Condition C (On-Demand SootUp MCP) proves complementary pull-based power:** On the full prompt-aligned 43-task suite, Condition C ties Condition B on overall Recall (`82.5%` vs `82.3%`, both `32/43 = 74.4%` `R=100%`), leads **single-file** Recall (`96.3%`, `26/27`), F1 (`92.4%`), and Final Resolved (`74.1%`, `20/27`), matches A & B on single-file Strict Exact Set (`24/27 = 88.9%`), matches B on multi-file `All Files + Fault Region` (`31.2% = 5/16`), and wins standout cases where AOT keyword extraction cannot guess the target API (`lombok-3602`, `lombok-3312`, `lombok-3371`, `lucene-13494`, `lucene-13704`). Its main tradeoff is **lower multi-file precision (`70.6%` vs B's `96.9%`) and `2.0×` token cost vs B** (`194.9k` vs `96.2k`).
3. **⚠️ `Verified@3` Compliance Notice (`*` — Do NOT cite as a valid SWE-bench score):** Although `Verified@3` stripped assertion `expected:`/`but was:` literals (`sanitized`), **64/129 runs** (`A: 22`, `B: 20`, `C: 22`) still fed hidden SWE-bench `FAIL_TO_PASS` / `PASS_TO_PASS` test names and failure diagnostics back into Stage-2 retries (e.g., `DefaultDateTypeAdapterTest#testNullValue`, `testOverlapSecondContainsFirstZeroLengthInterval`, `testPostCompilerPreventNullAnalysis`), inflating `A: +7`, `B: +3`, `C: +6` from `False → True`. Only **Stage-1 FL**, **zero-oracle `v1.0` `Pass@1`** (`B: 23/43` vs `A/C: 21/43`; multi-file `B: 7/16` vs `A: 5/16`, `C: 6/16`), and **zero-oracle `v2.0` `Pass@1 + Self-Test`** (`C: 22/43` vs `A/B: 20/43`; multi-file `B/C: 5/16` vs `A: 4/16`) are boundary-compliant headline metrics.
4. **Why self-generated tests are a double-edged sword (`v1.0 → v2.0`):** `44/57 (77.2%)` runs passed their frozen self-test, yet single-test blind generation can under-specify multi-file/exact-message fixes (`gson-1100`, `gson-2158` A/C, `gson-2479`, `lucene-11760`, `lucene-13494`, `lombok-3602` A/B) or pick the opposite valid contract when an issue is ambiguous (`apache__lucene-13301` asserted `-0.0f == +0.0f` while Lucene's gold patch used `Float.compare`, flipping **all 3 conditions `Y → N`**). Even so, **SootUp beat Source-Only A on multi-file zero-oracle `Pass@1` under both protocols** (`v1.0`: `B 7/16, C 6/16` vs `A 5/16`; `v2.0`: `B 5/16, C 5/16` vs `A 4/16`).

---

## 5. Methodology Notes & Disclosed Caveats

- **Prompt & Schema Parity (`43/43` verified):** All 129 runs share identical per-condition `system_prompt` SHA-256 prefixes (`A: ee6874cf3e9c`, `B: 7aa75b82ec8c`, `C: 0d5848964b85`), `schema_version = 4` facts, `baseline_test_passed` JSON keys, `verification_feedback_mode = sanitized`, and `compilation_status = OK`.
- **Metric Distinction (`exact_file_match` vs. `Strict Exact Set Match`):** Per `metrics.py:186` and `docs/06_evaluation_and_metrics.md`, `exact_file_match` measures `Recall = 100%` (zero missed gold files). Both `Recall = 100%` and `Strict Exact Set Match (R=100% & P=100%)` are reported side-by-side above and in every regenerated `*_combined_condition_comparison.md`.
- **Basename Deduplication in `projectlombok/lombok`:** `MetricsCalculator` deduplicates file stems across Lombok's parallel `eclipse/` and `javac/` packages (`3009`, `3215`, `3371`, `3674` have 2 distinct `.java` paths; `3486` has 6 distinct paths / 4 stems). Section 2 stratifies by actual distinct `.java` path counts.
- **Stage-3 `Patch failed to apply cleanly` (4 of 129 runs, all Lombok, counted as `False`):** `projectlombok__lombok-2792` Cond A, `3052` Cond A, `3215` Cond A, and `3486` Cond B.
- **Per-Repo Nuances:** `google__gson-2479` checks an unstated exact exception string; `apache__lucene-13301` (`1` F2P / `0` P2P) masks `40%` recall (`Rectangle2D` sits outside `Geometry`); `lombok-2792`/`3052` Cond C reflect `gpt-oss-120b` run-to-run variance retained without cherry-picking (see [lombok notes](projectlombok__lombok/projectlombok_lombok_analysis_and_notes.md)).
