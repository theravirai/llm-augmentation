# Zero-Oracle Self-Test Evaluation (`v2.0`): `apache/druid`

> **Protocol:** Reuses frozen Stage-1 localizations (`A/B/C`) from `v1.0-thesis-43tasks-aligned` with **ONE shared, frozen self-generated JUnit test per task** (`gpt-oss-120b`, blind to `test_patch` and `A/B/C`), bounded implementation retries (`max_self_test_retries = 2`), zero test files in `model_patch`, and a **single-shot official hidden SWE-bench evaluation (`max_verification_retries = 0`)**.

- **Repository:** [`apache/druid`](https://github.com/apache/druid)
- **Audited-Valid Tasks Evaluated:** 1
- **Report Date:** December 2026
- **Companion Analysis:** [`apache_druid_analysis_and_notes.md`](apache_druid_analysis_and_notes.md) · **New here?** [`../README.md` (reader guide & glossary)](../README.md) · [`docs/13`](../../../docs/13_zero_oracle_self_test_verification_and_audit.md)

---

## 1. Aggregated Summary (`N = 1` Audited-Valid Tasks)

| Metric | Cond A (Source Only) | Cond B (AOT SootUp `v4`) | Cond C (Live SootUp MCP) |
| :--- | :---: | :---: | :---: |
| Mean File Recall (reused Stage-1) | 33.3% | 33.3% | 33.3% |
| Mean File Precision (reused Stage-1) | 100.0% | 100.0% | 100.0% |
| Mean File F1 (reused Stage-1) | 50.0% | 50.0% | 50.0% |
| All Gold Files (`R=100%`) / Strict Exact | 0/1 / 0/1 | 0/1 / 0/1 | 0/1 / 0/1 |
| **`v1.0` `Pass@1` (no self-test, zero-oracle)** | 0/1 (0.0%) | 1/1 (100.0%) | 0/1 (0.0%) |
| **`v2.0` `Pass@1 + Self-Test` (single-shot hidden)** | **0/1** (0.0%) | **0/1** (0.0%) | **0/1** (0.0%) |
| Frozen Self-Test Passed on Patch | 0/1 | 0/1 | 0/1 |
| Avg Self-Test Impl Retries | 1.00 | 0.00 | 0.00 |
| Total `FAIL_TO_PASS` Passed | 0/3 | 0/3 | 0/3 |
| Total `PASS_TO_PASS` Passed | 0/2 | 0/2 | 0/2 |
| Avg Stage-2 Repair Tokens / Task | 36,221 | 32,187 | 36,681 |
| Avg Stage-2 Repair / Stage-3 Eval Latency | 590.1s / 109.7s | 549.7s / 192.3s | 255.4s / 87.5s |

---

## 2. Multi-Task Comparative Matrix

| Task ID | Commit | Scope | Shared Self-Test (`kind`, `gen_att`) | `v1.0` `P@1` (A/B/C) | Self-Test Passed (A/B/C) | `v2.0` `P@1` (A/B/C) | F2P (A/B/C) | P2P (A/B/C) |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| [`apache__druid-14136`](#apachedruid14136) | [`a7d41621` ↗](https://github.com/apache/druid/commit/a7d4162195a630c380d75516c24229cc23e25271) | Multi-file (3) | `TestSelfRepro_14136` (`assertion`, att 1) | ❌ / ✅ / ❌ | — / — / — | ❌ / ❌ / ❌ | 0/3 / 0/3 / 0/3 | 0/2 / 0/2 / 0/2 |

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

### 3.1. `apache__druid-14136` <a id="apachedruid14136"></a>

**Verified Base Commit:** [`a7d4162195a630c380d75516c24229cc23e25271` ↗](https://github.com/apache/druid/commit/a7d4162195a630c380d75516c24229cc23e25271) (Compaction: Block input specs not aligned with segmentGranularity. (#14127)) | **Shared Test:** `org.apache.druid.timeline.TestSelfRepro_14136` (`processing/src/test/java/org/apache/druid/timeline/TestSelfRepro_14136.java`, `gen_tokens=100,212`)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 33% | 33% | 33% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ❌ No | ❌ No | ❌ No |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 12.0 lines | 12.0 lines | 12.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ❌ No | ❌ No | ❌ No |
| **Tool Calls Breakdown** | 7 (7 Source, 0 SootUp MCP) | 8 (8 Source, 0 SootUp MCP) | 10 (8 Source, 2 SootUp MCP) |
| **Total Tokens** | 62134 | 72825 | 94555 |
| **Latency** | 43.6s | 48.1s | 62.3s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ❌ No | ❌ No | ❌ No |
| **Self-Test Valid (Base Fail)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Passed (Patch)** | N/A | N/A | N/A |
| **Self-Test Impl Retries** | 1 | 0 | 0 |
| **FAIL_TO_PASS** | 0/3 | 0/3 | 0/3 |
| **PASS_TO_PASS** | 0/2 | 0/2 | 0/2 |
| **SWE-bench Resolved** | ❌ No | ❌ No | ❌ No |

---
