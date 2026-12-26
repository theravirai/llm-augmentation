# Master 43-Task Thesis Evaluation Summary (`schema_version = 4`)

> **Benchmark Status:** **43 / 43 tasks (100.0%)**, **129 / 129 condition runs (`A`, `B`, `C`)**, **all `compilation_status = OK`**, **all 43 Condition B `.meta.json` verified at `schema_version = 4`** (`SootUp 4.0.0`, `MAX_FACTS_CHARS = 13000`, `gpt-oss-120b`, `max_tool_iterations = 30`, `token_budget = 300000`, `--swebench-eval --verification-feedback sanitized`).

---

## 1. Overall Results Across All 6 Repositories (`N = 43`)

| Metric | Cond A (Source Only) | Cond B (AOT SootUp `v4`) | Cond C (Live SootUp MCP) |
| :--- | :---: | :---: | :---: |
| **Mean File Recall** | 75.9% | 82.3% *(+6.4 pp)* | **82.5%** *(+6.6 pp)* |
| **Mean File Precision** | 87.2% | **93.0%** *(+5.8 pp)* | 79.8% |
| **Mean File F1-Score** | 78.9% | **84.2%** *(+5.3 pp)* | 77.5% |
| **All Gold Files (`exact_file_match`, R=100%)** | 65.1% (28/43) | **74.4% (32/43)** | **74.4% (32/43)** |
| **Strict Exact Set Match (R=100% & P=100%)** | 62.8% (27/43) | **69.8% (30/43)** | 58.1% (25/43) |
| **Method Hit Rate** | 58.1% (25/43) | **62.8% (27/43)** | 55.8% (24/43) |
| **All Files + Fault Region (Method or ≤25L)** | 58.1% (25/43) | **65.1% (28/43)** | 58.1% (25/43) |
| **`Pass@1` (Initial Resolved, zero-oracle)** | 48.8% (21/43) | **55.8% (24/43)** *(+7.0 pp)* | 48.8% (21/43) |
| **Final Resolved (`Verified@3`, sanitized)** | **62.8% (27/43)** | 60.5% (26/43) | **62.8% (27/43)** |
| **Total F2P / P2P Passed** | 40/56 / 1298/1310 | **42/59** / 1851/1895 | 35/60 / 2180/2223 |
| **Avg Tool Calls (Src / MCP)** | 9.7 (9.7 / 0.0) | **8.7 (8.7 / 0.0)** | 15.5 (12.4 / 3.0) |
| **Avg Total Tokens / Task** | **87,974** | 94,872 *(+7.8%)* | 199,886 *(2.27× A)* |
| **Avg Execution Latency / Task** | **44.9s** | 49.6s | 73.3s |

---

## 2. Stratified by Gold-Patch Scope (Distinct `.java` Paths)

### 2.1 Multi-File Tasks (`N = 16`, ≥2 distinct `.java` paths)
| Metric | Cond A | Cond B (`v4`) | Cond C (MCP) |
| :--- | :---: | :---: | :---: |
| Mean Recall / Precision / F1 | 54.1% / 84.4% / 62.1% | **65.0% / 96.9% / 72.1%** | 59.3% / 70.6% / 59.7% |
| All Gold Files (`R=100%`) | 25.0% (4/16) | **43.8% (7/16)** *(+18.8 pp)* | 37.5% (6/16) *(+12.5 pp)* |
| Strict Exact Set (`R=100% & P=100%`) | 18.8% (3/16) | **37.5% (6/16)** *(2.0× A)* | 25.0% (4/16) |
| All Files + Fault Region (Method or ≤25L) | 12.5% (2/16) | **31.2% (5/16)** *(2.5× A)* | **31.2% (5/16)** *(2.5× A)* |
| **`Pass@1` (Initial Resolved)** | 25.0% (4/16) | **43.8% (7/16)** *(+18.8 pp)* | 37.5% (6/16) *(+12.5 pp)* |
| Final Resolved (`Verified@3`) | **50.0% (8/16)** | 43.8% (7/16) | 43.8% (7/16) |
| Avg Tool Calls (Src / MCP) | 11.7 (11.7 / 0.0) | **10.4 (10.4 / 0.0)** | 15.8 (12.8 / 3.0) |
| Avg Tokens / Latency | 114,120 / 61.7s | **105,795 (-7.3%) / 51.9s (-15.9%)** | 210,471 / 74.4s |

