# 13. Zero-Oracle Self-Generated Regression Tests: Design, Runner Fixes, False Positives & 43-Task Audit

This document provides an evidence-backed record of the transition from `Verified@3` (Stage-3 hidden feedback retries) to **reviewer-approved, zero-oracle shared self-generated regression tests** (`Plan 03`, [`.agents/plans/03_zero_oracle_self_test_verification_plan.md`](../.agents/plans/03_zero_oracle_self_test_verification_plan.md)). Every failure mode, fallback mechanism, false positive, and final count below is backed directly by logs and cached artifacts under [`datasets/self_tests/`](../datasets/self_tests/) and [`results/selftest_eval/`](../results/selftest_eval/).

---

## 1. Why This Pipeline Was Introduced (Compliance Audit of `v1.0`)

On `v1.0-thesis-43tasks-aligned` (`1c454a6`, 43/43 tasks, 129/129 runs, aligned prompts):

- **Compliant:** Stage-1 Fault Localization (`A/B/C`) and Stage-2 Attempt 1 **`Pass@1` (`initial_swebench_resolved`)** — zero access to `test_patch`, `FAIL_TO_PASS`, or `PASS_TO_PASS`. (`A: 21/43 = 48.8%`, **`B: 23/43 = 53.5%`**, `C: 21/43 = 48.8%`; multi-file `N=16`: `A: 5/16`, **`B: 7/16`**, `C: 6/16`.)
- **Non-compliant (`Verified@3`):** Even with `verification_feedback_mode = "sanitized"` stripping `expected:` / `but was:` literals, **64/129 runs** (`A: 22`, `B: 20`, `C: 22`) re-invoked the hidden SWE-bench harness and leaked failing test names/diagnostics back into Stage-2 retries, flipping **`A: +7`, `B: +3`, `C: +6`** from `False → True` and inverting Condition B's `Pass@1` lead (`28/43` A vs `26/43` B):
  - `apache__druid-14136` (Cond A): leaked `testOverlapSecondContainsFirstZeroLengthInterval` (×3).
  - `google__gson-1100` (Cond A): leaked `DefaultDateTypeAdapterTest#testNullValue`.
  - `projectlombok__lombok-3009` (Cond A): leaked `javac-FieldDefaultsOnRecord.java(lombok.transform.TestWithDelombok)`.
  - `projectlombok__lombok-3602` (Cond A, `67%` recall): leaked `testPostCompilerPreventNullAnalysis` and `testPostCompilerSneakyThrows`.

### Approved Replacement Flow
Per reviewer guidance, `config.yaml` now enforces `max_verification_retries: 0` (single-shot official hidden evaluation only). Instead, [`SelfTestGenerator`](../llm_augmentation/repair/self_test_generator.py) generates **one shared, frozen JUnit regression test per task** blind to both `test_patch` and Conditions `A/B/C`:

```text
problem_statement + base_commit public APIs (zero test_patch, zero F2P/P2P, blind to Cond A/B/C)
  → Generate ONE shared JUnit test per task (cached in datasets/self_tests/{repo}/{task}/)
  → Unpatched base_commit reproduction gate: MUST compile AND fail on the actual bug
  → Human audit gate (catches setup/inverted assertions before Phase 4b)
  → Stage 2: PatchSynthesizer runs compile + baseline tests + frozen self-test (≤ 2 impl retries)
  → Test file is deleted/excluded from model_patch (zero test files in submitted diff)
  → Stage 3: Single-shot official hidden SWE-bench evaluation (--swebench-retries 0)
```

Why **one shared frozen test per task** (rather than per-condition): holds the verification gate constant across `A`, `B`, and `C` so downstream resolution deltas reflect Stage-1 localization + Stage-2 repair rather than test-generation variance, cuts test-generation cost by 3×, and keeps human auditing tractable (43 files instead of 129).

---

## 2. Infrastructure Bugs, Fallbacks & Fixes (With Evidence)

