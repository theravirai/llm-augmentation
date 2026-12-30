# Zero-Oracle Self-Test Evaluation (`v2.0`): `javaparser/javaparser`

> **Protocol:** Reuses frozen Stage-1 localizations (`A/B/C`) from `v1.0-thesis-43tasks-aligned` with **ONE shared, frozen self-generated JUnit test per task** (`gpt-oss-120b`, blind to `test_patch` and `A/B/C`), bounded implementation retries (`max_self_test_retries = 2`), zero test files in `model_patch`, and a **single-shot official hidden SWE-bench evaluation (`max_verification_retries = 0`)**.

- **Repository:** [`javaparser/javaparser`](https://github.com/javaparser/javaparser)
- **Audited-Valid Tasks Evaluated:** 1
- **Report Date:** December 2026
- **Companion Analysis:** [`javaparser_javaparser_analysis_and_notes.md`](javaparser_javaparser_analysis_and_notes.md) · [`docs/13`](../../../docs/13_zero_oracle_self_test_verification_and_audit.md)

---

## 1. Aggregated Summary (`N = 1` Audited-Valid Tasks)

| Metric | Cond A (Source Only) | Cond B (AOT SootUp `v4`) | Cond C (Live SootUp MCP) |
| :--- | :---: | :---: | :---: |
| Mean File Recall (reused Stage-1) | 100.0% | 100.0% | 100.0% |
| Mean File Precision (reused Stage-1) | 100.0% | 50.0% | 100.0% |
| Mean File F1 (reused Stage-1) | 100.0% | 66.7% | 100.0% |
| All Gold Files (`R=100%`) / Strict Exact | 1/1 / 1/1 | 1/1 / 0/1 | 1/1 / 1/1 |
| **`v1.0` `Pass@1` (no self-test, zero-oracle)** | 1/1 (100.0%) | 1/1 (100.0%) | 1/1 (100.0%) |
| **`v2.0` `Pass@1 + Self-Test` (single-shot hidden)** | **1/1** (100.0%) | **1/1** (100.0%) | **1/1** (100.0%) |
| Frozen Self-Test Passed on Patch | 1/1 | 1/1 | 1/1 |
| Avg Self-Test Impl Retries | 0.00 | 0.00 | 0.00 |
| Total `FAIL_TO_PASS` Passed | 1/1 | 1/1 | 1/1 |
| Total `PASS_TO_PASS` Passed | 1/1 | 1/1 | 1/1 |
| Avg Stage-2 Repair Tokens / Task | 4,768 | 6,637 | 5,074 |
| Avg Stage-2 Repair / Stage-3 Eval Latency | 106.3s / 127.0s | 108.8s / 124.5s | 105.5s / 125.5s |

---

## 2. Multi-Task Comparative Matrix

| Task ID | Commit | Scope | Shared Self-Test (`kind`, `gen_att`) | `v1.0` `P@1` (A/B/C) | Self-Test Passed (A/B/C) | `v2.0` `P@1` (A/B/C) | F2P (A/B/C) | P2P (A/B/C) |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| [`javaparser__javaparser-4561`](#javaparserjavaparser4561) | [`5be2e76b` ↗](https://github.com/javaparser/javaparser/commit/5be2e76b62e43b3c524b94463afe2294ac419fc8) | Single-file (1) | `TestSelfRepro_4561` (`exception`, att 1) | ✅ / ✅ / ✅ | ✅ / ✅ / ✅ | ✅ / ✅ / ✅ | 1/1 / 1/1 / 1/1 | 1/1 / 1/1 / 1/1 |

---

## 3. Individual Task Comparative Tables

### 3.1. `javaparser__javaparser-4561` <a id="javaparserjavaparser4561"></a>

**Verified Base Commit:** [`5be2e76b62e43b3c524b94463afe2294ac419fc8` ↗](https://github.com/javaparser/javaparser/commit/5be2e76b62e43b3c524b94463afe2294ac419fc8) (fix(deps): update dependency com.google.guava:guava to v33.3.1-jre) | **Shared Test:** `com.github.javaparser.symbolsolver.javaparsermodel.TestSelfRepro_4561` (`javaparser-symbol-solver-testing/src/test/java/com/github/javaparser/symbolsolver/javaparsermodel/TestSelfRepro_4561.java`, `gen_tokens=60,521`)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 50% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 14.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 18 (18 Source, 0 SootUp MCP) | 13 (13 Source, 0 SootUp MCP) | 20 (18 Source, 2 SootUp MCP) |
| **Total Tokens** | 137135 | 114558 | 216624 |
| **Latency** | 70.9s | 53.1s | 87.1s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Valid (Base Fail)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Passed (Patch)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Impl Retries** | 0 | 0 | 0 |
| **FAIL_TO_PASS** | 1/1 | 1/1 | 1/1 |
| **PASS_TO_PASS** | 1/1 | 1/1 | 1/1 |
| **SWE-bench Resolved** | ✅ Yes | ✅ Yes | ✅ Yes |

---
