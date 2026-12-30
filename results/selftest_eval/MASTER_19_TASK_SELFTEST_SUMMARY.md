# Master 19-Task Zero-Oracle Self-Test Summary (`v2.0`)

> **Scope:** Covers all **19/43 audited-valid** tasks (`57/57` single-shot official hidden SWE-bench runs, `max_verification_retries = 0`, zero `SelfRepro` diff leaks, zero hidden test feedback). The remaining 24 tasks (`15 compile_error`, `7 audit_rejected`, `2 passed`) retain their clean zero-oracle `v1.0` `Pass@1` scores in [`../comparisons/MASTER_43_TASK_SUMMARY.md`](../comparisons/MASTER_43_TASK_SUMMARY.md). New here? Start with [`README.md`](README.md) (reader guide & metric glossary). Full audit & false-positive catalog: [`../../docs/13_zero_oracle_self_test_verification_and_audit.md`](../../docs/13_zero_oracle_self_test_verification_and_audit.md).

## 1. Per-Repository Breakdown (Audited-Valid Subset)

| Repository | `N` Valid / Total | `v1.0` `P@1` (A / B / C) | `v2.0` `P@1 + Self-Test` (A / B / C) | Self-Test Passed (A / B / C) | Reports |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `apache/druid` | 1/5 | 0/1 / 1/1 / 0/1 | 0/1 / 0/1 / 0/1 | 0/1 / 0/1 / 0/1 | [combined](apache__druid/apache_druid_combined_condition_comparison.md) · [notes](apache__druid/apache_druid_analysis_and_notes.md) |
| `apache/lucene` | 5/9 | 3/5 / 3/5 / 3/5 | 1/5 / 2/5 / 2/5 | 4/5 / 5/5 / 4/5 | [combined](apache__lucene/apache_lucene_combined_condition_comparison.md) · [notes](apache__lucene/apache_lucene_analysis_and_notes.md) |
| `google/gson` | 9/9 | 5/9 / 6/9 / 5/9 | 6/9 / 6/9 / 6/9 | 8/9 / 9/9 / 8/9 | [combined](google__gson/google_gson_combined_condition_comparison.md) · [notes](google__gson/google_gson_analysis_and_notes.md) |
| `javaparser/javaparser` | 1/2 | 1/1 / 1/1 / 1/1 | 1/1 / 1/1 / 1/1 | 1/1 / 1/1 / 1/1 | [combined](javaparser__javaparser/javaparser_javaparser_combined_condition_comparison.md) · [notes](javaparser__javaparser/javaparser_javaparser_analysis_and_notes.md) |
| `projectlombok/lombok` | 3/17 | 1/3 / 1/3 / 1/3 | 1/3 / 0/3 / 2/3 | 1/3 / 1/3 / 1/3 | [combined](projectlombok__lombok/projectlombok_lombok_combined_condition_comparison.md) · [notes](projectlombok__lombok/projectlombok_lombok_analysis_and_notes.md) |
| `reactivex/rxjava` | 0/1 | — *(no valid self-test)* | — *(retains `v1.0` `1/1`)* | — | *(see [docs/13](../../docs/13_zero_oracle_self_test_verification_and_audit.md))* |
| **Total (`N = 19`)** | **19/43** | **10/19 / 12/19 / 10/19** | **9/19 / 9/19 / 11/19** | **14/19 / 16/19 / 14/19** | — |

## 2. Combined 43-Task Zero-Oracle Snapshot

| Scope | Metric | Cond A | Cond B (`v4`) | Cond C (MCP) |
| :--- | :--- | :---: | :---: | :---: |
| All 43 *(19 + 24 `v1.0`)* | `v1.0` `Pass@1` → `v2.0` `Pass@1 + Self-Test` | 21/43 (48.8%) → 20/43 (46.5%) | **23/43 (53.5%)** → 20/43 (46.5%) | 21/43 (48.8%) → **22/43 (51.2%)** |
| Multi-File (`N = 16`) | `v1.0` `Pass@1` → `v2.0` `Pass@1 + Self-Test` | 5/16 (31.2%) → 4/16 (25.0%) | **7/16 (43.8%)** → **5/16 (31.2%)** | 6/16 (37.5%) → **5/16 (31.2%)** |
| Single-File (`N = 27`) | `v1.0` `Pass@1` → `v2.0` `Pass@1 + Self-Test` | **16/27 (59.3%)** → 16/27 (59.3%) | **16/27 (59.3%)** → 15/27 (55.6%) | 15/27 (55.6%) → **17/27 (63.0%)** |

**Quick reading key:** `A` = Source code only · `B` = AOT SootUp `v4` facts · `C` = Live SootUp MCP tools · `v1.0 P@1` = single repair attempt, zero hidden feedback · `v2.0 P@1 + Self-Test` = frozen shared JUnit self-test (up to 2 code retries) + single-shot official hidden SWE-bench eval. Full glossary & worked example: [`README.md`](README.md).
