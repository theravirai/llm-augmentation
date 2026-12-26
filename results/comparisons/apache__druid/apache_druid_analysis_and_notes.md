# `apache/druid` — Per-Task Analysis, Reasoning & Thesis Notes (`N = 5`)

> **Configuration:** `SootUp 4.0.0`, Condition B `FACTS_CACHE_SCHEMA_VERSION = 4` (`MAX_FACTS_CHARS = 13000`, `mvnd`, JDK 11), Condition C with `[Tools unlocked:]` + unread-file source verification, `SootUpAnalyzer` with ambiguous simple-name warnings & non-JDK call-graph priority, `gpt-oss-120b` (`max_tool_iterations = 30`, `token_budget = 300000`), `--swebench-eval --verification-feedback sanitized`.
> **Uniformity:** **5/5** `apache/druid` tasks verified at `schema_version = 4` (including refreshed `14136`).
> **Companion table:** [`apache_druid_combined_condition_comparison.md`](apache_druid_combined_condition_comparison.md).

---

## 1. Executive Summary (`N = 5`)

| Metric | Cond A (Source Only) | Cond B (Precomputed v4) | Cond C (On-Demand MCP) |
| :--- | :---: | :---: | :---: |
| **Mean File Recall** | 86.7% | 86.7% | 86.7% |
| **Mean File Precision** | **100.0%** | **100.0%** | **100.0%** |
| **Mean File F1** | 90.0% | 90.0% | 90.0% |
| **All Gold Files (`exact_file_match`, R=100%)** | 80.0% (4/5) | 80.0% (4/5) | 80.0% (4/5) |
| **Strict Exact Set Match (R=100% & P=100%)** | 80.0% (4/5) | 80.0% (4/5) | 80.0% (4/5) |
| **Method Hit Rate** | **80.0% (4/5)** | **80.0% (4/5)** | 60.0% (3/5) |
| **All Files + Fault Region (Method or ≤25L)** | **80.0% (4/5)** | **80.0% (4/5)** | 60.0% (3/5) |
| **Avg Tool Calls (Src / MCP)** | **7.2 (7.2 / 0.0)** | 9.4 (9.4 / 0.0) | 13.8 (11.6 / 2.2) |
| **Avg Tokens / Latency** | **49,318 / 42.3s** | 93,682 / 63.1s | 178,455 / 74.1s |
| **`Pass@1` (`Initial Resolved`, zero-oracle)** | 60.0% (3/5) | **80.0% (4/5)** | 60.0% (3/5) |
| **Final Resolved (`Verified@3`)** | **80.0% (4/5)** | **80.0% (4/5)** | 60.0% (3/5) |
| **F2P / P2P Passed** | **6/7** / **7/9** | **6/7** / **7/9** | 3/7 / 5/9 |

### Key Cross-Task Takeaways
1. **Zero false positives across the entire repo:** Every condition achieved **100.0% File Precision** on all 5 Druid tasks (`Strict Exact Set == All Gold Files == 4/5`).
2. **Condition B led zero-oracle `Pass@1` (`4/5 = 80.0%`):** On the sole multi-file task (`14136`), all 3 conditions matched only 1/3 files (`VersionedIntervalTimeline.java`), yet **Condition B alone passed `3/3` F2P + `2/2` P2P on `Pass@1`** (A required Attempt 2; C stayed `0/3`). On `16875`, **Condition B was also the only condition whose Stage-2 patch compiled cleanly** (`compile_passed = True`), though all 3 failed `0/1` F2P.
3. **Why Condition B's token average rose vs. A:** Primarily driven by `15402` (`270.2k` vs A's `45.0k`), where `org.apache.druid.query.Query` hierarchy facts caused more exploratory turns before reaching the same `Pass@1` fix. On `13704` (`5` vs `6` calls) and `16875` (`8` vs `12` calls), Cond B was leaner than A.
4. **Condition C used 2.2 MCP calls/task cleanly:** No forced-turn starvation occurred (only `14136` triggered a single blocked turn on iteration 5 before unlocking), and C resolved `3/5` on `Pass@1`. Its only missed compile was `16875` (`compile_passed = False`), and its extra miss vs. A/B was `14136` (Stage-2 repair scope focused on `lookup` / `isOvershadowed` / `addAtKey` rather than the needed zero-length fix).