### 2.2 Single-File Tasks (`N = 27`, 1 distinct `.java` path)
| Metric | Cond A | Cond B (`v4`) | Cond C (MCP) |
| :--- | :---: | :---: | :---: |
| Mean Recall / Precision / F1 | 88.9% / 88.9% / 88.9% | 92.6% / **90.7% / 91.4%** | **96.3%** / 85.2% / 88.1% |
| All Gold Files (`R=100%`) | 88.9% (24/27) | 92.6% (25/27) | **96.3% (26/27)** |
| Strict Exact Set (`R=100% & P=100%`) | **88.9% (24/27)** | **88.9% (24/27)** | 77.8% (21/27) |
| All Files + Fault Region (Method or ≤25L) | **85.2% (23/27)** | **85.2% (23/27)** | 74.1% (20/27) |
| `Pass@1` / Final Resolved | **63.0% (17/27)** / 70.4% (19/27) | **63.0% (17/27)** / 70.4% (19/27) | 55.6% (15/27) / **74.1% (20/27)** |
| Avg Tool Calls (Src / MCP) | 8.6 (8.6 / 0.0) | **7.7 (7.7 / 0.0)** | 15.3 (12.3 / 3.0) |
| Avg Tokens / Latency | **72,481 / 34.9s** | 88,399 / 48.3s | 193,614 / 72.7s |

---

## 3. Per-Repository Breakdown

| Repository | `N` | Recall (A / B / C) | Precision (A / B / C) | Strict Exact (A / B / C) | `Pass@1` (A / B / C) | Final (A / B / C) | Avg Tok (A / B / C) | Reports |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `apache/druid` | 5 | 86.7% / 86.7% / 86.7% | 100.0% / 100.0% / 100.0% | 4/5 / 4/5 / 4/5 | 3/5 / **4/5** / 3/5 | **4/5** / **4/5** / 3/5 | 49.3k / 93.7k / 178.5k | [combined](apache__druid/apache_druid_combined_condition_comparison.md) · [notes](apache__druid/apache_druid_analysis_and_notes.md) |
| `apache/lucene` | 9 | 71.1% / 71.1% / **82.2%** | **77.8%** / **77.8%** / 73.0% | 6/9 / 6/9 / 6/9 | 5/9 / 5/9 / 5/9 | 6/9 / 6/9 / **7/9** | 96.6k / 115.1k / 221.6k | [combined](apache__lucene/apache_lucene_combined_condition_comparison.md) · [notes](apache__lucene/apache_lucene_analysis_and_notes.md) |
| `google/gson` | 9 | 88.9% / **100.0%** / 94.4% | **100.0%** / **100.0%** / 75.9% | 7/9 / **9/9** / 5/9 | 5/9 / **7/9** / 5/9 | 6/9 / **8/9** / 7/9 | 20.5k / 43.0k / 150.8k | [combined](google__gson/google_gson_combined_condition_comparison.md) · [notes](google__gson/google_gson_analysis_and_notes.md) |
| `javaparser/javaparser` | 2 | 100.0% / 100.0% / 100.0% | **100.0%** / 75.0% / **100.0%** | **2/2** / 1/2 / **2/2** | 2/2 / 2/2 / 2/2 | 2/2 / 2/2 / 2/2 | 73.0k / **64.9k** / 192.9k | [combined](javaparser__javaparser/javaparser_javaparser_combined_condition_comparison.md) · [notes](javaparser__javaparser/javaparser_javaparser_analysis_and_notes.md) |
| `projectlombok/lombok` | 17 | 64.2% / **74.5%** / 72.1% | 79.4% / **97.1%** / 75.8% | 7/17 / **9/17** / 7/17 | 5/17 / 5/17 / 5/17 | **8/17** / 5/17 / 7/17 | 130.1k / **119.1k** / 219.2k | [combined](projectlombok__lombok/projectlombok_lombok_combined_condition_comparison.md) · [notes](projectlombok__lombok/projectlombok_lombok_analysis_and_notes.md) |
| `reactivex/rxjava` | 1 | 100.0% / 100.0% / 100.0% | 100.0% / 100.0% / 100.0% | 1/1 / 1/1 / 1/1 | 1/1 / 1/1 / 1/1 | 1/1 / 1/1 / 1/1 | 124.5k / **32.6k** / 238.9k | [combined](reactivex__rxjava/reactivex_rxjava_combined_condition_comparison.md) · [notes](reactivex__rxjava/reactivex_rxjava_analysis_and_notes.md) |