During the initial 3-task pilot (`gson-2061`, `lucene-11760`, `lombok-3602`), Top-5 hard pilot (`gson-2158`, `druid-14136`, `lombok-3602`, `lombok-3486`, `lucene-13704`), and Phase 4a sweep (43 tasks), **eight concrete engineering defects** surfaced and were fixed in [`self_test_generator.py`](../llm_augmentation/repair/self_test_generator.py):

| # | Build System / Area | Observed Failure Evidence | Root Cause | Fix Applied |
| :--- | :--- | :--- | :--- | :--- |
| **1** | **Gradle / Lucene** | `Results: SUCCESS (0 tests, 0 passed, 0 failed, 0 skipped)` → `No tests found for the given filters?` (`apache__lucene-11760`, Pilot 1) | `gradle/testing/defaults-tests.gradle:172` enforces `include '**/Test*.class'`; `SelfReproTest_11760` did not start with `Test`. | Enforced leading `Test` prefix (`TestSelfRepro_<id>`) in prompt **and** `_parse_and_validate_spec`, collision-checking both original and prefixed paths. |
| **2** | **Gradle / Rosetta** | `Error while receiving file changes / net.rubygrapefruit.platform.NativeException: Couldn't poll for events, error = 4` (`apache__lucene-13704`) | Gradle's native file-system watcher crashes (`EINTR`) under Docker Desktop `linux/amd64` emulation. | Added `--no-watch-fs` to all `./gradlew` self-test commands. Verified live: `lucene-13704` compiled and executed `tests_run=1` with zero watcher crash. |
| **3** | **Ant / Lombok** | `NoClassDefFoundError: org/lombokweb/asm/ClassVisitor` inside `com.sun.tools.javac.jvm.ClassWriter.writeClass` (`projectlombok__lombok-3602`, Pilot 1) | Putting `build/lombok-main` on `javac -cp` caused JDK 11 `javac` to auto-load Lombok as an annotation processor while compiling the test class itself. | Added `-proc:none` to the Ant `javac` command. Verified live: compiled + ran `JUnitCore` in `2.1s`, producing genuine `AssertionError: constant pool still has sneakyThrow`. |
| **4** | **Maven offline fallback** | `Missing: org.apache.maven.surefire:surefire-junit4:jar:3.0.0-M7` (`gson-2158`) and `surefire-junit47:jar:3.0.0-M7` (`druid-14136`) | Offline-to-online retry regex omitted `"Missing:"` / `"required artifact is missing"` (unlike `patch_synthesizer.py`). | Restored `Missing:\|required artifact is missing\|org\.apache\.maven\.surefire` in both `compile` and `run` fallback checks. Both tasks immediately downloaded providers and passed. |
| **5** | **Maven strict plugins** | Druid/Gson Checkstyle, SpotBugs, PMD, and RAT fail on temporary test files lacking ASF license headers. | Production-style checks ran on the temporary self-test itself. | Added `-Dcheckstyle.skip=true -Dspotless.check.skip=true -Dforbiddenapis.skip=true -Drat.skip=true -Denforcer.skip=true -Dlicense.skipCheckLicense=true -Dspotbugs.skip=true -Dpmd.skip=true -Danimal.sniffer.skip=true` **strictly** during temporary self-test runs (production patch checks retain full Checkstyle/compile strictness). |
| **6** | **JSON escaping** | `Invalid self-test JSON/spec: No JSON object containing test_code found` (`lombok-3602`, `lombok-3486`) | Forcing multi-line Java source into an escaped JSON string field caused `gpt-oss-120b` to emit invalid JSON. | Switched output format to a tiny metadata ```` ```json ```` block + raw unescaped ```` ```java ```` block (keeping backward compatibility for `test_code` inside JSON), plus `strict=False`. |
| **7** | **Compiler context trimming** | `TestSelfRepro_13704.java:40: error: cannot find symbol` without showing `DirectoryReader` (`apache__lucene-13704`) | `_extract_concise_lines` dropped `symbol:` and `location:` lines below `javac` errors, so Attempt 2 could not tell which import was missing. | Kept 5 lines of context below every `.java:<line>: error:` / ECJ header, matching `symbol:` and `location:`. Attempt 2 added `import org.apache.lucene.index.DirectoryReader;` immediately. |
| **8** | **Path fallback (sub-package & fixture leak)** | When the LLM omitted `test_rel_path`: `gson-1100` & `gson-2311` landed in `extras/src/test/java/com/google/gson/interceptors/`; `lucene-12626` in `lucene/memory/`; `lucene-13704` in `lucene/highlighter/`; `javaparser-4561` in `src/test/test_sourcecode/...` fixture dir. | Original fallback used substring matching (`f"/{pkg_dir}/" in f"/{rel}"`), matching sub-packages and fixture trees instead of the exact package directory. | Replaced with exact `rel_parent == pkg_dir or rel_parent.endswith(f"/{pkg_dir}")`, skipping `test_sourcecode`/`resource`/`fixtures` dirs and preferring `src/test/java` + `core/` over `extras/`. Retrying those tasks recovered **`gson-1100`, `gson-2311`, and `javaparser-4561`** on **Attempt 1**. |