---

## 2. Task-by-Task Breakdown

### 2.1 `apache__druid-13704` — *Support Post aggregation function `pow(f1,f2)`*
- **Commit:** `51dfde028400` | **Scope:** Single-file (`ArithmeticPostAggregator.java`) | **Gold tests:** `1` F2P, `2` P2P
- **Cond B v4 facts:** `11,206 B` (`4` truncations; led with `org.apache.druid.math.expr.Function` override filter `pow` across 109 subclasses)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 100% / 100% | Yes / Yes / `0.0` | 6 (6/0) | **33,784 / 24.9s** | **Yes / Yes** (`1/1`, `2/2`, att 1) |
| B | 100% / 100% | Yes / Yes / `0.0` | **5 (5/0)** | 37,020 / 31.7s | **Yes / Yes** (`1/1`, `2/2`, att 1) |
| C | 100% / 100% | Yes / Yes / `0.0` | 9 (7/2) | 70,743 / 44.5s | **Yes / Yes** (`1/1`, `2/2`, att 1) |

- **Cond C MCP calls:** `hierarchy(ArithmeticPostAggregator)`, `find_invocations(ArithmeticPostAggregator, <init>, signature_filter=pow)`.
- **Notes:** Clean triple `Pass@1` (`1/1`, `2/2`). Cond B required the fewest calls (`5`) with nearly identical tokens to A (`37.0k` vs `33.8k`).

---

### 2.2 `apache__druid-14092` — *`DruidLeaderClient` should refresh cache for non-200 responses*
- **Commit:** `4fffee177612` | **Scope:** Single-file (`DruidLeaderClient.java`) | **Gold tests:** `1` F2P, `1` P2P
- **Cond B v4 facts:** `2,055 B` (`1` truncation; generic `*.with` matches across `org.apache.druid.math.expr.*`)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 100% / 100% | Yes / Yes / `0.0` | **3 (3/0)** | **13,345 / 17.5s** | **Yes / Yes** (`1/1`, `1/1`, att 1) |
| B | 100% / 100% | Yes / Yes / `0.0` | 4 (4/0) | 22,302 / 33.7s | **Yes / Yes** (`1/1`, `1/1`, att 1) |
| C | 100% / 100% | Yes / Yes / `0.0` | 7 (4/3) | 50,868 / 29.6s | **Yes / Yes** (`1/1`, `1/1`, att 1) |

- **Cond C MCP calls:** `find_invocations(DruidLeaderClient, go)`, `hierarchy(org.apache.druid.discovery.DruidLeaderClient)`, `hierarchy(DruidLeaderClient)`.
- **Notes:** Straightforward single-file HTTP status check in `DruidLeaderClient.go`; all 3 solved on `Pass@1` despite noisy `*.with` precomputed facts in Cond B (model ignored the irrelevant snippet immediately).

---

### 2.3 `apache__druid-14136` — *Zero-length interval matches too much data* ⭐ Cond B `Pass@1` Win
- **Commit:** `a7d4162195a6` | **Scope:** Multi-file (3 files: `JodaUtils.java`, `MultipleIntervalSegmentSpec.java`, `VersionedIntervalTimeline.java`) | **Gold tests:** `3` F2P, `2` P2P
- **Cond B v4 facts:** `12,782 B` (`6` truncations; `VersionedIntervalTimeline` override filter `overlaps` surfacing `SegmentTimeline`)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 33% / 100% | No / Yes / `12.0` | 7 (7/0) | 62,134 / 43.6s | No / **Yes** (`3/3`, `2/2`, att 2) |
| B | 33% / 100% | No / Yes / `12.0` | 8 (8/0) | 72,825 / 48.1s | **Yes / Yes** (`3/3`, `2/2`, att 1) |
| C | 33% / 100% | No / Yes / `12.0` | 10 (8/2) | 94,555 / 62.3s | No / No (`0/3`, `0/2`, att 3) |

