# Plan 03: Zero-Oracle Verification & Shared Self-Generated Regression Tests

> **Status:** Approved & In Progress (stop after Phase 3 3-task pilot for review)
> **Baseline Tag:** `v1.0-thesis-43tasks-aligned` (commit `1c454a6` on `main`, no separate branch)
> **Goal:** Bring Stage-2/Stage-3 verification into full compliance with the reviewer's SWE-bench information-boundary rule while cleanly isolating SootUp's power across Conditions A, B, and C.

---

## 1. Context & Compliance Audit

The reviewer confirmed that LLMs **may** independently generate regression tests from the GitHub issue description and public repository APIs, run them on the original unpatched code and modified code, revise the implementation until tests pass, and then submit the finalized patch to a **single-shot official hidden SWE-bench evaluation**. Accessing hidden F2P tests or feeding hidden evaluation feedback back into the LLM is **prohibited**.

Audit of `v1.0-thesis-43tasks-aligned` (`1c454a6`, 43/43 tasks, 129/129 runs, aligned prompts):

| Component | Compliant? | Finding |
| :--- | :---: | :--- |
| **Stage-1 Fault Localization (`A / B / C`)** | Yes | Uses only `problem_statement`, `base_commit` source, and SootUp bytecode. |
| **`Pass@1` (`initial_swebench_resolved`, Attempt 1)** | Yes | Zero `test_patch` visibility; uses only compile checks + existing `base_commit` baseline tests. (`A: 21/43`, **`B: 23/43`**, `C: 21/43`; multi-file `N=16`: `A: 5/16`, **`B: 7/16`**, `C: 6/16`.) |
| **`Verified@3` (`swebench_resolved`, Attempts 2–3)** | **No** | `64/129` runs (`A: 22`, `B: 20`, `C: 22`) invoked hidden SWE-bench evaluation retries and fed back failing F2P/P2P test names and sanitized diagnostics (e.g., `DefaultDateTypeAdapterTest#testNullValue`, `testOverlapSecondContainsFirstZeroLengthInterval`, `testPostCompilerPreventNullAnalysis`), flipping `A: +7`, `B: +3`, `C: +6` from `False -> True`. |

---

## 2. Core Experimental Design Decisions

1. **Keep both Condition B (Push / AOT `v4`) and Condition C (Pull / Live MCP):**
   - Condition B wins overall & multi-file precision (`93.0%` / `96.9%`), F1 (`84.2%` / `72.1%`), Strict Exact Set (`30/43` / `6/16`), zero-oracle `Pass@1` (`23/43` / `7/16`), and cost (`-7.7%` tokens on multi-file vs. A).
   - Condition C wins overall recall (`82.5%`), single-file recall (`96.3%`) & F1 (`92.4%`), full-path Lombok twin discovery (`3215`, `3371`), and cases where AOT keyword extraction cannot guess the target API (`lombok-3602`, `lombok-3312`, `lucene-13494`, `lucene-13704`).