### Additional Automated Guards & Known Classifier Note
- **`.lstrip("./")` traversal fix:** Fixed `../escape/SelfReproTest.java` becoming `escape/SelfReproTest.java` before the `..` check (caught by `test_parse_and_validate_spec_blocks_unsafe_and_colliding_paths`).
- **`setup_exception` guard:** Rejects unexpected exceptions on unpatched `base_commit` when the issue does not mention that exception (and always rejects unintended `EOFException`, `NoSuchMethodError`, `NoClassDefFoundError`, `ClassCastException`, `FileNotFoundException` unless named in the issue).
- **`_is_env_setup_assertion` guard:** Rejects false-positive assertions matching `(jar|classpath|resource|fixture|file|binary|executable|tool) not found`, `not found on classpath`, or `lombok.jar not/missing`.
- **Minor classifier caveat (`google__gson-2311`):** Google Truth formats assertion failures as `expected not to be : ...` / `but was: ...`, which did not match `_classify_failure_kind`'s `expected:<|expected:` regex, so `base_failure_kind` recorded `"exception"` even though `gson-2311` **is** a genuine assertion failure (`Tests run: 1, Failures: 1, Errors: 0`).

---

## 3. Why False Positives Happened (Full Catalog of Caught Cases)

A naive automated gate (`compiled=True AND failed=True`) accepted **27/43** raw tests across Phase 4a + Option A — **but manual auditing caught 10 false positives in total** (2 during the pilots + 8 during the Phase 4a audit, with `rxjava-7597` later turning into `compile_error` on retry). Every case falls into one of five distinct failure modes:

### Category A: Unintended Setup Exception (Pilot 1 — fixed by `setup_exception` guard)
- **`google__gson-2061` (Pilot 1 draft, later regenerated cleanly):**
  - *Test:* `new JsonReader(new StringReader("")); assertFalse(reader.hasNext());`
  - *Failure:* `java.io.EOFException: End of input at line 1 column 1 path $`
  - *Impact observed live:* Coerced Conditions B and C into adding spurious `try { p = doPeek(); } catch (EOFException)` workarounds while Condition A kept the cleaner textbook fix (`token != END_DOCUMENT`) and failed the flawed self-test!
  - *Outcome after guard:* Regenerated cleanly on Attempt 1 with `junit.framework.AssertionFailedError` (valid JSON consumed before `END_DOCUMENT`).

### Category B: Environment / Classpath Assumption Failure
- **`projectlombok__lombok-3486` (Top-5 Pilot draft, later returned `passed` on Phase 4a retry):**
  - *Test:* Searched `java.class.path` for an entry ending in `lombok.jar`, then ran `assertNotNull("Lombok jar not found on classpath", lombokJar);`.
  - *Failure:* `java.lang.AssertionError: Lombok jar not found on classpath` (our Ant container classpath mounts `build/lombok-main`, not a packaged `lombok.jar`).
  - *Fix:* Added Ant/Lombok `build/` guidance to `SYSTEM_PROMPT` + `_is_env_setup_assertion` automated guard.
