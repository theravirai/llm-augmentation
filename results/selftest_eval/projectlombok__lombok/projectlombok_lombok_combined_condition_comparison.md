# Zero-Oracle Self-Test Evaluation (`v2.0`): `projectlombok/lombok`

> **Protocol:** Reuses frozen Stage-1 localizations (`A/B/C`) from `v1.0-thesis-43tasks-aligned` with **ONE shared, frozen self-generated JUnit test per task** (`gpt-oss-120b`, blind to `test_patch` and `A/B/C`), bounded implementation retries (`max_self_test_retries = 2`), zero test files in `model_patch`, and a **single-shot official hidden SWE-bench evaluation (`max_verification_retries = 0`)**.

- **Repository:** [`projectlombok/lombok`](https://github.com/projectlombok/lombok)
- **Audited-Valid Tasks Evaluated:** 3
- **Report Date:** December 2026
- **Companion Analysis:** [`projectlombok_lombok_analysis_and_notes.md`](projectlombok_lombok_analysis_and_notes.md) · **New here?** [`../README.md` (reader guide & glossary)](../README.md) · [`docs/13`](../../../docs/13_zero_oracle_self_test_verification_and_audit.md)

---

## 1. Aggregated Summary (`N = 3` Audited-Valid Tasks)

| Metric | Cond A (Source Only) | Cond B (AOT SootUp `v4`) | Cond C (Live SootUp MCP) |
| :--- | :---: | :---: | :---: |
| Mean File Recall (reused Stage-1) | 72.2% | 61.1% | 83.3% |
| Mean File Precision (reused Stage-1) | 100.0% | 100.0% | 91.7% |
| Mean File F1 (reused Stage-1) | 82.2% | 72.2% | 84.1% |
| All Gold Files (`R=100%`) / Strict Exact | 1/3 / 1/3 | 1/3 / 1/3 | 2/3 / 1/3 |
| **`v1.0` `Pass@1` (no self-test, zero-oracle)** | 1/3 (33.3%) | 1/3 (33.3%) | 1/3 (33.3%) |
| **`v2.0` `Pass@1 + Self-Test` (single-shot hidden)** | **1/3** (33.3%) | **0/3** (0.0%) | **2/3** (66.7%) |
| Frozen Self-Test Passed on Patch | 1/3 | 1/3 | 1/3 |
| Avg Self-Test Impl Retries | 1.67 | 1.33 | 1.33 |
| Total `FAIL_TO_PASS` Passed | 3/4 | 1/2 | 3/4 |
| Total `PASS_TO_PASS` Passed | 4/5 | 0/0 | 4/5 |
| Avg Stage-2 Repair Tokens / Task | 22,761 | 24,773 | 24,645 |
| Avg Stage-2 Repair / Stage-3 Eval Latency | 170.5s / 70.5s | 152.6s / 46.0s | 213.7s / 70.2s |

---

## 2. Multi-Task Comparative Matrix

| Task ID | Commit | Scope | Shared Self-Test (`kind`, `gen_att`) | `v1.0` `P@1` (A/B/C) | Self-Test Passed (A/B/C) | `v2.0` `P@1` (A/B/C) | F2P (A/B/C) | P2P (A/B/C) |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| [`projectlombok__lombok-3326`](#projectlomboklombok3326) | [`9e6f66c5` ↗](https://github.com/projectlombok/lombok/commit/9e6f66c557205bff3c87eefb4c7a7631d0b89ff0) | Multi-file (2) | `TestSelfRepro_3326` (`assertion`, att 2) | ❌ / ❌ / ❌ | ❌ / — / ❌ | ❌ / ❌ / ❌ | 1/1 / 0/0 / 0/1 | 3/4 / 0/0 / 3/4 |
| [`projectlombok__lombok-3422`](#projectlomboklombok3422) | [`dbd6ad41` ↗](https://github.com/projectlombok/lombok/commit/dbd6ad41df78e1c1491be60ec0166ceb3bd8bb05) | Single-file (1) | `TestHelperDirectInMethod` (`assertion`, att 2) | ✅ / ✅ / ❌ | ❌ / — / ❌ | ✅ / ❌ / ✅ | 1/1 / 0/0 / 1/1 | 1/1 / 0/0 / 1/1 |
| [`projectlombok__lombok-3602`](#projectlomboklombok3602) | [`f3a4b1b4` ↗](https://github.com/projectlombok/lombok/commit/f3a4b1b4151a9dd1646f1b170c17f5f29903f45a) | Multi-file (3) | `TestSelfRepro_3602` (`assertion`, att 2) | ❌ / ❌ / ✅ | ✅ / ✅ / ✅ | ❌ / ❌ / ✅ | 1/2 / 1/2 / 2/2 | 0/0 / 0/0 / 0/0 |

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

### 3.1. `projectlombok__lombok-3326` <a id="projectlomboklombok3326"></a>

**Verified Base Commit:** [`9e6f66c557205bff3c87eefb4c7a7631d0b89ff0` ↗](https://github.com/projectlombok/lombok/commit/9e6f66c557205bff3c87eefb4c7a7631d0b89ff0) (Merge pull request #3325 from Rawi01/builder-default-array) | **Shared Test:** `lombok.transform.TestSelfRepro_3326` (`test/transform/src/lombok/transform/TestSelfRepro_3326.java`, `gen_tokens=159,951`)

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
| **Container Compile Pass** | ✅ Yes | ❌ No | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | N/A | ✅ Yes |
| **Self-Test Valid (Base Fail)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Passed (Patch)** | ❌ No | N/A | ❌ No |
| **Self-Test Impl Retries** | 2 | 0 | 2 |
| **FAIL_TO_PASS** | 1/1 | 0/0 | 0/1 |
| **PASS_TO_PASS** | 3/4 | 0/0 (none in task) | 3/4 |
| **SWE-bench Resolved** | ❌ No | ❌ No | ❌ No |

---

### 3.2. `projectlombok__lombok-3422` <a id="projectlomboklombok3422"></a>

**Verified Base Commit:** [`dbd6ad41df78e1c1491be60ec0166ceb3bd8bb05` ↗](https://github.com/projectlombok/lombok/commit/dbd6ad41df78e1c1491be60ec0166ceb3bd8bb05) (Merge pull request #3387 from jeff87218/master) | **Shared Test:** `lombok.bytecode.TestHelperDirectInMethod` (`test/bytecode/src/lombok/bytecode/TestHelperDirectInMethod.java`, `gen_tokens=137,151`)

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
| **Container Compile Pass** | ✅ Yes | ❌ No | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | N/A | ✅ Yes |
| **Self-Test Valid (Base Fail)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Passed (Patch)** | ❌ No | N/A | ❌ No |
| **Self-Test Impl Retries** | 2 | 2 | 2 |
| **FAIL_TO_PASS** | 1/1 | 0/0 | 1/1 |
| **PASS_TO_PASS** | 1/1 | 0/0 (none in task) | 1/1 |
| **SWE-bench Resolved** | ✅ Yes | ❌ No | ✅ Yes |

---

### 3.3. `projectlombok__lombok-3602` <a id="projectlomboklombok3602"></a>

**Verified Base Commit:** [`f3a4b1b4151a9dd1646f1b170c17f5f29903f45a` ↗](https://github.com/projectlombok/lombok/commit/f3a4b1b4151a9dd1646f1b170c17f5f29903f45a) (Merge pull request #3600 from Rawi01/eclipse-dependency-download-with-version-support) | **Shared Test:** `lombok.bytecode.TestSelfRepro_3602` (`src/test/java/lombok/bytecode/TestSelfRepro_3602.java`, `gen_tokens=258,137`)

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
| **Latency** | 22.6s | 41.6s | 58.5s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Valid (Base Fail)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Passed (Patch)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Impl Retries** | 1 | 2 | 0 |
| **FAIL_TO_PASS** | 1/2 | 1/2 | 2/2 |
| **PASS_TO_PASS** | 0/0 (none in task) | 0/0 (none in task) | 0/0 (none in task) |
| **SWE-bench Resolved** | ❌ No | ❌ No | ✅ Yes |

---