2. **Use ONE shared, frozen self-generated regression test per task across A, B, and C:**
   - Generated **once per task** strictly from `problem_statement` + `base_commit` public repository APIs (zero `test_patch`, zero F2P/P2P names, and **blind to Condition A/B/C**).
   - Cached with content hash + `base_commit` provenance under `datasets/self_tests/{repo_slug}/{task_id}/` (mirroring Condition B's `schema_version` cache pattern).
   - Holds the verification gate **100% constant** across Conditions A, B, and C so downstream resolution differences are attributable to Stage-1 localization & Stage-2 repair rather than test-generation variance, and cuts test-generation LLM cost by 3×.
3. **Reuse saved Stage-1 localizations (`*_trace.json`) for Phase 4:**
   - Do not re-run Stage 1 (`A/B/C`); preserve exact Stage-1 localization metrics and avoid localization drift.
4. **Stay on `main` (no new branch):**
   - Protect the `v1.0` snapshot via annotated git tag `v1.0-thesis-43tasks-aligned` pushed to `origin`.

---

## 3. Phased Execution Plan

### Phase 0 — Snapshot & Protect Baseline
- Create annotated git tag `v1.0-thesis-43tasks-aligned` at `1c454a6`.
- Push tag to `origin`.
- Do **not** create a new branch.

### Phase 1 — Enforce Zero-Oracle Boundary
- Change `swebench.max_verification_retries` default from `2` to `0` in `config.yaml` (single-shot official hidden SWE-bench evaluation only).
- Update `results/comparisons/MASTER_43_TASK_SUMMARY.md`:
  - Promote Stage-1 FL (overall + stratified multi-file/single-file + full-path Lombok twin sensitivity table) and zero-oracle `Pass@1` as headline metrics.
  - Clearly demote/flag `Verified@3` as a non-compliant oracle-assisted diagnostic (not a valid SWE-bench result) explaining the `A: +7 / B: +3 / C: +6` retry inflation.

### Phase 2 — Implement Shared Self-Generated Regression Test Module
- Add `llm_augmentation/repair/self_test_generator.py`:
  - ReAct / tool-assisted test writer restricted to `base_commit` source navigation (`SourceToolsExecutor`) + `problem_statement` (never accesses `task.test_patch`, `FAIL_TO_PASS`, `PASS_TO_PASS`, or Stage-1 condition outputs).
  - Determines build system (Maven / Gradle / Ant), package/target test path, and JUnit version (JUnit 4 vs. JUnit 5) from `base_commit` files.
  - **Reproduction gate (per reviewer flowchart):** compiles and runs the generated test inside the task's Docker image against **unpatched `base_commit`**:
    - Accepted (`self_test_valid = True`) **only if it compiles cleanly AND fails** on unpatched code (proving it reproduces the reported issue rather than passing trivially).
    - Allows up to `max_test_gen_attempts` (default `2`) using only unpatched compiler/test output.
    - If no valid reproducing test is obtained, caches `self_test_valid = False` and falls back cleanly to compile + existing `base_commit` baseline tests.
  - Caches test source + metadata (`schema_version`, `task_id`, `base_commit`, `test_rel_path`, `test_class`, `build_system`, `self_test_valid`, `sha256`, `attempts`, `token_usage`) under `datasets/self_tests/{repo_slug}/{task_id}/`.
- Extend `llm_augmentation/repair/patch_synthesizer.py`:
  - Support running a frozen self-generated JUnit test (plus existing `base_commit` baseline tests) across **all 3 build systems**:
    - **Maven** (`mvnw` / `mvnd` / `mvn` — `druid`, `gson`, `javaparser`)
    - **Gradle** (`gradlew` — `lucene`, `rxjava`)
    - **Ant / JUnit** (`lombok` — 17 tasks; previously compile-only via `ant compile`)
  - Guarantee the generated test file is **always removed / never included** in `model_patch`.
  - Keep the generated test **strictly frozen** during implementation retries (`max_self_test_retries = 2`): only the production patch (still strictly scoped to Stage-1 `localized_files`) may be revised.
  - Record self-test metrics: `self_test_generated`, `self_test_valid`, `self_test_passed`, `self_test_retries`, `self_test_tokens`, `self_test_latency_seconds`, `self_test_rel_path`.
- Add CLI support in `llm_augmentation/cli.py` / helper runner:
  - `--with-self-test`, `--self-test-retries` (default `2`), `--refresh-self-test`, and `--reuse-traces-dir` (or script `scripts/run_selftest_eval.py`) to run Stage 2 + **single-shot Stage 3 (`--swebench-retries 0`)** against saved Stage-1 `*_trace.json` files without touching `v1.0` reports until verified.
- Add unit tests in `tests/test_self_test_verification.py`:
  - Zero access to `test_patch` / hidden test identifiers.
  - Cache validation & hash integrity (`base_commit`, `sha256`, `schema_version`).
  - Reproduction gate accepts compile-pass + unpatched-fail, rejects compile-fail and tautological unpatched-pass.
  - Frozen test immutability across implementation retries.
  - Generated test file never leaks into `model_patch` unified diff.
  - Reuses saved Stage-1 trace JSON cleanly for `A/B/C`.

### Phase 3 — Hard Cross-Build Pilot (STOP HERE FOR REVIEW)
Initial 3-task pilot (`gson-2061`, `lucene-11760`, `lombok-3602`) surfaced 3 exact fixes (now applied):
- **Gradle/Lucene:** Enforce leading `Test` prefix (`TestSelfRepro_<id>`) for `**/Test*.class` discovery.
- **Ant/Lombok:** Pass `-proc:none` to `javac` so JDK 11 does not auto-load Lombok's AP during test compilation (verified live: compiles + runs in ~2.1s).
- **Maven/Gson:** Tighten prompt + `base_failure_kind` gate (`setup_exception` rejection) to prevent unintended setup exceptions like `EOFException` from passing the reproduction gate.
- **Maven/Druid:** Also skip `spotbugs`/`pmd`/`animal.sniffer` strictly during temporary self-test execution (production patch checks remain full strictness).

Approved **Top 5 hardest stress-test pilot tasks** across build systems:
1. **Maven (`mvnd`):** `google__gson-2158` (2 files, 6 F2P / 4 P2P, `v1.0 P@1` 1/3 — Cond B win)
2. **Maven (`mvnd`, multi-module):** `apache__druid-14136` (3 files, 3 F2P / 2 P2P, `v1.0 P@1` 1/3 — Cond B win)
3. **Gradle (`LuceneTestCase`):** `apache__lucene-13704` (1 file, 1 F2P / 39 P2P, `v1.0 P@1` 0/3, `343k` tok — Cond C `100%` recall vs A/B `0%`)
4. **Ant (bytecode `PostCompiler`):** `projectlombok__lombok-3602` (3 files, 2 F2P / 0 P2P, `v1.0 P@1` 1/3 — Cond C win)
5. **Ant (transform/delombok/Javadoc):** `projectlombok__lombok-3486` (6 files — largest multi-file patch, 1 F2P / 328 P2P, 1 patch-apply fail)

Verify & report to user before Phase 4:
- Generated test Java code and package/API quality (blind to `test_patch`).
- Unpatched `base_commit` reproduction result (compile pass + test fail).
- Implementation retry behavior with frozen test.
- Final `model_patch` cleanliness (zero test files inside diff).
- Single-shot SWE-bench `Pass@1 + Self-Test` vs. `v1.0` `Pass@1 (no self-test)`.

### Phase 4 — Full 43-Task Stage-2 + Single-Shot Stage-3 Run *(after pilot approval)*
- Generate & cache the 43 shared frozen tests once (report exact reproduction rate `X/43`).
- Re-run Stage 2 (`Pass@1 + Self-Test`, `≤ 2` retries on frozen test + existing baseline tests) + single-shot Stage 3 (`--swebench-retries 0`) across all 129 saved Stage-1 localizations.
- Disclose any non-reproducible issues and honest limitations (`google__gson-2479` unstated exact message string, `apache__lucene-13301` single-test masking, patch-apply failures).

### Phase 5 — Final Thesis Report & Tag `v2.0` *(after Phase 4)*
- Update `MASTER_43_TASK_SUMMARY.md` with clean table:
  - Stage-1 FL (overall, multi-file, single-file, full-path Lombok sensitivity)
  - `Pass@1` (no self-test, from `v1.0`)
  - `Pass@1 + Self-Test` (100% zero-oracle, single-shot official hidden eval)
  - Self-test reproduction rate, retry count, and token overhead
- Tag `v2.0-thesis-selftest-zero-oracle`.