- **`projectlombok__lombok-3009` (`audit_rejected`):**
  - *Failure:* `java.lang.IllegalAccessError: class lombok.javac.Javac$JCNoType (in unnamed module) cannot access class com.sun.tools.javac.code.Type (in module jdk.compiler)`.
  - *Why invalid:* Missing `--add-opens` when invoking Lombok javac internals directly on JDK 11; never reached `@FieldDefaults` on records.
- **`projectlombok__lombok-3571` (`audit_rejected`):**
  - *Failure:* `error: Annotation processor 'lombok.launch.AnnotationProcessor$AnnotationProcessor' not found`.
  - *Why invalid:* Hallucinated non-existent AP class name inside the test harness call.

### Category C: Buggy Test Harness / Invalid Java Syntax in Test Snippet
- **`projectlombok__lombok-3052` (`audit_rejected`):**
  - *Failure:* `org.junit.ComparisonFailure: Difference in MyTest.java on line 1 expected:<[import lombok.Builder;]> but was:<[public class MyTest {]>`.
  - *Why invalid:* `DirectoryRunner` called `getBeforeDirectory()` and `getAfterDirectory()` separately (creating two distinct temp dirs) and set `expectChanges()=false`, comparing un-delomboked `import lombok.Builder;` against delomboked output — guaranteed to fail even on a fixed Lombok!
- **`projectlombok__lombok-3594` (`audit_rejected`):**
  - *Failure:* `incompatible types: testbug.ValidDouble cannot be converted to java.lang.annotation.Annotation`.
  - *Why invalid:* Test source wrote `interface ValidDouble` instead of `@interface ValidDouble`.
- **`projectlombok__lombok-3697` (`audit_rejected`):**
  - *Failure:* `ERROR: class AbstractGenericsClass is public, should be declared in a file named AbstractGenericsClass.java`.
  - *Why invalid:* Put multiple `public` classes inside one differently named file string.

### Category D: Annotation Processor Disabled in Test Setup
- **`projectlombok__lombok-3371` (`audit_rejected`):**
  - *Failure:* `java.lang.AssertionError: expected java.lang.NullPointerException to be thrown, but nothing was thrown` on `new NamedByteArray(null, new byte[0])`.
  - *Why invalid:* Compiled the test class with `javac -proc:none`, so Lombok's `@NonNull` processor never ran even on the `String name` control field!

### Category E: Inverted Assertion (Asserting the Bug Instead of the Fix)
- **`projectlombok__lombok-3312` (`audit_rejected`):**
  - *Test:* `assertFalse("Compilation should fail due to erroneous ExtensionMethod transformation", success);` — omitted `-classpath` and explicitly asserted compilation **fails**, inverting the required TDD contract.
- **`reactivex__rxjava-7597` (Phase 4a initial draft, retried in Option A → `compile_error`):**
  - *Failure:* `java.lang.AssertionError: Expected NullPointerException due to inner queue being null`.
  - *Why invalid:* Asserted that an NPE **must** be thrown (targeting the bug rather than verifying the fix!).

---

## 4. Final 43-Task Audited Self-Test Inventory (After Phase 4a + Option A)

Total tokens across final 43 cached `self_test.meta.json` files: **`5,504,391`** (shared across `A`, `B`, `C`, paid once per task).

### 4.1 Summary by Repository

