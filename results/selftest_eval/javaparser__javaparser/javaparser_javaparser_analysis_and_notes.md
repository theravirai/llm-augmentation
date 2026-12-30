# `javaparser/javaparser` — Zero-Oracle Self-Test Analysis & Notes (`v2.0`, `1/2` Valid)

> **Companion table:** [`javaparser_javaparser_combined_condition_comparison.md`](javaparser_javaparser_combined_condition_comparison.md) · **Full protocol & audit:** [`docs/13`](../../../docs/13_zero_oracle_self_test_verification_and_audit.md) · **`v1.0` baseline:** [`../../comparisons/javaparser__javaparser/`](../../comparisons/javaparser__javaparser/).

## 1. Repository Coverage (`1 / 2` Audited-Valid)
- **Evaluated with shared frozen self-test (`1`):** `javaparser__javaparser-4561` (`com.github.javaparser.symbolsolver.javaparsermodel.TestSelfRepro_4561`, JUnit 5, Attempt 1, `exception`: `UnsolvedSymbolException` wrapping `UnsupportedOperationException: TextBlockLiteralExpr`).
- **Retained at zero-oracle `v1.0` `Pass@1` (`1`):** `javaparser__javaparser-4538` (`compile_error`: missing/invalid `com.github.javaparser.ast.TreeTraversal` import within 2 attempts).

## 2. Summary (`N = 1` Valid; `N = 2` Combined)
- **`javaparser-4561`:** `v1.0` `Y / Y / Y` → `v2.0` **`Y / Y / Y`** (`1/1` F2P, `1/1` P2P); all 3 passed `TestSelfRepro_4561` on **Attempt 1 (`retries = 0`)** in `~106–109s` repair + `~125s` eval (`4.8–6.6k` repair tokens).
- **Combined repo (`N = 2`):** `v1.0` `2/2 / 2/2 / 2/2` → `v2.0` **`2/2 / 2/2 / 2/2`**.

## 3. Observations
- Confirmed the **JUnit 5 + `mvnw`** path works cleanly end-to-end once the exact-package directory fallback stopped placing tests into `src/test/test_sourcecode/...` fixture folders (which had blocked `4561` during the first Phase 4a pass).
- Ceiling-effect single-file task: serves as clean cross-build-system validation rather than an A/B/C differentiator.
