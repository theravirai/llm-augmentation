# `google/gson` — Zero-Oracle Self-Test Analysis & Notes (`v2.0`, `9/9` Valid)

> **Companion table:** [`google_gson_combined_condition_comparison.md`](google_gson_combined_condition_comparison.md) · **Full protocol & audit:** [`docs/13`](../../../docs/13_zero_oracle_self_test_verification_and_audit.md) · **`v1.0` baseline:** [`../../comparisons/google__gson/`](../../comparisons/google__gson/).

## 1. Repository Coverage (`9 / 9` Audited-Valid — 100%)
`google/gson` is the only repository where **every single task** yielded a genuine, audited-valid shared regression test (`1014`, `1093`, `1100`, `2024`, `2061`, `2134`, `2158`, `2311`, `2479` — `5` `assertion`, `3` `exception`, `1` Google Truth assertion tagged `exception`).

## 2. Summary (`N = 9`)
- **`v1.0` `Pass@1` (no self-test):** `A: 5/9 (55.6%)` · **`B: 6/9 (66.7%)`** · `C: 5/9 (55.6%)`.
- **`v2.0` `Pass@1 + Self-Test`:** **`A: 6/9 (66.7%)` · `B: 6/9 (66.7%)` · `C: 6/9 (66.7%)`** (`F2P: A 15/19, B 16/19, C 15/19`).
- **Frozen self-test passed on patch:** `A: 8/9`, **`B: 9/9`**, `C: 8/9` (`avg_r`: `A: 0.11`, `B: 0.11`, `C: 0.11`).

## 3. Notable Findings & Per-Task Notes
- **Easy / clean single-file & `2061` (`1014`, `1093`, `2024`, `2061`, `2134`):** All 3 conditions passed their frozen self-test on **Attempt 1 (`retries = 0`)** and resolved `100%` of hidden F2P & P2P tests!
  - On **`2061`**, refreshing Pilot 1's flawed `EOFException` draft (`new StringReader("")`) eliminated the spurious `catch (EOFException)` workarounds and produced a clean `3/3` Attempt-1 pass using the textbook `token != JsonToken.END_DOCUMENT` fix.
  - On **`2024` & `2479`**, correcting the pre-exact-package-fallback path (`extras/.../interceptors/` → `gson/src/test/java/com/google/gson/`, `module=gson`) removed the stale `.m2` jar bug and lifted `2024` to `3/3` Attempt-1 pass (`2024` had falsely failed all 3 and broken Cond C's compile before this fix).
- **`google__gson-2158` (`N→N / Y→Y / N→N`, `F2P: 4/6 / 6/6 / 4/6`) — Headline Multi-File SootUp Proof Point:**
  - All 3 conditions passed `TestSelfRepro_2158` (`new Gson().toJson(1.5, byte.class)` → `"1"`) on **Attempt 1 (`retries = 0`)**.
  - Yet only **Cond B** (which localized both `TypeAdapters.java` **and** `Gson.java`) passed all `6/6` hidden F2P + `4/4` P2P tests! A and C missed `Gson.java` and failed `2/6` hidden tests — proving that a valid single self-test **cannot substitute for multi-file fault localization**.
- **`google__gson-2311` (`N→Y / N→N / N→Y`) — Baseline Smoke Test Value:**
  - **A** and **C** hit `baseline_test_passed=False` (`JsonPrimitiveTest.testEqualsIntegerAndBigInteger`), revised their patch during Stage-2 compile/baseline retries, and passed single-shot SWE-bench (`1/1` F2P, `2/2` P2P) without even needing the self-test!
  - **B** passed existing baseline tests and `TestSelfRepro_2311` (two `BigInteger`s with equal `longValue()`) on Attempt 1, yet missed the mixed `Integer`/`BigInteger` hidden case (`0/1` F2P).
- **`google__gson-1100` (`N→N / N→N / N→N`, `F2P 0/1`, `P2P 0/2`):** All 3 failed Attempt 1, revised (`r=1`), and passed `TestSelfRepro_1100` (null `Date` field), yet failed the hidden test (under-specification).
- **`google__gson-2479` (`N→N / N→N / N→N`, `F2P 0/2`, `P2P 0/1`):** All 3 passed `TestSelfRepro_2479` (`IllegalArgumentException` on `Object` / `JsonElement`) on Attempt 1 (`r=0`), yet scored `0/2` hidden F2P solely because the official test asserts the unstated exact message `"Cannot override built-in adapter for " + type`.
