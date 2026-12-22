# Eagle-Eye Benchmark Overview: All Repositories (`A` vs `B` vs `C`)

> **Single-File Summary Report:** Consolidated three-condition evaluation results across all **6 repositories** and **15 SWE-bench Java tasks** (12 single-file, 3 multi-file) in `results/comparisons/`.

- **Subject Model:** `gpt-oss-120b`
- **Repositories Covered (6):** [`apache/druid`](https://github.com/apache/druid) (2), [`apache/lucene`](https://github.com/apache/lucene) (1), [`google/gson`](https://github.com/google/gson) (9), [`javaparser/javaparser`](https://github.com/javaparser/javaparser) (1), [`projectlombok/lombok`](https://github.com/projectlombok/lombok) (1), [`reactivex/rxjava`](https://github.com/reactivex/rxjava) (1)
- **Total Tasks / Runs:** 15 tasks × 3 conditions = **45 evaluation runs**
- **Snapshot Generated:** December 22, 2026
- **Pipeline:** **Stage 1** Fault Localization (RQ1 & RQ2) → **Stage 2** Scoped Patch Synthesis → **Stage 3** Docker SWE-bench Verification (`FAIL_TO_PASS` / `PASS_TO_PASS`, RQ1b)

**Quick Jump:** [1. Overall Summary](#1-overall-aggregated-summary-n--15-tasks) · [2. Single- vs Multi-File](#2-single-file-vs-multi-file-breakdown) · [3. Per-Repository Summary](#3-per-repository-summary) · [4. All-Tasks Matrix](#4-all-tasks-master-comparative-matrix-n--15) · [5. Key Takeaways](#5-key-takeaways--condition-deltas) · [6. Individual Task Results](#6-individual-task-results-by-repository) · [7. Metric & Data-Quality Notes](#7-metric-definitions--data-quality-notes)

---

## 1. Overall Aggregated Summary (N = 15 Tasks)

| Stage / Metric | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **RQ1 — Fault Localization Accuracy** | | | |
| Mean File Recall | **88.9%** | **95.6%** | **95.6%** |
| Mean File Precision | **100.0%** | **100.0%** | **96.7%** |
| Mean File F1-Score | **92.2%** | **96.7%** | **94.4%** |
| Exact File Match *(reported)* [¹](#note-exact-match) | **80.0%** (12/15) | **93.3%** (14/15) | **93.3%** (14/15) |
| Exact File Match *(strict: no spurious)* [¹](#note-exact-match) | **80.0%** (12/15) | **93.3%** (14/15) | **86.7%** (13/15) |
| Method Hit Rate | **73.3%** (11/15) | **66.7%** (10/15) | **73.3%** (11/15) |
| Exact Line Hit Rate (`dist = 0.0`) | **73.3%** (11/15) | **80.0%** (12/15) | **86.7%** (13/15) |
| Fault Window Localized *(reported)* [²](#note-fault-window) | **80.0%** (12/15) | **93.3%** (14/15) | **93.3%** (14/15) |
| Fault Window *(strict: 0 spurious & ≤25 lines)* [¹](#note-exact-match) [²](#note-fault-window) | **73.3%** (11/15) | **86.7%** (13/15) | **80.0%** (12/15) |
| Mean / Median Min Line Distance | 4.7 / 0.0 lines | 6.1 / 0.0 lines | 6.5 / 0.0 lines |
| **RQ2 — FL Cost, Tool Calls & Latency** | | | |
| Avg Total FL Tokens / Task | 41,387 (40.2k in / 1.2k out) | 57,759 (56.4k in / 1.3k out) | 149,171 (146.6k in / 2.6k out) |
| Total FL Tokens (All 15 Tasks) | 620,799 | 866,384 | 2,237,564 |
| Avg Tool Calls / Task (Source / SootUp) | 6.3 (6.3 / 0.0) | 5.5 (5.5 / 0.0) | 13.3 (10.5 / 2.9) |
| Total SootUp MCP Calls | 0 | 0 | 43 |
| Avg / Total FL Latency | 17.3s / 258.8s | 33.4s / 501.1s | 54.9s / 822.8s |
| **RQ1b — Downstream Patching & SWE-bench Verification** | | | |
| Patch Generated Rate | **100.0%** (15/15) | **100.0%** (15/15) | **100.0%** (15/15) |
| Stage-2 Container Compile / Baseline Check [³](#note-2311) | **93.3%** (14/15) | **93.3%** (14/15) | **93.3%** (14/15) |
| Initial Resolved Rate — Pass@1 *(recorded subset)* [⁴](#note-schema) | **33.3%** (3/9) | **33.3%** (3/9) | **44.4%** (4/9) |
| Initial Resolved Rate — Pass@1 *(with fallback)* [⁴](#note-schema) | **53.3%** (8/15) | **60.0%** (9/15) | **66.7%** (10/15) |
| **SWE-bench Resolved Rate (F2P + P2P)** | **73.3%** (11/15) | **93.3%** (14/15) | **93.3%** (14/15) |
| Total `FAIL_TO_PASS` Passed | **22/28** (78.6%) | **27/28** (96.4%) | **27/28** (96.4%) |
| Total `PASS_TO_PASS` Passed | **362/390** (92.8%) | **370/390** (94.9%) | **390/390** (100.0%) |
| Avg Repair Tokens / Task (Stage 2) | 11,168 | 12,583 | 12,362 |
| Avg Repair Attempts / Task (Stage 2) | 1.87 | 1.93 | 2.07 |
| Avg Repair Latency / Task (Stage 2) | 173.4s | 164.0s | 160.2s |
| Avg Verification Attempts *(n=9 recorded)* [⁴](#note-schema) | 2.11 | 1.78 | 1.78 |
| Avg Verification Latency *(n=9 recorded)* [⁴](#note-schema) | 290.0s | 271.1s | 253.8s |

---

## 2. Single-File vs. Multi-File Breakdown

Multi-file tasks (**N = 3**): [`apache__druid-14136`](#apachedruid14136), [`google__gson-2061`](#googlegson2061), [`google__gson-2158`](#googlegson2158). Single-file tasks (**N = 12**): all remaining tasks.

| Metric | Single-File A / B / C (N = 12) | Multi-File A / B / C (N = 3) |
| :--- | :--- | :--- |
| **Mean File Recall** | 100.0% / 100.0% / 100.0% | 44.4% / 77.8% / 77.8% |
| **Mean File Precision** | 100.0% / 100.0% / 95.8% | 100.0% / 100.0% / 100.0% |
| **Mean File F1-Score** | 100.0% / 100.0% / 97.2% | 61.1% / 83.3% / 83.3% |
| **Exact Match (strict: 0 spurious)** | 12/12 / 12/12 / 11/12 | 0/3 / 2/3 / 2/3 |
| **SWE-bench Resolved** | **11/12 / 11/12 / 11/12** | **0/3 / 3/3 / 3/3** |
| **Pass@1 (recorded subset)** [⁴](#note-schema) | 3/7 / 2/7 / 2/7 | 0/2 / 1/2 / 2/2 |
| **`FAIL_TO_PASS` Passed** | 16/17 / 16/17 / 16/17 | 6/11 / 11/11 / 11/11 |
| **`PASS_TO_PASS` Passed** | 362/380 / 360/380 / 380/380 | 0/10 / 10/10 / 10/10 |
| **Avg FL Tokens / Task** | 35.9k / 41.6k / 146.1k | 63.4k / 122.2k / 161.6k |
| **Avg Tool Calls / Task** | 5.4 / 4.4 / 13.0 | 10.0 / 10.0 / 14.7 |
| **Avg Repair Tokens / Task (Stage 2)** | 8.6k / 9.9k / 12.6k | 21.6k / 23.4k / 11.2k |
| **Avg FL Latency / Task** | 16.3s / 31.1s / 56.1s | 21.2s / 42.5s / 49.9s |

---

## 3. Per-Repository Summary

| Repository | Tasks (S/M) | Recall (A/B/C) | Prec (A/B/C) | Exact Strict (A/B/C) | Resolved (A/B/C) | F2P (A/B/C) | P2P (A/B/C) | Avg FL Tokens (A/B/C) | Avg MCP (C) | Avg FL Lat (A/B/C) | Repo Report |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| [`apache/druid`](#repo-apachedruid) | 2 (1/1) | 66.7% / 66.7% / 66.7% | 100.0% / 100.0% / 100.0% | 1/2 / 1/2 / 1/2 | **1/2 / 2/2 / 2/2** | 2/4 / 4/4 / 4/4 | 2/4 / 4/4 / 4/4 | 41.0k / 99.0k / 158.3k | 1.5 | 19.1s / 47.0s / 66.2s | [Combined ↗](./apache__druid/apache_druid_combined_condition_comparison.md) |
| [`apache/lucene`](#repo-apachelucene) | 1 (1/0) | 100.0% / 100.0% / 100.0% | 100.0% / 100.0% / 100.0% | 1/1 / 1/1 / 1/1 | **1/1 / 1/1 / 1/1** | 1/1 / 1/1 / 1/1 | 11/11 / 11/11 / 11/11 | 36.6k / 29.6k / 293.7k | 1.0 | 20.9s / 38.7s / 84.4s | [Combined ↗](./apache__lucene/apache_lucene_combined_condition_comparison.md) |
| [`google/gson`](#repo-googlegson) | 9 (7/2) | 88.9% / 100.0% / 100.0% | 100.0% / 100.0% / 94.4% | 7/9 / 9/9 / 8/9 | **7/9 / 9/9 / 9/9** | 17/20 / 20/20 / 20/20 | 10/18 / 18/18 / 18/18 | 42.8k / 48.2k / 139.1k | 3.6 | 15.5s / 28.7s / 50.1s | [Combined ↗](./google__gson/google_gson_combined_condition_comparison.md) |
| [`javaparser/javaparser`](#repo-javaparserjavaparser) | 1 (1/0) | 100.0% / 100.0% / 100.0% | 100.0% / 100.0% / 100.0% | 1/1 / 1/1 / 1/1 | **1/1 / 1/1 / 1/1** | 1/1 / 1/1 / 1/1 | 1/1 / 1/1 / 1/1 | 6.4k / 29.5k / 67.2k | 2.0 | 5.9s / 30.5s / 46.6s | — [⁵](#note-missing-combined) |
| [`projectlombok/lombok`](#repo-projectlomboklombok) | 1 (1/0) | 100.0% / 100.0% / 100.0% | 100.0% / 100.0% / 100.0% | 1/1 / 1/1 / 1/1 | **0/1 / 0/1 / 0/1** | 0/1 / 0/1 / 0/1 | 282/300 / 280/300 / 300/300 | 47.8k / 59.6k / 185.3k | 2.0 | 19.9s / 35.3s / 37.7s | — [⁵](#note-missing-combined) |
| [`reactivex/rxjava`](#repo-reactivexrxjava) | 1 (1/0) | 100.0% / 100.0% / 100.0% | 100.0% / 100.0% / 100.0% | 1/1 / 1/1 / 1/1 | **1/1 / 1/1 / 1/1** | 1/1 / 1/1 / 1/1 | 56/56 / 56/56 / 56/56 | 62.5k / 116.3k / 122.9k | 3.0 | 34.7s / 44.8s / 70.9s | — [⁵](#note-missing-combined) |
| **All Repositories** | **15 (12/3)** | **88.9% / 95.6% / 95.6%** | **100.0% / 100.0% / 96.7%** | **12/15 / 14/15 / 13/15** | **11/15 / 14/15 / 14/15** | **22/28 / 27/28 / 27/28** | **362/390 / 370/390 / 390/390** | **41.4k / 57.8k / 149.2k** | **2.9** | **17.3s / 33.4s / 54.9s** | — |

---

## 4. All-Tasks Master Comparative Matrix (N = 15)

| Task ID | Scope | Base Commit | Issue | Recall (A/B/C) | Prec (A/B/C) | Min Dist (A/B/C) | F2P (A/B/C) | P2P (A/B/C) | Pass@1 (A/B/C) | Resolved (A/B/C) | FL Tokens (A/B/C) | C Calls (Src/MCP) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| [`apache__druid-13704`](#apachedruid13704) | Single (1) | [`51dfde02` ↗](https://github.com/apache/druid/commit/51dfde02840017092486fb75be2b16566aff6a19) | [#13704 ↗](https://github.com/apache/druid/issues/13704) | 100% / 100% / 100% | 100% / 100% / 100% | 0.0 / 0.0 / 0.0 | 1/1 / 1/1 / 1/1 | 2/2 / 2/2 / 2/2 | N/R / N/R / N/R | ✅ / ✅ / ✅ | 8.6k / 76.5k / 118.9k | 11 (10/1) |
| [`apache__druid-14136`](#apachedruid14136) | Multi (3) | [`a7d41621` ↗](https://github.com/apache/druid/commit/a7d4162195a630c380d75516c24229cc23e25271) | [#14136 ↗](https://github.com/apache/druid/issues/14136) | 33% / 33% / 33% | 100% / 100% / 100% | 12.0 / 29.0 / 29.0 | 1/3 / 3/3 / 3/3 | 0/2 / 2/2 / 2/2 | ❌ / ❌ / ✅ | ❌ / ✅ / ✅ | 73.3k / 121.4k / 197.7k | 16 (14/2) |
| [`apache__lucene-11760`](#apachelucene11760) | Single (1) | [`0ea80356` ↗](https://github.com/apache/lucene/commit/0ea8035612344e861bbdeaffca2255e5e1480a6a) | [#11760 ↗](https://github.com/apache/lucene/issues/11760) | 100% / 100% / 100% | 100% / 100% / 100% | 0.0 / 0.0 / 0.0 | 1/1 / 1/1 / 1/1 | 11/11 / 11/11 / 11/11 | ❌ / ❌ / ❌ | ✅ / ✅ / ✅ | 36.6k / 29.6k / 293.7k | 22 (21/1) |
| [`google__gson-1014`](#googlegson1014) | Single (1) | [`7719e73a` ↗](https://github.com/google/gson/commit/7719e73a108c450666613c279bedaed724cd9cc9) | [#1014 ↗](https://github.com/google/gson/issues/1014) | 100% / 100% / 100% | 100% / 100% / 100% | 0.0 / 0.0 / 0.0 | 2/2 / 2/2 / 2/2 | 0/0 / 0/0 / 0/0 | N/R / N/R / N/R | ✅ / ✅ / ✅ | 26.8k / 47.6k / 136.5k | 13 (9/4) |
| [`google__gson-1093`](#googlegson1093) | Single (1) | [`0aaef0fd` ↗](https://github.com/google/gson/commit/0aaef0fd1bb1b9729543dc40168adfb829eb75a4) | [#1093 ↗](https://github.com/google/gson/issues/1093) | 100% / 100% / 100% | 100% / 100% / 100% | 0.0 / 0.0 / 0.0 | 1/1 / 1/1 / 1/1 | 4/4 / 4/4 / 4/4 | N/R / N/R / N/R | ✅ / ✅ / ✅ | 16.2k / 44.8k / 141.5k | 11 (7/4) |
| [`google__gson-1100`](#googlegson1100) | Single (1) | [`f0aa1118` ↗](https://github.com/google/gson/commit/f0aa1118e9ef66ed324f9a63cdfb551cb4e9eca5) | [#1100 ↗](https://github.com/google/gson/issues/1100) | 100% / 100% / 100% | 100% / 100% / 100% | 0.0 / 0.0 / 0.0 | 1/1 / 1/1 / 1/1 | 2/2 / 2/2 / 2/2 | ❌ / ❌ / ❌ | ✅ / ✅ / ✅ | 30.5k / 23.9k / 130.2k | 13 (9/4) |
| [`google__gson-2024`](#googlegson2024) | Single (1) | [`16b42ff5` ↗](https://github.com/google/gson/commit/16b42ff5805074126c2e5484450c182773e408a2) | [#2024 ↗](https://github.com/google/gson/issues/2024) | 100% / 100% / 100% | 100% / 100% / 100% | 3.0 / 3.0 / 0.0 | 3/3 / 3/3 / 3/3 | 0/0 / 0/0 / 0/0 | N/R / N/R / N/R | ✅ / ✅ / ✅ | 11.4k / 14.3k / 123.2k | 13 (10/3) |
| [`google__gson-2061`](#googlegson2061) | Multi (2) | [`be0a1f4f` ↗](https://github.com/google/gson/commit/be0a1f4ff74bcd01580887cc9f3ec592d773f24c) | [#2061 ↗](https://github.com/google/gson/issues/2061) | 50% / 100% / 100% | 100% / 100% / 100% | 0.0 / 0.0 / 0.0 | 1/2 / 2/2 / 2/2 | 0/4 / 4/4 / 4/4 | N/R / N/R / N/R | ❌ / ✅ / ✅ | 35.2k / 32.9k / 76.8k | 10 (8/2) |
| [`google__gson-2134`](#googlegson2134) | Single (1) | [`96ab171e` ↗](https://github.com/google/gson/commit/96ab171eb48dcea94fd9b8f425f65c531e6c3aad) | [#2134 ↗](https://github.com/google/gson/issues/2134) | 100% / 100% / 100% | 100% / 100% / 50% | 0.0 / 0.0 / 0.0 | 2/2 / 2/2 / 2/2 | 1/1 / 1/1 / 1/1 | N/R / N/R / N/R | ✅ / ✅ / ✅ | 16.5k / 13.8k / 189.1k | 14 (10/4) |
| [`google__gson-2158`](#googlegson2158) | Multi (2) | [`796193d0` ↗](https://github.com/google/gson/commit/796193d0326a2f44bc314bf24262732ea3e64014) | [#2158 ↗](https://github.com/google/gson/issues/2158) | 50% / 100% / 100% | 100% / 100% / 100% | 0.0 / 0.0 / 0.0 | 4/6 / 6/6 / 6/6 | 0/4 / 4/4 / 4/4 | ❌ / ✅ / ✅ | ❌ / ✅ / ✅ | 81.8k / 212.4k / 210.2k | 18 (16/2) |
| [`google__gson-2311`](#googlegson2311) | Single (1) | [`9f26679e` ↗](https://github.com/google/gson/commit/9f26679e7a96f0bb9952c326b2d9f79ef03ea9f5) | [#2311 ↗](https://github.com/google/gson/issues/2311) | 100% / 100% / 100% | 100% / 100% / 100% | 0.0 / 0.0 / 0.0 | 1/1 / 1/1 / 1/1 | 2/2 / 2/2 / 2/2 | ✅ / ❌ / ❌ | ✅ / ✅ / ✅ | 7.9k / 20.5k / 69.9k | 7 (3/4) |
| [`google__gson-2479`](#googlegson2479) | Single (1) | [`4dfae77a` ↗](https://github.com/google/gson/commit/4dfae77af3d543bea2782f85a154cc070290f086) | [#2479 ↗](https://github.com/google/gson/issues/2479) | 100% / 100% / 100% | 100% / 100% / 100% | 0.0 / 0.0 / 0.0 | 2/2 / 2/2 / 2/2 | 1/1 / 1/1 / 1/1 | ❌ / ❌ / ❌ | ✅ / ✅ / ✅ | 159.3k / 23.2k / 174.4k | 17 (12/5) |
| [`javaparser__javaparser-4538`](#javaparserjavaparser4538) | Single (1) | [`e0eb16b8` ↗](https://github.com/javaparser/javaparser/commit/e0eb16b8870fc05c03ab794e502dd76f97422e26) | [#4538 ↗](https://github.com/javaparser/javaparser/issues/4538) | 100% / 100% / 100% | 100% / 100% / 100% | 0.0 / 0.0 / 0.0 | 1/1 / 1/1 / 1/1 | 1/1 / 1/1 / 1/1 | ✅ / ✅ / ✅ | ✅ / ✅ / ✅ | 6.4k / 29.5k / 67.2k | 7 (5/2) |
| [`projectlombok__lombok-2792`](#projectlomboklombok2792) | Single (1) | [`9b3e8471` ↗](https://github.com/projectlombok/lombok/commit/9b3e84717d301d7a6829420f5849cf1465e73131) | [#2792 ↗](https://github.com/projectlombok/lombok/issues/2792) | 100% / 100% / 100% | 100% / 100% / 100% | 54.0 / 60.0 / 69.0 | 0/1 / 0/1 / 0/1 | 282/300 / 280/300 / 300/300 | ❌ / ❌ / ❌ | ❌ / ❌ / ❌ | 47.8k / 59.6k / 185.3k | 15 (13/2) |
| [`reactivex__rxjava-7597`](#reactivexrxjava7597) | Single (1) | [`13a8d836` ↗](https://github.com/reactivex/rxjava/commit/13a8d83656940dce0c18e8e0a2a17ac157dd1ddb) | [#7597 ↗](https://github.com/reactivex/rxjava/issues/7597) | 100% / 100% / 100% | 100% / 100% / 100% | 1.0 / 0.0 / 0.0 | 1/1 / 1/1 / 1/1 | 56/56 / 56/56 / 56/56 | ✅ / ✅ / ✅ | ✅ / ✅ / ✅ | 62.5k / 116.3k / 122.9k | 13 (10/3) |

*Legend: `N/R` = field not recorded in older `eval.json` schema (see [Note 4](#note-schema)).*

---

## 5. Key Takeaways & Condition Deltas

- **Single-file parity (12/12):** On all 12 single-file tasks, Conditions A, B, and C all reach **100.0% File Recall** and resolve **11/12** SWE-bench instances identically (only [`projectlombok__lombok-2792`](#projectlomboklombok2792) remains unresolved across all three conditions).
- **Multi-file gap (0/3 → 3/3 resolved):** Condition A fails to resolve **any** multi-file task (`0/3`, mean recall `44.4%`, `6/11` F2P, `0/10` P2P). Both Conditions B and C lift multi-file mean recall to **77.8%** (+33.3 pp), exact match from **0/3 → 2/3**, and downstream SWE-bench resolution to **3/3 (100.0%)** (`11/11` F2P, `10/10` P2P):
  - [`google__gson-2061`](#googlegson2061) (2 files): A hits 50% recall (❌); B & C hit 100% (✅).
  - [`google__gson-2158`](#googlegson2158) (2 files): A hits 50% recall (❌, 3 verify rounds); B & C hit 100% (✅ on Pass@1).
  - [`apache__druid-14136`](#apachedruid14136) (3 files): All three conditions match 1/3 gold files (`VersionedIntervalTimeline.java`) and miss `MultipleIntervalSegmentSpec.java` and `JodaUtils.java`, yet **C resolves on Pass@1** (1 attempt, 5.5k repair tokens), **B resolves on attempt 2** (41.6k repair tokens), and **A fails after 3 attempts** (32.9k repair tokens).
- **Regression protection (`PASS_TO_PASS`):** Condition C passes **390/390 (100.0%)** `PASS_TO_PASS` tests across all 15 tasks (even on the unresolved `lombok-2792`, C passes `300/300` vs `282/300` for A and `280/300` for B), compared with `370/390` (94.9%) for B and `362/390` (92.8%) for A.
- **Cost & latency tradeoff:** Averaged across all 15 tasks, Condition B uses **1.40×** A's FL tokens (57,759 vs 41,387) and **1.94×** FL latency (33.4s vs 17.3s) while lowering average tool calls (`5.5` vs `6.3`). Condition C uses **3.60×** A's FL tokens (**2.58×** B's) and **3.18×** A's FL latency (54.9s, avg `2.9` SootUp MCP calls/task), with higher Pass@1 on the recorded subset (`4/9` vs `3/9` for A & `3/9` for B) and **52% fewer Stage-2 repair tokens than B** (48% fewer than A) on multi-file tasks (`11.2k` vs `23.4k` for B and `21.6k` for A).
- **Precision caveat:** Condition B maintains **100.0% File Precision** across all 15 tasks. Condition C adds one spurious file (`UtcDateTypeAdapter.java`) on [`google__gson-2134`](#googlegson2134) (`50%` precision; overall `96.7%`).
- **Single unresolved task:** [`projectlombok__lombok-2792`](#projectlomboklombok2792) reaches `100%` file recall and hits method `visitLocal` in all three conditions, yet line proximity is `54.0 / 60.0 / 69.0` lines away from the edit hunk and all three conditions fail its `FAIL_TO_PASS` test (`0/1`) after 3 verification attempts.

---

## 6. Individual Task Results by Repository

### [`apache/druid`](https://github.com/apache/druid) <a id="repo-apachedruid"></a>

- **Per-repo combined report:** [`apache_druid_combined_condition_comparison.md`](./apache__druid/apache_druid_combined_condition_comparison.md)

#### `apache__druid-13704` — Single (1) <a id="apachedruid13704"></a>

**Base Commit:** [`51dfde02` ↗](https://github.com/apache/druid/commit/51dfde02840017092486fb75be2b16566aff6a19) (`Add maxInputBytesPerWorker as query context parameter (#13707)`) · **Issue:** [#13704 ↗](https://github.com/apache/druid/issues/13704) · **Files:** [Comparison](./apache__druid/apache__druid-13704/apache__druid-13704_condition_comparison.md) | [Cond A](./apache__druid/apache__druid-13704/apache__druid-13704_cond_A_report.md) | [Cond B](./apache__druid/apache__druid-13704/apache__druid-13704_cond_B_report.md) | [Cond C](./apache__druid/apache__druid-13704/apache__druid-13704_cond_C_report.md)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100.0% | 100.0% | 100.0% |
| **File Precision** | 100.0% | 100.0% | 100.0% |
| **File F1-Score** | 100.0% | 100.0% | 100.0% |
| **Exact File Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ❌ No | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **Fault Window Localized** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls (Source / SootUp)** | 2 (2 / 0) | 13 (13 / 0) | 11 (10 / 1) |
| **FL Total Tokens** | 8,602 | 76,501 | 118,914 |
| **FL Latency** | 13.8s | 31.6s | 64.4s |
| **Patch Generated / Compile Check** | ✅ / ✅ | ✅ / ✅ | ✅ / ✅ |
| **Repair Tokens / Attempts / Latency** | 4,505 / 1 / 203.8s | 4,260 / 1 / 188.7s | 18,107 / 3 / 369.7s |
| **`FAIL_TO_PASS`** | 1/1 | 1/1 | 1/1 |
| **`PASS_TO_PASS`** | 2/2 | 2/2 | 2/2 |
| **SWE-bench Resolved** | **✅ Yes** | **✅ Yes** | **✅ Yes** |

#### `apache__druid-14136` — Multi (3) <a id="apachedruid14136"></a>

**Base Commit:** [`a7d41621` ↗](https://github.com/apache/druid/commit/a7d4162195a630c380d75516c24229cc23e25271) (`Compaction: Block input specs not aligned with segmentGranularity. (#14127)`) · **Issue:** [#14136 ↗](https://github.com/apache/druid/issues/14136) · **Files:** [Comparison](./apache__druid/apache__druid-14136/apache__druid-14136_condition_comparison.md) | [Cond A](./apache__druid/apache__druid-14136/apache__druid-14136_cond_A_report.md) | [Cond B](./apache__druid/apache__druid-14136/apache__druid-14136_cond_B_report.md) | [Cond C](./apache__druid/apache__druid-14136/apache__druid-14136_cond_C_report.md)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 33.3% | 33.3% | 33.3% |
| **File Precision** | 100.0% | 100.0% | 100.0% |
| **File F1-Score** | 50.0% | 50.0% | 50.0% |
| **Exact File Match** | ❌ No | ❌ No | ❌ No |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 12.0 lines | 29.0 lines | 29.0 lines |
| **Fault Window Localized** | ❌ No | ❌ No | ❌ No |
| **Tool Calls (Source / SootUp)** | 9 (9 / 0) | 11 (11 / 0) | 16 (14 / 2) |
| **FL Total Tokens** | 73,324 | 121,428 | 197,745 |
| **FL Latency** | 24.3s | 62.4s | 68.0s |
| **Patch Generated / Compile Check** | ✅ / ✅ | ✅ / ✅ | ✅ / ✅ |
| **Repair Tokens / Attempts / Latency** | 32,855 / 4 / 633.1s | 41,588 / 5 / 497.8s | 5,542 / 1 / 304.1s |
| **`FAIL_TO_PASS`** | 1/3 | 3/3 | 3/3 |
| **`PASS_TO_PASS`** | 0/2 | 2/2 | 2/2 |
| **Initial Resolved (Pass@1)** | ❌ No | ❌ No | ✅ Yes |
| **Verification Attempts / Latency** | 3 / 761.2s | 2 / 653.1s | 1 / 492.2s |
| **SWE-bench Resolved** | **❌ No** | **✅ Yes** | **✅ Yes** |

---

### [`apache/lucene`](https://github.com/apache/lucene) <a id="repo-apachelucene"></a>

- **Per-repo combined report:** [`apache_lucene_combined_condition_comparison.md`](./apache__lucene/apache_lucene_combined_condition_comparison.md)

#### `apache__lucene-11760` — Single (1) <a id="apachelucene11760"></a>

**Base Commit:** [`0ea80356` ↗](https://github.com/apache/lucene/commit/0ea8035612344e861bbdeaffca2255e5e1480a6a) (`LUCENE-10592 Better estimate memory for HNSW graph (#11743)`) · **Issue:** [#11760 ↗](https://github.com/apache/lucene/issues/11760) · **Files:** [Comparison](./apache__lucene/apache__lucene-11760/apache__lucene-11760_condition_comparison.md) | [Cond A](./apache__lucene/apache__lucene-11760/apache__lucene-11760_cond_A_report.md) | [Cond B](./apache__lucene/apache__lucene-11760/apache__lucene-11760_cond_B_report.md) | [Cond C](./apache__lucene/apache__lucene-11760/apache__lucene-11760_cond_C_report.md)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100.0% | 100.0% | 100.0% |
| **File Precision** | 100.0% | 100.0% | 100.0% |
| **File F1-Score** | 100.0% | 100.0% | 100.0% |
| **Exact File Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **Fault Window Localized** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls (Source / SootUp)** | 6 (6 / 0) | 3 (3 / 0) | 22 (21 / 1) |
| **FL Total Tokens** | 36,608 | 29,589 | 293,652 |
| **FL Latency** | 20.9s | 38.7s | 84.4s |
| **Patch Generated / Compile Check** | ✅ / ✅ | ✅ / ✅ | ✅ / ✅ |
| **Repair Tokens / Attempts / Latency** | 7,318 / 2 / 409.7s | 7,447 / 2 / 377.1s | 7,111 / 2 / 387.7s |
| **`FAIL_TO_PASS`** | 1/1 | 1/1 | 1/1 |
| **`PASS_TO_PASS`** | 11/11 | 11/11 | 11/11 |
| **Initial Resolved (Pass@1)** | ❌ No | ❌ No | ❌ No |
| **Verification Attempts / Latency** | 2 / 669.9s | 2 / 669.8s | 2 / 648.1s |
| **SWE-bench Resolved** | **✅ Yes** | **✅ Yes** | **✅ Yes** |

---

### [`google/gson`](https://github.com/google/gson) <a id="repo-googlegson"></a>

- **Per-repo combined report:** [`google_gson_combined_condition_comparison.md`](./google__gson/google_gson_combined_condition_comparison.md)

#### `google__gson-1014` — Single (1) <a id="googlegson1014"></a>

**Base Commit:** [`7719e73a` ↗](https://github.com/google/gson/commit/7719e73a108c450666613c279bedaed724cd9cc9) (`Merge pull request #1012 from BloodShura/master`) · **Issue:** [#1014 ↗](https://github.com/google/gson/issues/1014) · **Files:** [Comparison](./google__gson/google__gson-1014/google__gson-1014_condition_comparison.md) | [Cond A](./google__gson/google__gson-1014/google__gson-1014_cond_A_report.md) | [Cond B](./google__gson/google__gson-1014/google__gson-1014_cond_B_report.md) | [Cond C](./google__gson/google__gson-1014/google__gson-1014_cond_C_report.md)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100.0% | 100.0% | 100.0% |
| **File Precision** | 100.0% | 100.0% | 100.0% |
| **File F1-Score** | 100.0% | 100.0% | 100.0% |
| **Exact File Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ❌ No | ❌ No | ❌ No |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **Fault Window Localized** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls (Source / SootUp)** | 5 (5 / 0) | 7 (7 / 0) | 13 (9 / 4) |
| **FL Total Tokens** | 26,793 | 47,649 | 136,471 |
| **FL Latency** | 18.2s | 26.6s | 66.5s |
| **Patch Generated / Compile Check** | ✅ / ✅ | ✅ / ✅ | ✅ / ✅ |
| **Repair Tokens / Attempts / Latency** | 3,575 / 1 / 35.9s | 3,534 / 1 / 30.5s | 4,904 / 1 / 50.0s |
| **`FAIL_TO_PASS`** | 2/2 | 2/2 | 2/2 |
| **`PASS_TO_PASS`** | 0/0 *(none)* | 0/0 *(none)* | 0/0 *(none)* |
| **SWE-bench Resolved** | **✅ Yes** | **✅ Yes** | **✅ Yes** |

#### `google__gson-1093` — Single (1) <a id="googlegson1093"></a>

**Base Commit:** [`0aaef0fd` ↗](https://github.com/google/gson/commit/0aaef0fd1bb1b9729543dc40168adfb829eb75a4) (`[maven-release-plugin] prepare for next development iteration`) · **Issue:** [#1093 ↗](https://github.com/google/gson/issues/1093) · **Files:** [Comparison](./google__gson/google__gson-1093/google__gson-1093_condition_comparison.md) | [Cond A](./google__gson/google__gson-1093/google__gson-1093_cond_A_report.md) | [Cond B](./google__gson/google__gson-1093/google__gson-1093_cond_B_report.md) | [Cond C](./google__gson/google__gson-1093/google__gson-1093_cond_C_report.md)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100.0% | 100.0% | 100.0% |
| **File Precision** | 100.0% | 100.0% | 100.0% |
| **File F1-Score** | 100.0% | 100.0% | 100.0% |
| **Exact File Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ❌ No | ❌ No |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **Fault Window Localized** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls (Source / SootUp)** | 3 (3 / 0) | 5 (5 / 0) | 11 (7 / 4) |
| **FL Total Tokens** | 16,156 | 44,784 | 141,525 |
| **FL Latency** | 11.6s | 49.3s | 56.0s |
| **Patch Generated / Compile Check** | ✅ / ✅ | ✅ / ✅ | ✅ / ✅ |
| **Repair Tokens / Attempts / Latency** | 3,130 / 1 / 26.3s | 3,214 / 1 / 29.9s | 3,299 / 1 / 32.9s |
| **`FAIL_TO_PASS`** | 1/1 | 1/1 | 1/1 |
| **`PASS_TO_PASS`** | 4/4 | 4/4 | 4/4 |
| **SWE-bench Resolved** | **✅ Yes** | **✅ Yes** | **✅ Yes** |

#### `google__gson-1100` — Single (1) <a id="googlegson1100"></a>

**Base Commit:** [`f0aa1118` ↗](https://github.com/google/gson/commit/f0aa1118e9ef66ed324f9a63cdfb551cb4e9eca5) (`Java protobuf uses lower camel for all field names. When using reflection to find the generic type of repeated fields, can't use the user specified formats for field name conversion. (#1119)`) · **Issue:** [#1100 ↗](https://github.com/google/gson/issues/1100) · **Files:** [Comparison](./google__gson/google__gson-1100/google__gson-1100_condition_comparison.md) | [Cond A](./google__gson/google__gson-1100/google__gson-1100_cond_A_report.md) | [Cond B](./google__gson/google__gson-1100/google__gson-1100_cond_B_report.md) | [Cond C](./google__gson/google__gson-1100/google__gson-1100_cond_C_report.md)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100.0% | 100.0% | 100.0% |
| **File Precision** | 100.0% | 100.0% | 100.0% |
| **File F1-Score** | 100.0% | 100.0% | 100.0% |
| **Exact File Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ❌ No | ❌ No | ❌ No |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **Fault Window Localized** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls (Source / SootUp)** | 7 (7 / 0) | 2 (2 / 0) | 13 (9 / 4) |
| **FL Total Tokens** | 30,468 | 23,869 | 130,174 |
| **FL Latency** | 14.4s | 23.1s | 38.0s |
| **Patch Generated / Compile Check** | ✅ / ✅ | ✅ / ✅ | ✅ / ✅ |
| **Repair Tokens / Attempts / Latency** | 19,198 / 3 / 229.6s | 7,152 / 2 / 91.4s | 7,481 / 2 / 64.7s |
| **`FAIL_TO_PASS`** | 1/1 | 1/1 | 1/1 |
| **`PASS_TO_PASS`** | 2/2 | 2/2 | 2/2 |
| **Initial Resolved (Pass@1)** | ❌ No | ❌ No | ❌ No |
| **Verification Attempts / Latency** | 3 / 159.9s | 2 / 106.3s | 2 / 97.9s |
| **SWE-bench Resolved** | **✅ Yes** | **✅ Yes** | **✅ Yes** |

#### `google__gson-2024` — Single (1) <a id="googlegson2024"></a>

**Base Commit:** [`16b42ff5` ↗](https://github.com/google/gson/commit/16b42ff5805074126c2e5484450c182773e408a2) (`Update Caliper dependency; disable automatic result upload (#2019)`) · **Issue:** [#2024 ↗](https://github.com/google/gson/issues/2024) · **Files:** [Comparison](./google__gson/google__gson-2024/google__gson-2024_condition_comparison.md) | [Cond A](./google__gson/google__gson-2024/google__gson-2024_cond_A_report.md) | [Cond B](./google__gson/google__gson-2024/google__gson-2024_cond_B_report.md) | [Cond C](./google__gson/google__gson-2024/google__gson-2024_cond_C_report.md)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100.0% | 100.0% | 100.0% |
| **File Precision** | 100.0% | 100.0% | 100.0% |
| **File F1-Score** | 100.0% | 100.0% | 100.0% |
| **Exact File Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ❌ No | ❌ No | ❌ No |
| **Min Line Distance** | 3.0 lines | 3.0 lines | 0.0 lines |
| **Fault Window Localized** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls (Source / SootUp)** | 3 (3 / 0) | 2 (2 / 0) | 13 (10 / 3) |
| **FL Total Tokens** | 11,414 | 14,323 | 123,177 |
| **FL Latency** | 9.9s | 30.1s | 51.6s |
| **Patch Generated / Compile Check** | ✅ / ✅ | ✅ / ✅ | ✅ / ✅ |
| **Repair Tokens / Attempts / Latency** | 3,649 / 1 / 48.2s | 3,443 / 1 / 56.3s | 4,176 / 1 / 57.9s |
| **`FAIL_TO_PASS`** | 3/3 | 3/3 | 3/3 |
| **`PASS_TO_PASS`** | 0/0 *(none)* | 0/0 *(none)* | 0/0 *(none)* |
| **SWE-bench Resolved** | **✅ Yes** | **✅ Yes** | **✅ Yes** |

#### `google__gson-2061` — Multi (2) <a id="googlegson2061"></a>

**Base Commit:** [`be0a1f4f` ↗](https://github.com/google/gson/commit/be0a1f4ff74bcd01580887cc9f3ec592d773f24c) (`Remove Gradle build support (#2063)`) · **Issue:** [#2061 ↗](https://github.com/google/gson/issues/2061) · **Files:** [Comparison](./google__gson/google__gson-2061/google__gson-2061_condition_comparison.md) | [Cond A](./google__gson/google__gson-2061/google__gson-2061_cond_A_report.md) | [Cond B](./google__gson/google__gson-2061/google__gson-2061_cond_B_report.md) | [Cond C](./google__gson/google__gson-2061/google__gson-2061_cond_C_report.md)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 50.0% | 100.0% | 100.0% |
| **File Precision** | 100.0% | 100.0% | 100.0% |
| **File F1-Score** | 66.7% | 100.0% | 100.0% |
| **Exact File Match** | ❌ No | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **Fault Window Localized** | ❌ No | ✅ Yes | ✅ Yes |
| **Tool Calls (Source / SootUp)** | 6 (6 / 0) | 5 (5 / 0) | 10 (8 / 2) |
| **FL Total Tokens** | 35,176 | 32,852 | 76,837 |
| **FL Latency** | 13.2s | 24.0s | 33.4s |
| **Patch Generated / Compile Check** | ✅ / ✅ | ✅ / ✅ | ✅ / ✅ |
| **Repair Tokens / Attempts / Latency** | 3,388 / 1 / 40.1s | 5,323 / 1 / 44.4s | 5,644 / 1 / 44.9s |
| **`FAIL_TO_PASS`** | 1/2 | 2/2 | 2/2 |
| **`PASS_TO_PASS`** | 0/4 | 4/4 | 4/4 |
| **SWE-bench Resolved** | **❌ No** | **✅ Yes** | **✅ Yes** |

#### `google__gson-2134` — Single (1) <a id="googlegson2134"></a>

**Base Commit:** [`96ab171e` ↗](https://github.com/google/gson/commit/96ab171eb48dcea94fd9b8f425f65c531e6c3aad) (`Add explicit support for floats in JsonWriter. (#2130)`) · **Issue:** [#2134 ↗](https://github.com/google/gson/issues/2134) · **Files:** [Comparison](./google__gson/google__gson-2134/google__gson-2134_condition_comparison.md) | [Cond A](./google__gson/google__gson-2134/google__gson-2134_cond_A_report.md) | [Cond B](./google__gson/google__gson-2134/google__gson-2134_cond_B_report.md) | [Cond C](./google__gson/google__gson-2134/google__gson-2134_cond_C_report.md)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100.0% | 100.0% | 100.0% |
| **File Precision** | 100.0% | 100.0% | 50.0% |
| **File F1-Score** | 100.0% | 100.0% | 66.7% |
| **Exact File Match** | ✅ Yes | ✅ Yes | ✅ Yes *(⚠️ +1 spurious)* |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **Fault Window Localized** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls (Source / SootUp)** | 3 (3 / 0) | 2 (2 / 0) | 14 (10 / 4) |
| **FL Total Tokens** | 16,518 | 13,830 | 189,093 |
| **FL Latency** | 14.4s | 25.1s | 63.7s |
| **Patch Generated / Compile Check** | ✅ / ✅ | ✅ / ✅ | ✅ / ✅ |
| **Repair Tokens / Attempts / Latency** | 4,190 / 1 / 39.1s | 4,280 / 1 / 42.2s | 9,778 / 1 / 72.5s |
| **`FAIL_TO_PASS`** | 2/2 | 2/2 | 2/2 |
| **`PASS_TO_PASS`** | 1/1 | 1/1 | 1/1 |
| **SWE-bench Resolved** | **✅ Yes** | **✅ Yes** | **✅ Yes** |

#### `google__gson-2158` — Multi (2) <a id="googlegson2158"></a>

**Base Commit:** [`796193d0` ↗](https://github.com/google/gson/commit/796193d0326a2f44bc314bf24262732ea3e64014) (`Improve versioning support documentation and validate version (#2214)`) · **Issue:** [#2158 ↗](https://github.com/google/gson/issues/2158) · **Files:** [Comparison](./google__gson/google__gson-2158/google__gson-2158_condition_comparison.md) | [Cond A](./google__gson/google__gson-2158/google__gson-2158_cond_A_report.md) | [Cond B](./google__gson/google__gson-2158/google__gson-2158_cond_B_report.md) | [Cond C](./google__gson/google__gson-2158/google__gson-2158_cond_C_report.md)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 50.0% | 100.0% | 100.0% |
| **File Precision** | 100.0% | 100.0% | 100.0% |
| **File F1-Score** | 66.7% | 100.0% | 100.0% |
| **Exact File Match** | ❌ No | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **Fault Window Localized** | ❌ No | ✅ Yes | ✅ Yes |
| **Tool Calls (Source / SootUp)** | 15 (15 / 0) | 14 (14 / 0) | 18 (16 / 2) |
| **FL Total Tokens** | 81,750 | 212,384 | 210,242 |
| **FL Latency** | 25.9s | 41.1s | 48.3s |
| **Patch Generated / Compile Check** | ✅ / ✅ | ✅ / ✅ | ✅ / ✅ |
| **Repair Tokens / Attempts / Latency** | 28,609 / 3 / 141.8s | 23,260 / 2 / 112.7s | 22,495 / 2 / 96.5s |
| **`FAIL_TO_PASS`** | 4/6 | 6/6 | 6/6 |
| **`PASS_TO_PASS`** | 0/4 | 4/4 | 4/4 |
| **Initial Resolved (Pass@1)** | ❌ No | ✅ Yes | ✅ Yes |
| **Verification Attempts / Latency** | 3 / 223.7s | 1 / 100.1s | 1 / 100.3s |
| **SWE-bench Resolved** | **❌ No** | **✅ Yes** | **✅ Yes** |

#### `google__gson-2311` — Single (1) <a id="googlegson2311"></a>

**Base Commit:** [`9f26679e` ↗](https://github.com/google/gson/commit/9f26679e7a96f0bb9952c326b2d9f79ef03ea9f5) (`Adds Error Prone to the `maven-compiler-plugin` (#2308)`) · **Issue:** [#2311 ↗](https://github.com/google/gson/issues/2311) · **Files:** [Comparison](./google__gson/google__gson-2311/google__gson-2311_condition_comparison.md) | [Cond A](./google__gson/google__gson-2311/google__gson-2311_cond_A_report.md) | [Cond B](./google__gson/google__gson-2311/google__gson-2311_cond_B_report.md) | [Cond C](./google__gson/google__gson-2311/google__gson-2311_cond_C_report.md)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100.0% | 100.0% | 100.0% |
| **File Precision** | 100.0% | 100.0% | 100.0% |
| **File F1-Score** | 100.0% | 100.0% | 100.0% |
| **Exact File Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **Fault Window Localized** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls (Source / SootUp)** | 2 (2 / 0) | 2 (2 / 0) | 7 (3 / 4) |
| **FL Total Tokens** | 7,907 | 20,503 | 69,865 |
| **FL Latency** | 6.1s | 27.3s | 35.8s |
| **Patch Generated / Compile Check** | ✅ / ❌ | ✅ / ❌ | ✅ / ❌ |
| **Repair Tokens / Attempts / Latency** | 20,070 / 3 / 370.4s | 38,449 / 4 / 525.3s | 28,571 / 5 / 407.8s |
| **`FAIL_TO_PASS`** | 1/1 | 1/1 | 1/1 |
| **`PASS_TO_PASS`** | 2/2 | 2/2 | 2/2 |
| **Initial Resolved (Pass@1)** | ✅ Yes | ❌ No | ❌ No |
| **Verification Attempts / Latency** | 1 / 95.3s | 2 / 182.2s | 3 / 264.2s |
| **SWE-bench Resolved** | **✅ Yes** | **✅ Yes** | **✅ Yes** |

#### `google__gson-2479` — Single (1) <a id="googlegson2479"></a>

**Base Commit:** [`4dfae77a` ↗](https://github.com/google/gson/commit/4dfae77af3d543bea2782f85a154cc070290f086) (`Bump com.github.siom79.japicmp:japicmp-maven-plugin (#2504)`) · **Issue:** [#2479 ↗](https://github.com/google/gson/issues/2479) · **Files:** [Comparison](./google__gson/google__gson-2479/google__gson-2479_condition_comparison.md) | [Cond A](./google__gson/google__gson-2479/google__gson-2479_cond_A_report.md) | [Cond B](./google__gson/google__gson-2479/google__gson-2479_cond_B_report.md) | [Cond C](./google__gson/google__gson-2479/google__gson-2479_cond_C_report.md)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100.0% | 100.0% | 100.0% |
| **File Precision** | 100.0% | 100.0% | 100.0% |
| **File F1-Score** | 100.0% | 100.0% | 100.0% |
| **Exact File Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **Fault Window Localized** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls (Source / SootUp)** | 14 (14 / 0) | 3 (3 / 0) | 17 (12 / 5) |
| **FL Total Tokens** | 159,287 | 23,247 | 174,429 |
| **FL Latency** | 25.5s | 11.3s | 57.4s |
| **Patch Generated / Compile Check** | ✅ / ✅ | ✅ / ✅ | ✅ / ✅ |
| **Repair Tokens / Attempts / Latency** | 13,711 / 2 / 125.4s | 22,527 / 3 / 152.8s | 21,950 / 3 / 150.5s |
| **`FAIL_TO_PASS`** | 2/2 | 2/2 | 2/2 |
| **`PASS_TO_PASS`** | 1/1 | 1/1 | 1/1 |
| **Initial Resolved (Pass@1)** | ❌ No | ❌ No | ❌ No |
| **Verification Attempts / Latency** | 2 / 167.6s | 2 / 168.1s | 2 / 166.3s |
| **SWE-bench Resolved** | **✅ Yes** | **✅ Yes** | **✅ Yes** |

---

### [`javaparser/javaparser`](https://github.com/javaparser/javaparser) <a id="repo-javaparserjavaparser"></a>

- **Per-repo combined report:** *Not generated yet — task-level reports linked below.*

#### `javaparser__javaparser-4538` — Single (1) <a id="javaparserjavaparser4538"></a>

**Base Commit:** [`e0eb16b8` ↗](https://github.com/javaparser/javaparser/commit/e0eb16b8870fc05c03ab794e502dd76f97422e26) (`chore(deps): update dependency org.apache.maven.plugins:maven-install-plugin to v3.1.3`) · **Issue:** [#4538 ↗](https://github.com/javaparser/javaparser/issues/4538) · **Files:** [Comparison](./javaparser__javaparser/javaparser__javaparser-4538/javaparser__javaparser-4538_condition_comparison.md) | [Cond A](./javaparser__javaparser/javaparser__javaparser-4538/javaparser__javaparser-4538_cond_A_report.md) | [Cond B](./javaparser__javaparser/javaparser__javaparser-4538/javaparser__javaparser-4538_cond_B_report.md) | [Cond C](./javaparser__javaparser/javaparser__javaparser-4538/javaparser__javaparser-4538_cond_C_report.md)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100.0% | 100.0% | 100.0% |
| **File Precision** | 100.0% | 100.0% | 100.0% |
| **File F1-Score** | 100.0% | 100.0% | 100.0% |
| **Exact File Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **Fault Window Localized** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls (Source / SootUp)** | 2 (2 / 0) | 2 (2 / 0) | 7 (5 / 2) |
| **FL Total Tokens** | 6,436 | 29,517 | 67,200 |
| **FL Latency** | 5.9s | 30.5s | 46.6s |
| **Patch Generated / Compile Check** | ✅ / ✅ | ✅ / ✅ | ✅ / ✅ |
| **Repair Tokens / Attempts / Latency** | 3,547 / 1 / 42.5s | 3,620 / 1 / 52.3s | 3,486 / 1 / 40.0s |
| **`FAIL_TO_PASS`** | 1/1 | 1/1 | 1/1 |
| **`PASS_TO_PASS`** | 1/1 | 1/1 | 1/1 |
| **Initial Resolved (Pass@1)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Verification Attempts / Latency** | 1 / 123.2s | 1 / 126.5s | 1 / 125.9s |
| **SWE-bench Resolved** | **✅ Yes** | **✅ Yes** | **✅ Yes** |

---

### [`projectlombok/lombok`](https://github.com/projectlombok/lombok) <a id="repo-projectlomboklombok"></a>

- **Per-repo combined report:** *Not generated yet — task-level reports linked below.*

#### `projectlombok__lombok-2792` — Single (1) <a id="projectlomboklombok2792"></a>

**Base Commit:** [`9b3e8471` ↗](https://github.com/projectlombok/lombok/commit/9b3e84717d301d7a6829420f5849cf1465e73131) (`Merge pull request #2793 from Rawi01/license`) · **Issue:** [#2792 ↗](https://github.com/projectlombok/lombok/issues/2792) · **Files:** [Comparison](./projectlombok__lombok/projectlombok__lombok-2792/projectlombok__lombok-2792_condition_comparison.md) | [Cond A](./projectlombok__lombok/projectlombok__lombok-2792/projectlombok__lombok-2792_cond_A_report.md) | [Cond B](./projectlombok__lombok/projectlombok__lombok-2792/projectlombok__lombok-2792_cond_B_report.md) | [Cond C](./projectlombok__lombok/projectlombok__lombok-2792/projectlombok__lombok-2792_cond_C_report.md)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100.0% | 100.0% | 100.0% |
| **File Precision** | 100.0% | 100.0% | 100.0% |
| **File F1-Score** | 100.0% | 100.0% | 100.0% |
| **Exact File Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 54.0 lines | 60.0 lines | 69.0 lines |
| **Fault Window Localized** | ✅ Yes *(via method hit)* | ✅ Yes *(via method hit)* | ✅ Yes *(via method hit)* |
| **Tool Calls (Source / SootUp)** | 10 (10 / 0) | 7 (7 / 0) | 15 (13 / 2) |
| **FL Total Tokens** | 47,847 | 59,608 | 185,345 |
| **FL Latency** | 19.9s | 35.3s | 37.7s |
| **Patch Generated / Compile Check** | ✅ / ✅ | ✅ / ✅ | ✅ / ✅ |
| **Repair Tokens / Attempts / Latency** | 16,179 / 3 / 75.3s | 17,172 / 3 / 74.6s | 39,599 / 6 / 155.5s |
| **`FAIL_TO_PASS`** | 0/1 | 0/1 | 0/1 |
| **`PASS_TO_PASS`** | 282/300 | 280/300 | 300/300 |
| **Initial Resolved (Pass@1)** | ❌ No | ❌ No | ❌ No |
| **Verification Attempts / Latency** | 3 / 209.1s | 3 / 210.1s | 3 / 210.5s |
| **SWE-bench Resolved** | **❌ No** | **❌ No** | **❌ No** |

---

### [`reactivex/rxjava`](https://github.com/reactivex/rxjava) <a id="repo-reactivexrxjava"></a>

- **Per-repo combined report:** *Not generated yet — task-level reports linked below.*

#### `reactivex__rxjava-7597` — Single (1) <a id="reactivexrxjava7597"></a>

**Base Commit:** [`13a8d836` ↗](https://github.com/reactivex/rxjava/commit/13a8d83656940dce0c18e8e0a2a17ac157dd1ddb) (`Hash-pin GitHub Actions (#7594)`) · **Issue:** [#7597 ↗](https://github.com/reactivex/rxjava/issues/7597) · **Files:** [Comparison](./reactivex__rxjava/reactivex__rxjava-7597/reactivex__rxjava-7597_condition_comparison.md) | [Cond A](./reactivex__rxjava/reactivex__rxjava-7597/reactivex__rxjava-7597_cond_A_report.md) | [Cond B](./reactivex__rxjava/reactivex__rxjava-7597/reactivex__rxjava-7597_cond_B_report.md) | [Cond C](./reactivex__rxjava/reactivex__rxjava-7597/reactivex__rxjava-7597_cond_C_report.md)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100.0% | 100.0% | 100.0% |
| **File Precision** | 100.0% | 100.0% | 100.0% |
| **File F1-Score** | 100.0% | 100.0% | 100.0% |
| **Exact File Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ❌ No | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 1.0 lines | 0.0 lines | 0.0 lines |
| **Fault Window Localized** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls (Source / SootUp)** | 8 (8 / 0) | 5 (5 / 0) | 13 (10 / 3) |
| **FL Total Tokens** | 62,513 | 116,300 | 122,895 |
| **FL Latency** | 34.7s | 44.8s | 70.9s |
| **Patch Generated / Compile Check** | ✅ / ✅ | ✅ / ✅ | ✅ / ✅ |
| **Repair Tokens / Attempts / Latency** | 3,594 / 1 / 179.2s | 3,473 / 1 / 183.7s | 3,292 / 1 / 167.8s |
| **`FAIL_TO_PASS`** | 1/1 | 1/1 | 1/1 |
| **`PASS_TO_PASS`** | 56/56 | 56/56 | 56/56 |
| **Initial Resolved (Pass@1)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Verification Attempts / Latency** | 1 / 200.1s | 1 / 223.5s | 1 / 178.7s |
| **SWE-bench Resolved** | **✅ Yes** | **✅ Yes** | **✅ Yes** |

---

## 7. Metric Definitions & Data-Quality Notes

### 7.1. Experimental Conditions
- **Condition A (Source Only):** Bug report + local source navigation tools (`find_files`, `list_directory`, `search_source_code`, `read_source_file`). No static analysis.
- **Condition B (Precomputed Facts):** Same source tools + ahead-of-time SootUp bytecode facts (class hierarchies, allocation sites) injected into the initial prompt.
- **Condition C (On-Demand MCP):** Same source tools + live SootUp 3.x static analysis tools (`sootup_hierarchy`, `sootup_inspect_method`, `sootup_find_allocations`, `sootup_find_invocations`, `sootup_callgraph`) over MCP.

### 7.2. Data-Quality & Schema Notes
- <a id="note-exact-match"></a>**¹ Exact File Match vs. Spurious Files (`google__gson-2134`, Cond C):** `MetricsCalculator.compute` (`llm_augmentation/evaluation/metrics.py`) sets `exact_file_match = (len(missed_base) == 0 and len(matched_base) == total_gold)` without checking `len(spurious_base) == 0`. On `google__gson-2134` Cond C, `UtcDateTypeAdapter.java` is predicted as a spurious file alongside `ISO8601Utils.java` (`file_recall = 1.0`, `file_precision = 0.5`), yet `exact_file_match` is stored as `true`. Section 1 therefore reports both the stored value (C: **14/15**) and the strict no-spurious value (C: **13/15**).
- <a id="note-fault-window"></a>**² Fault Window Localized vs. 25-Line Threshold (`projectlombok__lombok-2792`):** `MetricsCalculator.compute` sets `fault_window_localized = exact_file_match and (method_hit or exact_line_hit or min_line_dist <= 25)`. Because `lombok-2792` matches method `visitLocal`, `fault_window_localized` is stored as `true` in all three conditions even though `min_line_distance` is `54.0 / 60.0 / 69.0` lines. Section 1 shows both the stored value and the strict `0 spurious & ≤25 lines` count.
- <a id="note-2311"></a>**³ Stage-2 Baseline Test Failure vs. Stage-3 Resolved (`google__gson-2311`):** `compile_passed` is `false` for A, B, and C because existing baseline tests in `JsonPrimitiveTest` (e.g., `testEqualsIntegerAndBigInteger`) failed during Stage-2 checking; all three generated patches still passed Stage-3 Docker SWE-bench verification (`1/1 F2P`, `2/2 P2P`, `swebench_resolved = true`).
- <a id="note-schema"></a>**⁴ Older `eval.json` Schema (6/15 Tasks):** Six earlier runs (`apache__druid-13704`, `google__gson-1014`, `-1093`, `-2024`, `-2061`, `-2134`) predate `initial_swebench_resolved`, `verification_attempts`, and `verification_latency_seconds` in `rq1b_repair`. Section 1 reports Pass@1 both on the **9 recorded tasks only** and with the **fallback convention** used by `scripts/generate_combined_report.py` (defaulting missing `initial_swebench_resolved` to `swebench_resolved`).
- <a id="note-missing-combined"></a>**⁵ Missing Per-Repo Combined Reports:** `javaparser/javaparser`, `projectlombok/lombok`, `reactivex/rxjava` contain complete task-level evaluation files for Conditions A, B, and C, though no individual `<repo>_combined_condition_comparison.md` file has been generated yet.
- **Base Commit Subjects:** Some SWE-bench `base_commit` subjects reflect merge, release, or dependency-chore commits immediately preceding the issue fix; they are shown verbatim from `eval.json`.
