# SWE-bench Docker Performance, Deviations & Smoke-Test Case Studies

This document records **how SWE-bench Docker behaves across the 4 Java build systems**, **every deliberate difference from official `swebench.harness`**, **why `PASS_TO_PASS` behaves differently on Lombok vs. Maven/Gradle**, and **verified smoke-test findings** (including `projectlombok__lombok-3052`, `projectlombok__lombok-3486`, `projectlombok__lombok-2792`, and `google__gson-2061`).

---

## 1. What We Do Differently vs. Official `swebench.harness`

Official `swebench.harness.run_evaluation` is **strictly a grader** — it does **not** provide agent tools. All agent tooling comes from our framework (mirroring SWE-agent's read/search subset).

| Area | Official `swebench.harness` | Our Thesis Framework | Why / Thesis Impact |
| :--- | :--- | :--- | :--- |
| **Agent tools** | None (grader only) | 4 shared read-only `SOURCE_TOOLS` (A/B/C) + 5 `SOOTUP_TOOLS` (C only) | Gives all conditions identical SWE-agent-style read/search tools; isolates SootUp as the experimental variable. |
| **Pass@1 vs. Verified@K** | Single submitted patch (`Pass@1`) | Tracks **both** `initial_swebench_resolved` (`Pass@1`) and `swebench_resolved` (`Verified@3`) | `Pass@1` is directly comparable to official SWE-bench; `Verified@K` measures recovery under bounded sanitized feedback. |
| **Stage-2 pre-filter** | None | `llm_aug.compile.*` Docker container runs compile + Checkstyle + baseline smoke test before Stage 3 | Catches syntax, missing-symbol, Checkstyle, and obvious regression errors before expensive SWE-bench grading. |
| **Stage-3 feedback** | Not applicable | `sanitized` mode slices strictly between `>>>>> Start Test Output` and `>>>>> End Test Output`, strips assertion literals (`expected:`/`but was:`) and Maven boilerplate, keeps compile/Checkstyle errors | Prevents leaking `test_patch` or exact expected outputs while allowing recovery from real build/style errors. |
| **Offline Surefire tolerance** | Fails test run | `PatchSynthesizer._has_new_baseline_regressions` treats identical `SurefireBooterForkException` / `ClassNotFoundException: org.apache.maven.surefire.*` crashes on patched & unpatched `base_commit` as runner unavailability (not patch failures) | Fixed fake `Compile Pass: No` / 9 wasted retries seen on `google__gson-2061`. |
| **Apple Silicon & RAM** | Assumes x86_64 host | `SootUp` runs native `eclipse-temurin:17-jdk` (`arm64` on Mac); SWE-bench runs `linux/amd64` (Rosetta); `max_workers` clamped to `1` when Docker RAM `< 16 GiB` | Prevents OOM kills while keeping official task environments reproducible. |
| **Python venv** | Runs directly in harness venv | Pass `--swebench-python /Volumes/BrainStorm/Github/SootUp-Store/swebench-thesis/venv/bin/python` | Avoids coupling project Python env with `swebench` dependencies. |

---

## 2. How SWE-bench Docker Performed by Build System

| Build System | Example Repo | Typical Full A/B/C Wall Time | Stage-2 Baseline Check | Notes |
| :--- | :--- | :--- | :--- | :--- |
| **Maven (single-module)** | `google/gson` | ~11 min | `mvn test-compile` + baseline tests (`SurefireBooterForkException` fallback) | Fast once cached; `gson-2061` dropped from `23m 17s` → `11m 0s` after the `JUnit4Provider` fix. |
| **Maven (multi-module)** | `apache/druid` | ~15–25 min | Module-scoped `-pl` `test-compile` + Checkstyle + baseline tests | Checkstyle errors (`[ParenPad]`, `[ImportOrder]`) must survive `sanitized` feedback. |
| **Gradle** | `apache/lucene` | ~65 min (`1h 4m 41s` on `11760`) | `:<subproject>:test --offline --tests *<Class>*` (online fallback + unpatched diff) | Each SWE-bench grading attempt took ~`318–367s` inside Docker; run Lucene tasks last in batches. |
| **Ant / ECJ** | `projectlombok/lombok` | ~16–28 min (first cache build adds ~6–8 min) | `ant compile` only (`tests.ant.xml` lacks per-test filtering) | Executes ~300–328 transform tests per grading round in a single JUnit suite. |

---

## 3. Why `PASS_TO_PASS` Runs After `FAIL_TO_PASS` Fails on Lombok (vs. `0/N` on Maven/Gradle)

A recurring question when inspecting `*_condition_comparison.md` and `*_report.md`:

> *"Why do `apache__druid-14136` and `google__gson-2061` show `PASS_TO_PASS: 0/2` or `0/4` when `F2P` fails, while `projectlombok__lombok-2792` shows `FAIL_TO_PASS: 0/1` **and** `PASS_TO_PASS: 300/300`?"*

This comes strictly from **each repository's native test command inside its official SWE-bench Docker image** — not from our evaluator:

| Repository / Runner | Test Execution Pattern | What Happens When 1 F2P Test Fails | Official SWE-bench Verdict |
| :--- | :--- | :--- | :--- |
| **Maven / Gradle** (`gson`, `druid`, `lucene`) | Commands chained with `&&` or aborted on first failing test invocation | Subsequent P2P tests never run (or are omitted from parsed summary) → `P2P` displays `0/N` | `resolved = False` (F2P failed) |
| **Ant / JUnit** (`lombok`) | Single `lombok.transform.TestWithDelombok` JUnit run executes all ~301–330 `javac-*.java` transform tests without fail-fast | Failing `javac-ValInLambda.java` is recorded as `F2P 0/1`, while the remaining 300 tests finish and pass → `P2P 300/300` | `resolved = False` (F2P failed) |
| **Stage-2 Compile Failure** (e.g. `lombok-2792` B v1, `lombok-3486` B v1–v3) | Patch fails ECJ/javac compilation before tests can start | No tests execute → `F2P 0/0`, `P2P 0/0` (note: `swebench.harness` sets `patch_successfully_applied = False`, which displays `'Patch failed to apply cleanly'`) | `resolved = False` |

> [!NOTE]
> Under SWE-bench's official grading rule (`resolved = (all F2P pass) AND (all P2P pass)`), **having `P2P 300/300` with `F2P 0/1` is still strictly `Unresolved (❌ No)`**. Showing `300/300` simply tells you the candidate patch did not introduce regressions in the other 300 transform tests.

---

## 4. Verified Smoke-Test Summary (Current `results/comparisons/`)

All 8 smoke tests currently stored in `results/comparisons/` (post-SootUp `4.0.0`, `max_tool_iterations = 30`, `token_budget = 300000`, `verification_feedback_mode = "sanitized"`):

| Task (Build) | B Facts Schema | Cond A (R / P / P@1 / Fin) | Cond B (R / P / P@1 / Fin) | Cond C (R / P / MCP / P@1 / Fin) |
| :--- | :--- | :--- | :--- | :--- |
| `google__gson-2158` (Maven) | pre-v4 | 50% / 100% / No / No (`4/6` F2P) | **100%** / 100% / **Yes / Yes** (`6/6`) | **100%** / 100% / 5 / **Yes / Yes** (`6/6`) |
| `google__gson-2061` (Maven) | pre-v4 | 50% / 100% / No / No (`1/2` F2P) | **100%** / 100% / **Yes / Yes** (`2/2`) | **100%** / 100% / 2 / **Yes / Yes** (`2/2`) |
| `apache__druid-14136` (Maven multi) | pre-v4 | 33% / 100% / No / No (`0/3` F2P) | 33% / 100% / No / **Yes** (`3/3`) | 33% / 100% / 3 / No / No (`1/3`) |
| `apache__lucene-11760` (Gradle) | pre-v4 | **100%** / 100% / No / **Yes** (`1/1`) | **100%** / 100% / No / **Yes** (`1/1`) | **100%** / 100% / 8 / No / **Yes** (`1/1`) |
| `projectlombok__lombok-2792` (Ant) | pre-v4 | **100%** / 100% / No / No (`0/1`, P2P `300/300`) | **100%** / 100% / No / No (`0/1`, P2P `300/300`) | **100%** / 100% / 6 / No / No (`0/1`, P2P `300/300`) |
| `projectlombok__lombok-3052` (Ant) | **v4*** | 50% / 100% / No / No (`0/2`, P2P `302/302`) | 50% / 100% / No / No (`0/2`, P2P `299/302`) | **100% / 100%** / 4 / No / No (`0/2`, P2P `299/302`) |
| `projectlombok__lombok-3486` (Ant) | **v4*** | 25% / 100% / **Yes / Yes** (`1/1`, P2P `328/328`) | 25% / 100% / No / No (`0/0` compile fail) | 25% / 100% / 3 / **Yes / Yes** (`1/1`, P2P `328/328`) |
| `projectlombok__lombok-3571` (Ant) | pre-v4 | 0% / 0% / No / No (`0/2`, P2P `1/2`) | 25% / 100% / **Yes / Yes** (`2/2`, P2P `2/2`) | 0% / 0% / 3 / No / No (`0/2`, P2P `2/2`) |

*\*Note: `lombok-3052` and `lombok-3486` ran with the final fact extractor (renamed from `v8` → `v4` prior to freezing); earlier smoke tests used intermediate pre-freeze iterations. Re-run all 43 tasks uniformly with `--refresh-facts` once frozen for the final thesis table.*

---

## 5. Key Empirical Case Studies (For Thesis Analysis)

### 5.1 `projectlombok__lombok-3052` — Textbook Push (AOT) vs. Pull (On-Demand MCP)
This is the clearest example of **why Condition C can discover multi-file links that Condition B cannot extract ahead of time**:
- **Gold fix spans 2 files:** `HandleBuilder.java` and `HandleSuperBuilder.java` (both calling `HandleBuilder.generateDefaultProvider`).
- **Issue limitation:** The problem statement only describes `@Builder.Default` failing on Java 11 — it **never mentions `generateDefaultProvider` or `HandleSuperBuilder`**.
- **Condition B (final extractor, schema `v4`, `630 B`):** After fixing annotation-handler priority (`HandleBuilder` ranked `#1` and `#2`, removing `lombok.ToString` and `.java` noise), B still only reached **`50%` recall** (`HandleBuilder.java` only). Ahead-of-time extraction could not guess `generateDefaultProvider` from the issue alone, and B stopped without opening `HandleSuperBuilder.java` even though its own `search_source_code('generateDefaultProvider')` hit it.
- **Condition C (On-Demand MCP):** After `sootup_hierarchy('HandleBuilder')` returned `Subclasses: (None)` (triggering our dead-end hierarchy guidance), C immediately called **`sootup_find_invocations('HandleBuilder', 'generateDefaultProvider')`**, directly surfacing `HandleSuperBuilder.java`, and achieved **`100%` file recall, `100%` precision, Exact Match, Method Hit, `0.0` line distance, and `All Files + Fault Region: ✅ Yes`**. *(Stage 2 still failed `0/2` F2P because it dropped `typeParams` instead of rewriting `generateDefaultProvider(..., job)` with `JCReturn` — showing a clean separation between Stage-1 localization success and Stage-2 repair synthesis.)*

### 5.2 `projectlombok__lombok-3486` — `soootup_` Typo Fix & Stage-2 Failure Distinction
- **What actually happened in Condition B:** Condition B's final `v4` facts (`596 B`) **did** cleanly surface `javac.HandleSuperBuilder`, `eclipse.HandleSuperBuilder`, and `javac.HandleBuilder`, and B matched `HandleSuperBuilder.java` at `0.0` line distance. **B did NOT fail because of missing SootUp facts** — all 3 Stage-2 attempts failed ECJ compilation on a hallucinated enum constant: `JavacHandlerUtil.CopyJavadoc.FROM_FIELD_JAVADOC cannot be resolved` (`0/0` F2P/P2P).
- **What we caught & fixed in Condition C:** On the first run, `gpt-oss-120b` misspelled `sootup_` as **`soootup_`** (3 `o`s), triggering an 18-turn unknown-tool loop (`0` MCP calls, `327,185` tokens, `106.6s`). Adding `re.sub(r"^so+th?_?up_", "sootup_", ...)` in `condition_c_agent.py` eliminated the loop completely:
  - Rerun completed in **`2m 59s`** with **`3` real MCP calls** (`sootup_hierarchy('HandleBuilder')`, `sootup_find_invocations('HandleBuilder', 'addJavadoc')`, `sootup_hierarchy('Javadoc')`).
  - Latency dropped `106.6s → 58.0s`, **Method Hit flipped `No → Yes`**, `0.0` line distance, **`Pass@1 = Yes` (`1/1` F2P, `328/328` P2P)**.

### 5.3 `google__gson-2061` — Fixing `explicit_methods`, `JUnit4Provider`, and `SUBCLASS PRIORITY`
Three real bugs were found and fixed here:
1. `trivial_accessors` regex (`^(get|set|is|has)[A-Z]`) demoted `JsonReader.hasNext()` below `peek()` in Cond B → fixed via `explicit_methods` priority (included in final schema `v4`).
2. Offline `JUnit4Provider` `ClassNotFoundException` caused fake `Compile Pass: No` (9 wasted Stage-2 retries) → fixed in `PatchSynthesizer._has_new_baseline_regressions`.
3. Cond C previously dismissed `JsonTreeReader.hasNext()` from Jimple IR alone (which omits branch target labels) while reading 6 callers → fixed via `SUBCLASS PRIORITY` requiring `read_source_file` verification.
Result: **Both B and C beat the archived run** (`100%` recall/precision, fewer calls & tokens, `Pass@1 = Yes` in 1 attempt, `2/2` F2P, `4/4` P2P).

### 5.4 `projectlombok__lombok-2792` — Hard Visitor-Lifecycle Bug (`visitLocal` → `endVisitLocal`)
- Gold patch is a 1-line rename on `HandleVal.java:61` (`visitLocal` → `endVisitLocal`) switching from pre-order to post-order traversal so inner `val` inside lambdas resolves first.
- All 3 conditions (and the archive) achieved `100%` recall/precision and `Method Hit: Yes` (`visitLocal`), but fixated on `resolver.resolveMethodMember` lines `124–150` (`60–67` lines away) → `0/1` F2P, `300/300` P2P.
- Condition B's Round 1 (`v1`) hallucinated `resolver.setIncludeLambdaBody(true)`, failing ECJ compile (`Pass@1: 0/0`), while Rounds 2–3 compiled cleanly (`0/1` F2P, `300/300` P2P).

### 5.5 `projectlombok__lombok-3571` — Dead-End Hierarchy Guard & Search-Path Variance
- Neither B's `574 B` facts nor C's initial `sootup_hierarchy('HandleBuilder')` (`Subclasses: (None)`) mentioned `JavacHandlerUtil.namePlusTypeParamsToTypeReference`.
- B happened to find it via source search (`Pass@1 = Yes`, `2/2` F2P, `2/2` P2P), while C's dead-end guard fired (`1 → 3` MCP calls, `P2P 1/2 → 2/2`), though C repeated `sootup_find_invocations('HandleBuilder', 'handle')` twice identically instead of querying `copyTypeParams`.

---

## Related Documents
- [SootUp Fact Extraction & Agent Decision Logic](11_sootup_fact_extraction_and_agent_decisions.md)
- [Evaluation & Metrics Specification](06_evaluation_and_metrics.md)
- [Docker-Isolated E2E Working Guide](10_docker_isolated_end_to_end_guide.md)