| Repository | Total Tasks | Raw Automated `valid=True` | **Audited Gold (`valid=True`)** | Remaining Non-Valid Breakdown |
| :--- | :---: | :---: | :---: | :--- |
| **`google/gson`** | 9 | 9/9 (100.0%) | **9/9 (100.0%)** | — |
| **`apache/lucene`** | 9 | 5/9 (55.6%) | **5/9 (55.6%)** | 4 `compile_error` (`12022`, `12212`, `12626`, `13704`) |
| **`javaparser/javaparser`** | 2 | 1/2 (50.0%) | **1/2 (50.0%)** | 1 `compile_error` (`4538`) |
| **`apache/druid`** | 5 | 1/5 (20.0%) | **1/5 (20.0%)** | 4 `compile_error` (`13704`, `14092`, `15402`, `16875`) |
| **`projectlombok/lombok`** | 17 | 10/17 (58.8%) | **3/17 (17.6%)** | 7 `audit_rejected`, 5 `compile_error`, 2 `passed` |
| **`reactivex/rxjava`** | 1 | 0/1 (0.0%)\* | **0/1 (0.0%)** | 1 `compile_error` (`7597` retry hit `to.errors()`) |
| **Total** | **43** | **26/43 (60.5%)** | **19/43 (44.2%)** | **15 `compile_error`, 7 `audit_rejected`, 2 `passed`** |

*\*Prior to the Option A retry, `rxjava-7597` was 1/1 raw (`audit_rejected` inverted assertion); Option A regenerated it as `compile_error` (`to.errors()` missing on `TestObserver`).*

### 4.2 All 19 Audited Gold (`valid=True`) Shared Tests

| Task ID | Att | Failure Kind | Unpatched `base_commit` Failure Evidence | Phase 4b Status |
| :--- | :---: | :---: | :--- | :--- |
| `apache__druid-14136` | 1 | `assertion` | `AssertionError: Lookup with zero-length interval should return an empty list` | Done (pilot) |
| `apache__lucene-11760` | 1 | `assertion` | `AssertionError: docID should be -1 before iteration expected:<-1> but was:<2147483647>` | Pending |
| `apache__lucene-12196` | 2 | `assertion` | `AssertionError: Query should contain slop ~1: (field1:"hello world")^1.5` | Pending |
| `apache__lucene-13170` | 2 | `exception` | `ArrayIndexOutOfBoundsException: Index 2 out of bounds for length 2` (`testPrecedingReturnsStartOfFirstSentence`) | Pending |
| `apache__lucene-13301` | 2 | `assertion` | `AssertionError: expected:<-1082130432> but was:<1065353216>` (`testMinusZeroEqualsAndHashCode`) | Pending |
| `apache__lucene-13494` | 2 | `exception` | `NullPointerException: Cannot read the array length because "this.denseCounts" is null` | Pending |
| `google__gson-1014` | 1 | `exception` | `ArrayIndexOutOfBoundsException: Index -1 out of bounds for length 32` (`testSkipValueTopLevelObject`) | Pending |
| `google__gson-1093` | 1 | `exception` | `IllegalArgumentException: Numeric values must be finite, but was NaN` (`testLenientNonFiniteDoubleViaPrimitive`) | Pending |
| `google__gson-1100` | 1 | `exception` | `NullPointerException` (`testDateSerializationWithNullField` with `setDateFormat("yyyy-MM-dd")`) | Pending |
| `google__gson-2024` | 1 | `assertion` | `AssertionError: FieldNamingPolicy.UPPER_CASE_WITH_UNDERSCORES should exist` | Pending |
| `google__gson-2061` | 1 | `assertion` | `junit.framework.AssertionFailedError` (`testHasNextAtEndDocument`) | Pending *(rerun w/ new test)* |
| `google__gson-2134` | 1 | `assertion` | `AssertionError: expected java.text.ParseException to be thrown, but nothing was thrown` | Pending |
| `google__gson-2158` | 2 | `assertion` | `org.junit.ComparisonFailure: expected:<1[]> but was:<1[.5]>` | Done (pilot) |
| `google__gson-2311` | 1 | `exception`\* | Truth assertion: `expected not to be: 808933803388026932016705674 / but was: 23648748948963264236478263434` | Pending |
| `google__gson-2479` | 2 | `assertion` | `AssertionError: expected java.lang.IllegalArgumentException to be thrown, but nothing was thrown` | Pending |
| `javaparser__javaparser-4561` | 1 | `exception` | `UnsolvedSymbolException` wrapping `UnsupportedOperationException: TextBlockLiteralExpr` | Pending |
| `projectlombok__lombok-3326` | 2 | `assertion` | `NullPointerException` at `JavacTaskImpl.handleExceptions` during `@UtilityClass` + generics compilation | Pending |
| `projectlombok__lombok-3422` | 2 | `assertion` | `error: @Helper is legal only on method-local classes.` (real Lombok AP diagnostic) | Pending |
| `projectlombok__lombok-3602` | 2 | `assertion` | `AssertionError: After post compilation, lombok.Lombok.sneakyThrow should have been removed from the constant pool` | Done (pilot) |

