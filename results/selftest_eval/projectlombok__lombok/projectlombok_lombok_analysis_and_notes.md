# `projectlombok/lombok` — Zero-Oracle Self-Test Analysis & Notes (`v2.0`, `3/17` Valid)

> **Companion table:** [`projectlombok_lombok_combined_condition_comparison.md`](projectlombok_lombok_combined_condition_comparison.md) · **Full protocol & audit:** [`docs/13`](../../../docs/13_zero_oracle_self_test_verification_and_audit.md) · **`v1.0` baseline:** [`../../comparisons/projectlombok__lombok/`](../../comparisons/projectlombok__lombok/).

## 1. Repository Coverage (`3 / 17` Audited-Valid)
- **Evaluated with shared frozen self-test (`3`):** `3326`, `3422`, `3602` (all `assertion` kind; generated via `-proc:none` `javac` + `org.junit.runner.JUnitCore`).
- **Retained at zero-oracle `v1.0` `Pass@1` (`14`):**
  - `7` `audit_rejected` (`3009`, `3052`, `3312`, `3371`, `3571`, `3594`, `3697` — see exact reasons in [`docs/13`](../../../docs/13_zero_oracle_self_test_verification_and_audit.md#3-why-false-positives-happened-full-catalog-of-caught-cases)).
  - `5` `compile_error` (`2792`, `3042`, `3215`, `3350`, `3479`).
  - `2` `passed` on unpatched `base_commit` (`3486`, `3674` — failed the reproduction gate).

## 2. Summary (`N = 3` Valid Subset; `N = 17` Combined)
- **Valid subset (`N = 3`):** `v1.0` `Pass@1` `A: 1/3 / B: 1/3 / C: 1/3` → `v2.0` `Pass@1 + Self-Test` `A: 1/3 / B: 0/3 / C: 2/3`.
- **Combined repo (`N = 17`, 3 `v2.0` + 14 `v1.0`):** `v1.0` `5/17 / 5/17 / 5/17` → `v2.0` `5/17 / 4/17 / 6/17`.

## 3. Task-by-Task Observations & Audit Notes

### `projectlombok__lombok-3602` (`N→N / N→N / Y→Y`, `F2P: 1/2 / 1/2 / 2/2`) ⭐ Headline Cond C Win
- Cleanest end-to-end validation of the Ant/Lombok runner **and** push-vs-pull SootUp:
  - **Cond C** (`100%` recall, discovered 4 ASM `ClassWriter.<init>(ClassReader)` containers in 1 MCP call) **passed `TestSelfRepro_3602` on Attempt 1 (`retries = 0`, `6,526` repair tokens)** and resolved **`2/2` hidden F2P ✅**.
  - **Cond A** (`67%` recall) failed Attempt 1, revised (`r=1`), passed `TestSelfRepro_3602`, and lifted hidden F2P `0/2 → 1/2` (still missed `FixedClassWriter.java`).
  - **Cond B** (`33%` recall) failed Attempts 1–2, revised (`r=2`), passed `TestSelfRepro_3602`, and lifted hidden F2P `0/2 → 1/2` (still missed 2 files).
- Demonstrates simultaneously that (a) the frozen self-test loop genuinely improves incomplete patches, and (b) it **cannot recover missing Stage-1 files**.

### `projectlombok__lombok-3326` (`N→N / N→N / N→N`) — Post-Fix Runtime Quirk Disclosed
- On unpatched `base_commit`, `TestSelfRepro_3326` caught the real `NullPointerException` inside `JavacTaskImpl.handleExceptions` (`@UtilityClass` + generics).
- Once patched (`A` and `C`), the `NPE` disappeared, **but** the test hit `java.lang.NoClassDefFoundError: com/sun/tools/javac/file/BaseFileObject` (JDK module/classpath quirk when invoking `ToolProvider.getSystemJavaCompiler()` inside the Ant `JUnitCore` harness). Both A and C spent 2 retries (`st=False`), leaving `A` at `1/1 F2P, 3/4 P2P` (`False`), `C` at `0/1 F2P, 3/4 P2P` (`False`), and `B` hitting `Patch failed to apply cleanly` (`0/0`) after an ECJ compile error.

### `projectlombok__lombok-3422` (`Y→Y / Y→N / N→Y`) — Empty Diagnostics Quirk Disclosed
- On unpatched `base_commit`, `TestHelperDirectInMethod` caught the exact Lombok error: `@Helper is legal only on method-local classes.`.
- On patched code (`A` and `C`), `TestHelperDirectInMethod` still failed with **empty `Diagnostics:`** (`st=False`, `r=2`), yet **both `A` and `C` passed official SWE-bench (`1/1` F2P, `1/1` P2P)** — lifting **Cond C `N → Y`**! Cond B hit a compile error + `Patch failed to apply cleanly` (`0/0`) after retries.

## 4. Key Takeaway
Annotation-processor repositories like Lombok are **by far the hardest target for automated reproduction-test synthesis** (`3/17` audited-valid, with `2/3` showing subtle `javac`/module runtime quirks on patched code!). This is an important empirical limitation to report transparently in the thesis rather than hiding behind aggregate numbers.