---

## 4. Thesis Takeaways (Push vs. Pull vs. Source-Only)

1. **Static analysis unambiguously improves multi-file Java fault localization and zero-oracle `Pass@1`:** On the 16 multi-file tasks, **Condition B (AOT SootUp `v4`)** improves Recall (`+10.9 pp`), Precision (`+12.5 pp`), F1 (`+10.0 pp`), All Gold Files (`25.0% → 43.8%`), Strict Exact Set (`18.8% → 37.5%`), All Files + Fault Region (`12.5% → 31.2%`), and `Pass@1` (`25.0% → 43.8%`) — while using **7.3% fewer tokens (`105.8k` vs `114.1k`) and 15.9% less latency (`51.9s` vs `61.7s`)** than Condition A.
2. **Condition C (On-Demand SootUp MCP) proves complementary pull-based power:** Condition C ties Condition B on overall Recall (`82.5%` vs `82.3%`, both `32/43 = 74.4%` `R=100%`), leads single-file Recall (`96.3%`, `26/27`) and single-file Final Resolved (`74.1%`, `20/27`), matches B on multi-file `All Files + Fault Region` (`31.2% = 5/16`), and wins standout cases where AOT keyword extraction cannot guess the target API (e.g., `projectlombok__lombok-3602` discovering 4 containers in 1 MCP call `ClassWriter.<init>(ClassReader)` for `Pass@1 Yes`; `projectlombok__lombok-3312`; `projectlombok__lombok-3371`; `apache__lucene-13494`; `apache__lucene-13704`). Its main weakness is **lower precision (`79.8%` vs B's `93.0%`) and `2.1×` token cost vs B** (`199.9k` vs `94.9k`), largely driven by cross-file over-inclusion and the forced cross-file turn.
3. **Why `Final Resolved` (`Verified@3`) narrows the gap:** Under up to 3 Stage-3 verification attempts with `sanitized` feedback, Condition A catches up on `Final Resolved` (`27/43` vs B `26/43`, C `27/43`) even though Condition B clearly leads **zero-oracle `Pass@1`** (`24/43` vs A/C `21/43`, and `7/16` vs A `4/16` on multi-file).

---

## 5. Methodology Notes & Disclosed Caveats

- **Metric Distinction (`exact_file_match` vs. `Strict Exact Set Match`):** Per `metrics.py:186` and `docs/06_evaluation_and_metrics.md`, `exact_file_match` measures `Recall = 100%` (zero missed gold files). Both `Recall = 100%` and `Strict Exact Set Match (R=100% & P=100%)` are reported side-by-side above and in every regenerated `*_combined_condition_comparison.md`.
- **Basename Deduplication in `projectlombok/lombok`:** `MetricsCalculator` deduplicates file stems across Lombok's parallel `eclipse/` and `javac/` packages (`3009`, `3215`, `3371`, `3674` have 2 distinct `.java` paths; `3486` has 6 distinct paths / 4 stems). Section 2 stratifies by actual distinct `.java` path counts.
- **Stage-3 `Patch failed to apply cleanly` (4 of 129 runs, all Lombok, counted as `False`):** `projectlombok__lombok-2792` Cond A, `3052` Cond A, `3215` Cond A, and `3486` Cond B.
- **Per-Repo Nuances:** `google__gson-2479` checks an unstated exact exception string; `apache__lucene-13301` (`1` F2P / `0` P2P) masks `40%` recall (`Rectangle2D` sits outside `Geometry`); `lombok-2792`/`3052` Cond C reflect `gpt-oss-120b` run-to-run variance retained without cherry-picking (see [lombok notes](projectlombok__lombok/projectlombok_lombok_analysis_and_notes.md)).