*\*Google Truth failure message; semantically an assertion failure.*

### 4.3 Verified Pilot Outcomes (Zero-Oracle, Single-Shot Official Hidden Eval)
Recorded in [`results/selftest_eval/`](../results/selftest_eval/) (commit `f669eed`):
- **`google__gson-2158` (Maven `mvnd`, 2 files, 6 F2P / 4 P2P):** `TestSelfRepro_2158` passed on all 3 patched conditions; official single-shot SWE-bench: **Cond B `✅ 6/6 F2P, 4/4 P2P`** vs Cond A `❌ 4/6` and Cond C `❌ 4/6`.
- **`projectlombok__lombok-3602` (Ant bytecode, 3 files, 2 F2P):** With frozen `TestSelfRepro_3602`, Cond A (`67%` recall) improved from `0/2 → 1/2` (`retries=1`), Cond B (`33%` recall) improved from `0/2 → 1/2` (`retries=2`), and **Cond C (`100%` recall, 1 MCP call) passed on Attempt 1 (`retries=0`) for `✅ 2/2 F2P`**.
- **`apache__druid-14136` (Maven multi-module, 3 files, 3 F2P / 2 P2P):** Cond A passed compile on Attempt 1, failed `TestSelfRepro_14136` (`retries=1`), then Attempt 2 broke Druid Checkstyle (`Indentation`); Cond B/C hit `cannot find symbol` / `LeftCurly` before reaching the self-test. All 3 stayed `0/3`.

---

## 5. Key Scientific & Methodological Takeaways for the Thesis

1. **Automated `fail-on-base` is necessary but NOT sufficient:** Across 43 real-world Java defects, 10 candidate tests that compiled and failed on `base_commit` failed for the *wrong* reason (setup `EOFException`, missing `lombok.jar`, JDK `--add-opens`, `DirectoryRunner` misuse, `-proc:none`, syntax typos, or inverted assertions). Auditing is indispensable — and **one shared frozen test per task** makes auditing realistic (43 files vs 129).
2. **Self-test generation difficulty reflects repository harness complexity:** Library APIs with standard JUnit/Truth tests (`google/gson`: **9/9**) and self-contained Lucene tests (`apache/lucene`: **5/9**) work well. Annotation-processor / compiler-plugin repositories (`projectlombok/lombok`: **3/17**) and heavy DI/multi-module systems (`apache/druid`: **1/5**) often resist zero-oracle reproduction test generation within 2 attempts because tests must bootstrap `javac`/AP/Guice harnesses accurately.
3. **Self-tests do not substitute for fault localization:** On both `gson-2158` and `lombok-3602`, under-localized conditions (`A/C` on `2158`; `A/B` on `3602`) **passed** the shared frozen self-test yet still **failed** the official hidden multi-file test suite (`4/6` and `1/2`), whereas the fully localized SootUp condition (`B` on `2158`, `C` on `3602`) passed **all** hidden tests (`6/6` and `2/2`).
4. **Honest Phase 4b scope:** Re-run Stage 2 + single-shot Stage 3 (`--swebench-retries 0`) on the **16 remaining audited-valid tasks** (`gson-2158`, `druid-14136`, and `lombok-3602` are already complete), and transparently retain zero-oracle `v1.0` `Pass@1` for the 24 non-valid tasks (since no valid self-test exists, Stage 2 is identical to `v1.0` Attempt 1).