- **Cond C MCP calls:** `find_invocations(VersionedIntervalTimeline, lookup, signature_filter=org.joda.time.Interval)`, `inspect_method(VersionedIntervalTimeline, lookup)` *(1 blocked turn at iter 5)*.
- **Notes:** Refreshed to `schema_version = 4` for 43/43 uniformity. All 3 localized `VersionedIntervalTimeline.java` (`lookup`, `12.0` lines) and missed `MultipleIntervalSegmentSpec.java` + `JodaUtils.java`. **Condition B solved all `3/3` F2P + `2/2` P2P on `Pass@1`**; A solved on Attempt 2; C stayed `0/3` after 3 verification rounds (`5` Stage-2 attempts).

---

### 2.4 `apache__druid-15402` — *Whole-query cache breaks for `groupBy` with multiple post-aggregate metrics*
- **Commit:** `1df53d6eb30a` | **Scope:** Single-file (`GroupByQueryQueryToolChest.java`) | **Gold tests:** `1` F2P, `2` P2P
- **Cond B v4 facts:** `3,954 B` (`3` truncations; `org.apache.druid.query.Query` implementers across 11 files)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 100% / 100% | Yes / No / `0.0` | **8 (8/0)** | **44,960 / 46.2s** | **Yes / Yes** (`1/1`, `2/2`, att 1) |
| B | 100% / 100% | Yes / No / `0.0` | 22 (22/0) | 270,190 / 140.7s | **Yes / Yes** (`1/1`, `2/2`, att 1) |
| C | 100% / 100% | Yes / No / `71.0` | 22 (20/2) | 343,590 / 107.2s | **Yes / Yes** (`1/1`, `2/2`, att 1) |

- **Cond C MCP calls:** `hierarchy(GroupByQueryQueryToolChest, computeResultLevelCacheKey)`, `inspect_method(GroupByQueryQueryToolChest, computeResultLevelCacheKey)`.
- **Notes:** All 3 solved on **`Pass@1`** (`1/1`, `2/2`), though broad `Query` hierarchy context sent B into extra exploration (`22` calls / `270.2k` tok vs A's `8` / `45.0k`), and C landed `71.0` lines from the gold hunk (`All Files + Fault Region: No`) while still repairing the right method in Stage 2.

---

### 2.5 `apache__druid-16875` — *`WorkerTaskCountStatsMonitor` doesn't work in Druid 30.0.0*
- **Commit:** `483a03f26c72` | **Scope:** Single-file (`WorkerTaskCountStatsMonitor.java`) | **Gold tests:** `1` F2P, `2` P2P
- **Cond B v4 facts:** `9,119 B` (`5` truncations; `AbstractMonitor` override filter `getMonitorScheduler` across 30 subclasses)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 100% / 100% | Yes / Yes / `0.0` | 12 (12/0) | 92,365 / 79.5s | No / No (`0/1`, `0/2`, att 3; **compile fail**) |
| B | 100% / 100% | Yes / Yes / `0.0` | **8 (8/0)** | **66,072 / 61.4s** | No / No (`0/1`, `0/2`, att 3; compile OK) |
| C | 100% / 100% | Yes / No / `0.0` | 21 (19/2) | 332,521 / 126.9s | No / No (`0/1`, `0/2`, att 3; **compile fail**) |

- **Cond C MCP calls:** `hierarchy(IndexerTaskCountStatsProvider)`, `find_invocations(WorkerTaskCountStatsMonitor, <init>)`.
- **Notes:** All 3 localized `WorkerTaskCountStatsMonitor.java` at `0.0` lines (`All Files + Fault Region: Yes`). **Condition B was the leanest (`8` calls, `66.1k` tok) and the only condition to pass Stage-2 compilation (`compile_passed = True`, `baseline_test_passed = True`)**, whereas A and C both failed Stage-2 compile checks across all 3 rounds (`baseline_test_passed = None`). Guice injection semantics remained hard for Stage 2 (`0/1` F2P, `0/2` P2P across all 3).
