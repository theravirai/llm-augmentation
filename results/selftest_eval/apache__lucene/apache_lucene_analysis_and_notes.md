# `apache/lucene` — Zero-Oracle Self-Test Analysis & Notes (`v2.0`, `5/9` Valid)

> **Companion table:** [`apache_lucene_combined_condition_comparison.md`](apache_lucene_combined_condition_comparison.md) · **Full protocol & audit:** [`docs/13`](../../../docs/13_zero_oracle_self_test_verification_and_audit.md) · **`v1.0` baseline:** [`../../comparisons/apache__lucene/`](../../comparisons/apache__lucene/).

## 1. Repository Coverage (`5 / 9` Audited-Valid)
- **Evaluated with shared frozen self-test (`5`):** `11760`, `12196`, `13170`, `13301`, `13494` (`3` `assertion`, `2` `exception`).
- **Retained at zero-oracle `v1.0` `Pass@1` (`4`, all `compile_error`):**
  - `12022` (no JSON metadata / ```` ```java ```` block in response), `12212` (empty ```` ```java ```` block), `12626` (no JSON metadata / ```` ```java ```` block), `13704` (missing `RandomIndexWriter` import).

## 2. Summary (`N = 5` Valid Subset; `N = 9` Combined)
- **Valid subset (`N = 5`):** `v1.0` `Pass@1` `A: 3/5 / B: 3/5 / C: 3/5` → `v2.0` `Pass@1 + Self-Test` `A: 1/5 / B: 2/5 / C: 2/5`.
- **Self-test passed on patch:** `A: 4/5`, **`B: 5/5`**, `C: 4/5` (avg impl retries: `A: 1.40`, **`B: 1.00`**, `C: 1.40`).
- **Combined repo (`N = 9`, 5 `v2.0` + 4 `v1.0`):** `v1.0` `5/9 / 5/9 / 5/9` → `v2.0` `3/9 / 4/9 / 4/9`.

## 3. Task-by-Task Observations
- **`apache__lucene-11760` (`N→N / N→N / N→N`, `F2P 0/1`, `P2P 11/11`):**
  - Initial Pilot-1 draft (`SelfReproTest_11760`) exposed Lucene's `include '**/Test*.class'` filter; enforcing the `TestSelfRepro_` prefix fixed discovery cleanly.
  - All 3 failed Attempt 1, retried (`r=1`), and **passed** `TestSelfRepro_11760` (`docID() == -1` when unpositioned), yet still failed `0/1` hidden F2P (classic single-test under-specification: unpositioned `docID()` passed while another edge case in `NO_INTERVALS` remained buggy).
- **`apache__lucene-12196` (`Y→Y / Y→Y / Y→Y`, `F2P 1/1`, `P2P 11/11`):**
  - All 3 needed 1 retry (`r=1`), passed `TestSelfRepro_12196`, and passed single-shot hidden SWE-bench cleanly (`B` & `C` fastest at `~500s` repair vs `A`'s `638s`).
- **`apache__lucene-13170` (`Y→N / Y→Y / Y→Y`):**
  - **SootUp win under `v2.0`:** Both **B** and **C** passed `TestSelfRepro_13170` (`r=1`) and resolved `1/1` F2P + `8/8` P2P (`~10.5–11.0k` repair tokens). **A** regressed an existing baseline test (`baseline_test_passed=False`, `st=None`, `P2P 7/8`, `22.8k` tokens) before reaching the self-test.
- **`apache__lucene-13301` (`Y→N / Y→N / Y→N`, `F2P 0/1`, `P2P 0/0`) — Headline Contract-Ambiguity Finding:**
  - `TestSelfRepro_13301` asserted `assertEquals(new XYPoint(-0.0f, 1.0f), new XYPoint(0.0f, 1.0f))` (`-0.0f == +0.0f`, fixing `hashCode` to match), whereas Lucene's actual gold patch used `Float.compare` (`-0.0f != +0.0f`)!
  - Because the issue statement did not specify which of the two valid `equals/hashCode` contracts developers chose, A (`st=Y, r=2`) and B (`st=Y, r=1`) satisfied the blind self-test and **flipped `Y → N`** against the hidden test; C stayed `st=N, r=2` and also scored `0/1`.
- **`apache__lucene-13494` (`N→N / N→N / N→N`, `F2P 0/1`, `P2P 8/8`):**
  - All 3 passed `TestSelfRepro_13494` (`B` in `1` retry, `A`/`C` in `2` retries) without breaking any `8/8` P2P test, yet still missed the hidden F2P case (under-specification).

## 4. Key Takeaways
1. **Gradle/Rosetta hardening worked:** `TestSelfRepro_` prefix + `--no-watch-fs` completely eliminated the Pilot-1 `No tests found` and `Couldn't poll for events, error = 4` crashes.
2. **Biggest empirical caution for reviewer-approved TDD:** `lucene-13301` proves an underspecified issue lets a *genuinely valid* zero-oracle test flip **all 3 conditions from Pass to Fail** by enforcing the opposite valid design choice.
3. **Runtime note:** Emulated `linux/amd64` Gradle runs are the dominant wall-clock bottleneck (~`10–19 min` per condition run).
