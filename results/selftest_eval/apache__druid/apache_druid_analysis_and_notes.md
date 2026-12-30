# `apache/druid` — Zero-Oracle Self-Test Analysis & Notes (`v2.0`, `1/5` Valid)

> **Companion table:** [`apache_druid_combined_condition_comparison.md`](apache_druid_combined_condition_comparison.md) · **Full protocol & audit:** [`docs/13`](../../../docs/13_zero_oracle_self_test_verification_and_audit.md) · **`v1.0` baseline:** [`../../comparisons/apache__druid/`](../../comparisons/apache__druid/).

## 1. Repository Coverage (`1 / 5` Audited-Valid)
- **Evaluated with shared frozen self-test (`1`):** `apache__druid-14136` (`org.apache.druid.timeline.TestSelfRepro_14136`, Attempt 1, `assertion`).
- **Retained at zero-oracle `v1.0` `Pass@1` (`4`, all `compile_error` within 2 attempts):**
  - `apache__druid-13704` (`compile_error` — Druid test API/module compilation).
  - `apache__druid-14092` (`compile_error` — `cannot find symbol` in `org.apache.druid.discovery`).
  - `apache__druid-15402` (`compile_error` — `cannot find symbol` in `org.apache.druid.query.groupby`).
  - `apache__druid-16875` (`compile_error` — `no suitable constructor/method` in Guice monitor test setup).

## 2. Summary (`N = 1` Evaluated; `N = 5` Combined)
- **Evaluated task (`14136`):** `v1.0` `Pass@1` `A: ❌ / B: ✅ / C: ❌` → `v2.0` `Pass@1 + Self-Test` `A: ❌ / B: ❌ / C: ❌` (`0/3` F2P, `0/2` P2P across all 3).
- **Combined repo (`N = 5`, 1 `v2.0` + 4 `v1.0`):** `v1.0` `3/5 / 4/5 / 3/5` → `v2.0` `3/5 / 3/5 / 3/5`.

## 3. Observations & Root-Cause Notes

### `apache__druid-14136` — *Zero-length interval matches too much data*
- **Self-test quality:** Clean, textbook reproduction on **Attempt 1** (`AssertionError: Lookup with zero-length interval should return an empty list`, `100,212` tokens). Required the Maven offline-fallback regex fix (`Missing: surefire-junit47:3.0.0-M7`) and Druid plugin skip flags (`spotbugs`/`pmd`/`animal.sniffer`) strictly for the temporary test run.
- **Why all 3 conditions scored `0/3` without even passing Stage-2 compile checks:**
  - **Cond A** (`compile_passed=False`, `st=None`, `r=1`): passed compile on Attempt 1, failed `TestSelfRepro_14136`, then Attempt 2 introduced a Druid **Checkstyle `Indentation` violation** (`VersionedIntervalTimeline.java:728`).
  - **Cond B** (`compile_passed=False`, `st=None`, `r=0`): Stage-2 regeneration hit `cannot find symbol` (`VersionedIntervalTimeline.java:735`), whereas its `v1.0` draw had passed `3/3` F2P + `2/2` P2P. This flip reflects **Stage-2 synthesis variance + strict Checkstyle/compile gating**, *not* self-test feedback.
  - **Cond C** (`compile_passed=False`, `st=None`, `r=0`): hit Druid **Checkstyle `LeftCurly`** (`VersionedIntervalTimeline.java:722`).
- **Key thesis insight:** Heavy multi-module repositories with strict Checkstyle/SpotBugs/Guice harnesses (`apache/druid`) pose two distinct barriers to zero-oracle self-test pipelines: (1) writing compilable standalone tests (`1/5` valid), and (2) satisfying strict style checks during Stage-2 patch retries (`0/3` reached the final self-test gate cleanly on `14136`).
