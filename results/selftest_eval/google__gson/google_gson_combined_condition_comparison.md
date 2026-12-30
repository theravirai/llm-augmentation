# Zero-Oracle Self-Test Evaluation (`v2.0`): `google/gson`

> **Protocol:** Reuses frozen Stage-1 localizations (`A/B/C`) from `v1.0-thesis-43tasks-aligned` with **ONE shared, frozen self-generated JUnit test per task** (`gpt-oss-120b`, blind to `test_patch` and `A/B/C`), bounded implementation retries (`max_self_test_retries = 2`), zero test files in `model_patch`, and a **single-shot official hidden SWE-bench evaluation (`max_verification_retries = 0`)**.

- **Repository:** [`google/gson`](https://github.com/google/gson)
- **Audited-Valid Tasks Evaluated:** 9
- **Report Date:** December 2026
- **Companion Analysis:** [`google_gson_analysis_and_notes.md`](google_gson_analysis_and_notes.md) · **New here?** [`../README.md` (reader guide & glossary)](../README.md) · [`docs/13`](../../../docs/13_zero_oracle_self_test_verification_and_audit.md)

---

## 1. Aggregated Summary (`N = 9` Audited-Valid Tasks)

| Metric | Cond A (Source Only) | Cond B (AOT SootUp `v4`) | Cond C (Live SootUp MCP) |
| :--- | :---: | :---: | :---: |
| Mean File Recall (reused Stage-1) | 94.4% | 100.0% | 94.4% |
| Mean File Precision (reused Stage-1) | 100.0% | 100.0% | 94.4% |
| Mean File F1 (reused Stage-1) | 96.3% | 100.0% | 94.4% |
| All Gold Files (`R=100%`) / Strict Exact | 8/9 / 8/9 | 9/9 / 9/9 | 8/9 / 8/9 |
| **`v1.0` `Pass@1` (no self-test, zero-oracle)** | 5/9 (55.6%) | 6/9 (66.7%) | 5/9 (55.6%) |
| **`v2.0` `Pass@1 + Self-Test` (single-shot hidden)** | **6/9** (66.7%) | **6/9** (66.7%) | **6/9** (66.7%) |
| Frozen Self-Test Passed on Patch | 8/9 | 9/9 | 8/9 |
| Avg Self-Test Impl Retries | 0.11 | 0.11 | 0.11 |
| Total `FAIL_TO_PASS` Passed | 15/20 | 16/20 | 15/20 |
| Total `PASS_TO_PASS` Passed | 11/18 | 13/18 | 11/18 |
| Avg Stage-2 Repair Tokens / Task | 8,077 | 9,705 | 9,924 |
| Avg Stage-2 Repair / Stage-3 Eval Latency | 120.8s / 77.7s | 111.1s / 79.3s | 126.8s / 77.4s |

---

## 2. Multi-Task Comparative Matrix

| Task ID | Commit | Scope | Shared Self-Test (`kind`, `gen_att`) | `v1.0` `P@1` (A/B/C) | Self-Test Passed (A/B/C) | `v2.0` `P@1` (A/B/C) | F2P (A/B/C) | P2P (A/B/C) |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| [`google__gson-1014`](#googlegson1014) | [`7719e73a` ↗](https://github.com/google/gson/commit/7719e73a108c450666613c279bedaed724cd9cc9) | Single-file (1) | `TestSelfRepro_1014` (`exception`, att 1) | ✅ / ✅ / ✅ | ✅ / ✅ / ✅ | ✅ / ✅ / ✅ | 2/2 / 2/2 / 2/2 | 0/0 / 0/0 / 0/0 |
| [`google__gson-1093`](#googlegson1093) | [`0aaef0fd` ↗](https://github.com/google/gson/commit/0aaef0fd1bb1b9729543dc40168adfb829eb75a4) | Single-file (1) | `TestSelfRepro_1093` (`exception`, att 1) | ✅ / ✅ / ✅ | ✅ / ✅ / ✅ | ✅ / ✅ / ✅ | 1/1 / 1/1 / 1/1 | 4/4 / 4/4 / 4/4 |
| [`google__gson-1100`](#googlegson1100) | [`f0aa1118` ↗](https://github.com/google/gson/commit/f0aa1118e9ef66ed324f9a63cdfb551cb4e9eca5) | Single-file (1) | `TestSelfRepro_1100` (`exception`, att 1) | ❌ / ❌ / ❌ | ✅ / ✅ / ✅ | ❌ / ❌ / ❌ | 0/1 / 0/1 / 0/1 | 0/2 / 0/2 / 0/2 |
| [`google__gson-2024`](#googlegson2024) | [`16b42ff5` ↗](https://github.com/google/gson/commit/16b42ff5805074126c2e5484450c182773e408a2) | Single-file (1) | `TestSelfRepro_2024` (`assertion`, att 1) | ✅ / ✅ / ✅ | ✅ / ✅ / ✅ | ✅ / ✅ / ✅ | 3/3 / 3/3 / 3/3 | 0/0 / 0/0 / 0/0 |
| [`google__gson-2061`](#googlegson2061) | [`be0a1f4f` ↗](https://github.com/google/gson/commit/be0a1f4ff74bcd01580887cc9f3ec592d773f24c) | Multi-file (2) | `TestSelfRepro_2061` (`assertion`, att 1) | ✅ / ✅ / ✅ | ✅ / ✅ / ✅ | ✅ / ✅ / ✅ | 2/2 / 2/2 / 2/2 | 4/4 / 4/4 / 4/4 |
| [`google__gson-2134`](#googlegson2134) | [`96ab171e` ↗](https://github.com/google/gson/commit/96ab171eb48dcea94fd9b8f425f65c531e6c3aad) | Single-file (1) | `TestSelfRepro_2134` (`assertion`, att 1) | ✅ / ✅ / ✅ | ✅ / ✅ / ✅ | ✅ / ✅ / ✅ | 2/2 / 2/2 / 2/2 | 1/1 / 1/1 / 1/1 |
| [`google__gson-2158`](#googlegson2158) | [`796193d0` ↗](https://github.com/google/gson/commit/796193d0326a2f44bc314bf24262732ea3e64014) | Multi-file (2) | `TestSelfRepro_2158` (`assertion`, att 2) | ❌ / ✅ / ❌ | ✅ / ✅ / ✅ | ❌ / ✅ / ❌ | 4/6 / 6/6 / 4/6 | 0/4 / 4/4 / 0/4 |
| [`google__gson-2311`](#googlegson2311) | [`9f26679e` ↗](https://github.com/google/gson/commit/9f26679e7a96f0bb9952c326b2d9f79ef03ea9f5) | Single-file (1) | `TestSelfRepro_2311` (`exception`, att 1) | ❌ / ❌ / ❌ | — / ✅ / — | ✅ / ❌ / ✅ | 1/1 / 0/1 / 1/1 | 2/2 / 0/2 / 2/2 |
| [`google__gson-2479`](#googlegson2479) | [`4dfae77a` ↗](https://github.com/google/gson/commit/4dfae77af3d543bea2782f85a154cc070290f086) | Single-file (1) | `TestSelfRepro_2479` (`assertion`, att 2) | ❌ / ❌ / ❌ | ✅ / ✅ / ✅ | ❌ / ❌ / ❌ | 0/2 / 0/2 / 0/2 | 0/1 / 0/1 / 0/1 |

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

### 3.1. `google__gson-1014` <a id="googlegson1014"></a>

**Verified Base Commit:** [`7719e73a108c450666613c279bedaed724cd9cc9` ↗](https://github.com/google/gson/commit/7719e73a108c450666613c279bedaed724cd9cc9) (Merge pull request #1012 from BloodShura/master) | **Shared Test:** `com.google.gson.internal.bind.TestSelfRepro_1014` (`gson/src/test/java/com/google/gson/internal/bind/TestSelfRepro_1014.java`, `gen_tokens=90,204`)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ❌ No | ❌ No | ❌ No |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 9 (9 Source, 0 SootUp MCP) | 5 (5 Source, 0 SootUp MCP) | 12 (10 Source, 2 SootUp MCP) |
| **Total Tokens** | 59165 | 38724 | 127841 |
| **Latency** | 29.8s | 23.1s | 33.4s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Valid (Base Fail)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Passed (Patch)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Impl Retries** | 0 | 0 | 0 |
| **FAIL_TO_PASS** | 2/2 | 2/2 | 2/2 |
| **PASS_TO_PASS** | 0/0 (none in task) | 0/0 (none in task) | 0/0 (none in task) |
| **SWE-bench Resolved** | ✅ Yes | ✅ Yes | ✅ Yes |

---

### 3.2. `google__gson-1093` <a id="googlegson1093"></a>

**Verified Base Commit:** [`0aaef0fd1bb1b9729543dc40168adfb829eb75a4` ↗](https://github.com/google/gson/commit/0aaef0fd1bb1b9729543dc40168adfb829eb75a4) ([maven-release-plugin] prepare for next development iteration) | **Shared Test:** `com.google.gson.stream.TestSelfRepro_1093` (`gson/src/test/java/com/google/gson/stream/TestSelfRepro_1093.java`, `gen_tokens=59,204`)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 5 (5 Source, 0 SootUp MCP) | 6 (6 Source, 0 SootUp MCP) | 19 (15 Source, 4 SootUp MCP) |
| **Total Tokens** | 28006 | 43997 | 260016 |
| **Latency** | 14.0s | 13.4s | 37.8s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Valid (Base Fail)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Passed (Patch)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Impl Retries** | 0 | 0 | 0 |
| **FAIL_TO_PASS** | 1/1 | 1/1 | 1/1 |
| **PASS_TO_PASS** | 4/4 | 4/4 | 4/4 |
| **SWE-bench Resolved** | ✅ Yes | ✅ Yes | ✅ Yes |

---

### 3.3. `google__gson-1100` <a id="googlegson1100"></a>

**Verified Base Commit:** [`f0aa1118e9ef66ed324f9a63cdfb551cb4e9eca5` ↗](https://github.com/google/gson/commit/f0aa1118e9ef66ed324f9a63cdfb551cb4e9eca5) (Java protobuf uses lower camel for all field names. When using reflection to find the generic type of repeated fields, can't use the user specified formats for field name conversion. (#1119)) | **Shared Test:** `com.google.gson.functional.TestSelfRepro_1100` (`gson/src/test/java/com/google/gson/functional/TestSelfRepro_1100.java`, `gen_tokens=83,218`)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ❌ No | ❌ No | ❌ No |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 15 (15 Source, 0 SootUp MCP) | 2 (2 Source, 0 SootUp MCP) | 11 (10 Source, 1 SootUp MCP) |
| **Total Tokens** | 101149 | 13096 | 132052 |
| **Latency** | 30.8s | 12.1s | 37.2s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Valid (Base Fail)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Passed (Patch)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Impl Retries** | 1 | 1 | 1 |
| **FAIL_TO_PASS** | 0/1 | 0/1 | 0/1 |
| **PASS_TO_PASS** | 0/2 | 0/2 | 0/2 |
| **SWE-bench Resolved** | ❌ No | ❌ No | ❌ No |

---

### 3.4. `google__gson-2024` <a id="googlegson2024"></a>

**Verified Base Commit:** [`16b42ff5805074126c2e5484450c182773e408a2` ↗](https://github.com/google/gson/commit/16b42ff5805074126c2e5484450c182773e408a2) (Update Caliper dependency; disable automatic result upload (#2019)) | **Shared Test:** `com.google.gson.TestSelfRepro_2024` (`gson/src/test/java/com/google/gson/TestSelfRepro_2024.java`, `gen_tokens=48,695`)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ❌ No | ❌ No | ❌ No |
| **Min Line Distance** | 13.0 lines | 3.0 lines | 3.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 6 (6 Source, 0 SootUp MCP) | 2 (2 Source, 0 SootUp MCP) | 7 (4 Source, 3 SootUp MCP) |
| **Total Tokens** | 27305 | 14727 | 55889 |
| **Latency** | 8.9s | 23.4s | 35.1s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Valid (Base Fail)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Passed (Patch)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Impl Retries** | 0 | 0 | 0 |
| **FAIL_TO_PASS** | 3/3 | 3/3 | 3/3 |
| **PASS_TO_PASS** | 0/0 (none in task) | 0/0 (none in task) | 0/0 (none in task) |
| **SWE-bench Resolved** | ✅ Yes | ✅ Yes | ✅ Yes |

---

### 3.5. `google__gson-2061` <a id="googlegson2061"></a>

**Verified Base Commit:** [`be0a1f4ff74bcd01580887cc9f3ec592d773f24c` ↗](https://github.com/google/gson/commit/be0a1f4ff74bcd01580887cc9f3ec592d773f24c) (Remove Gradle build support (#2063)) | **Shared Test:** `com.google.gson.stream.TestSelfRepro_2061` (`gson/src/test/java/com/google/gson/stream/TestSelfRepro_2061.java`, `gen_tokens=58,993`)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 9 (9 Source, 0 SootUp MCP) | 7 (7 Source, 0 SootUp MCP) | 10 (9 Source, 1 SootUp MCP) |
| **Total Tokens** | 52943 | 47963 | 69944 |
| **Latency** | 14.2s | 21.5s | 14.2s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Valid (Base Fail)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Passed (Patch)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Impl Retries** | 0 | 0 | 0 |
| **FAIL_TO_PASS** | 2/2 | 2/2 | 2/2 |
| **PASS_TO_PASS** | 4/4 | 4/4 | 4/4 |
| **SWE-bench Resolved** | ✅ Yes | ✅ Yes | ✅ Yes |

---

### 3.6. `google__gson-2134` <a id="googlegson2134"></a>

**Verified Base Commit:** [`96ab171eb48dcea94fd9b8f425f65c531e6c3aad` ↗](https://github.com/google/gson/commit/96ab171eb48dcea94fd9b8f425f65c531e6c3aad) (Add explicit support for floats in JsonWriter. (#2130)) | **Shared Test:** `com.google.gson.internal.bind.util.TestSelfRepro_2134` (`gson/src/test/java/com/google/gson/internal/bind/util/TestSelfRepro_2134.java`, `gen_tokens=26,062`)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 3 (3 Source, 0 SootUp MCP) | 4 (4 Source, 0 SootUp MCP) | 7 (4 Source, 3 SootUp MCP) |
| **Total Tokens** | 15570 | 34051 | 74756 |
| **Latency** | 11.8s | 22.9s | 32.8s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Valid (Base Fail)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Passed (Patch)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Impl Retries** | 0 | 0 | 0 |
| **FAIL_TO_PASS** | 2/2 | 2/2 | 2/2 |
| **PASS_TO_PASS** | 1/1 | 1/1 | 1/1 |
| **SWE-bench Resolved** | ✅ Yes | ✅ Yes | ✅ Yes |

---

### 3.7. `google__gson-2158` <a id="googlegson2158"></a>

**Verified Base Commit:** [`796193d0326a2f44bc314bf24262732ea3e64014` ↗](https://github.com/google/gson/commit/796193d0326a2f44bc314bf24262732ea3e64014) (Improve versioning support documentation and validate version (#2214)) | **Shared Test:** `com.google.gson.TestSelfRepro_2158` (`gson/src/test/java/com/google/gson/TestSelfRepro_2158.java`, `gen_tokens=36,162`)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 50% | 100% | 50% |
| **File Precision** | 100% | 100% | 50% |
| **Exact Match** | ❌ No | ✅ Yes | ❌ No |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ❌ No | ✅ Yes | ❌ No |
| **Tool Calls Breakdown** | 6 (6 Source, 0 SootUp MCP) | 17 (17 Source, 0 SootUp MCP) | 23 (13 Source, 10 SootUp MCP) |
| **Total Tokens** | 22337 | 214810 | 280723 |
| **Latency** | 20.9s | 32.1s | 46.1s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Valid (Base Fail)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Passed (Patch)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Impl Retries** | 0 | 0 | 0 |
| **FAIL_TO_PASS** | 4/6 | 6/6 | 4/6 |
| **PASS_TO_PASS** | 0/4 | 4/4 | 0/4 |
| **SWE-bench Resolved** | ❌ No | ✅ Yes | ❌ No |

---

### 3.8. `google__gson-2311` <a id="googlegson2311"></a>

**Verified Base Commit:** [`9f26679e7a96f0bb9952c326b2d9f79ef03ea9f5` ↗](https://github.com/google/gson/commit/9f26679e7a96f0bb9952c326b2d9f79ef03ea9f5) (Adds Error Prone to the `maven-compiler-plugin` (#2308)) | **Shared Test:** `com.google.gson.TestSelfRepro_2311` (`gson/src/test/java/com/google/gson/TestSelfRepro_2311.java`, `gen_tokens=32,497`)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 3 (3 Source, 0 SootUp MCP) | 3 (3 Source, 0 SootUp MCP) | 5 (4 Source, 1 SootUp MCP) |
| **Total Tokens** | 13503 | 19403 | 35058 |
| **Latency** | 15.9s | 13.1s | 19.1s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ❌ No | ✅ Yes | ❌ No |
| **Self-Test Valid (Base Fail)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Passed (Patch)** | N/A | ✅ Yes | N/A |
| **Self-Test Impl Retries** | 0 | 0 | 0 |
| **FAIL_TO_PASS** | 1/1 | 0/1 | 1/1 |
| **PASS_TO_PASS** | 2/2 | 0/2 | 2/2 |
| **SWE-bench Resolved** | ✅ Yes | ❌ No | ✅ Yes |

---

### 3.9. `google__gson-2479` <a id="googlegson2479"></a>

**Verified Base Commit:** [`4dfae77af3d543bea2782f85a154cc070290f086` ↗](https://github.com/google/gson/commit/4dfae77af3d543bea2782f85a154cc070290f086) (Bump com.github.siom79.japicmp:japicmp-maven-plugin (#2504)) | **Shared Test:** `com.google.gson.TestSelfRepro_2479` (`gson/src/test/java/com/google/gson/TestSelfRepro_2479.java`, `gen_tokens=93,447`)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 5 (5 Source, 0 SootUp MCP) | 3 (3 Source, 0 SootUp MCP) | 11 (8 Source, 3 SootUp MCP) |
| **Total Tokens** | 30365 | 16549 | 104689 |
| **Latency** | 17.1s | 17.0s | 27.2s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Valid (Base Fail)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Passed (Patch)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Impl Retries** | 0 | 0 | 0 |
| **FAIL_TO_PASS** | 0/2 | 0/2 | 0/2 |
| **PASS_TO_PASS** | 0/1 | 0/1 | 0/1 |
| **SWE-bench Resolved** | ❌ No | ❌ No | ❌ No |

---
