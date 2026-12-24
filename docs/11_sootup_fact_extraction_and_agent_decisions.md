# SootUp Fact Extraction, Agent Decision Logic & Verification Retries

This guide documents **how SootUp facts are produced and delivered** in Conditions B and C, **how each agent decides what to query**, and **how the 3-stage pipeline and 3 verification attempts operate**.

> [!IMPORTANT]
> **Key Distinction — Condition B (Push) vs. Condition C (Pull):**
> * **Condition B does NOT use MCP.** It runs the standalone Java `SootUpAnalyzer` CLI ahead of time (AOT), caches text summaries under `datasets/precomputed_facts/{repo_slug}/{task_id}.txt` (schema `v4`), and injects them directly into the initial user prompt.
> * **Condition C does NOT receive precomputed facts.** It starts with only the bug report and spawns a live, on-demand `SootUpMcpServer` session (JSON-RPC 2.0 over `stdio` inside Docker). Every bytecode fact Condition C sees comes from an explicit tool call the LLM chose to make during its ReAct loop.
>
> Keeping B (push/AOT) and C (pull/live MCP) strictly separate is what lets the thesis test whether on-demand MCP reasoning outperforms both source-only (A) and precomputed injection (B).

---

## 1. Side-by-Side Comparison of the Three Conditions

| Aspect | Condition A (Source Only) | Condition B (Precomputed Facts / Push) | Condition C (On-Demand MCP / Pull) |
| :--- | :--- | :--- | :--- |
| **Starting Context** | Problem statement + repo/commit | Problem statement + AOT SootUp fact sheet (`≤ 13,000` chars) | Problem statement + tool schemas (zero precomputed facts) |
| **Static Analysis Mode** | None | AOT batch CLI (`SootUpAnalyzer`) cached on disk (`FACTS_CACHE_SCHEMA_VERSION = 4`) | Live `SootUpMcpServer` over JSON-RPC 2.0 `stdio` (JavaView cached in RAM) |
| **MCP Used?** | No | No | Yes |
| **Shared Read Tools** | `find_files`, `list_directory`, `search_source_code`, `read_source_file` | Same 4 source tools | Same 4 source tools |
| **Extra SootUp Tools** | None | None | `sootup_hierarchy`, `sootup_inspect_method`, `sootup_find_allocations`, `sootup_find_invocations`, `sootup_callgraph` |
| **Iteration / Token Cap** | `max_tool_iterations = 30`, `token_budget = 300000` | `max_tool_iterations = 30`, `token_budget = 300000` | `max_tool_iterations = 30`, `token_budget = 300000` (with 1-turn grace after cross-file prompt) |

All three conditions share identical defaults from [`config.yaml`](../config.yaml) and connect via [`LLMGateway`](../llm_augmentation/agents/llm_gateway.py), which retries HTTP `429` (honoring `Retry-After`, clamped to `1–60s`), `502`, `503`, `504`, connection errors, and timeouts up to 5 attempts with exponential backoff.

---

## 2. Condition B: How Precomputed Facts Are Selected & Bounded

Implemented in [`ConditionBAgent`](../llm_augmentation/agents/condition_b_agent.py) (`FACTS_CACHE_SCHEMA_VERSION = 4`).

### 2.1 Cache Validation
Before invoking Dockerized SootUp, Condition B checks `datasets/precomputed_facts/{repo_slug}/{task_id}.txt` and its `.meta.json` sidecar. The cache is reused only when `schema_version == 4`, the task ID / base commit / `target_classes_arg` match, and `--refresh-facts` (`-r`) was not passed.

### 2.2 Starting Point: `_identify_target_elements()`
Because AOT extraction runs **before** the LLM reads any source code, it extracts candidate classes, methods, and explicit `Class.method` call specs purely from `task.problem_statement` and a scan of non-test `.java` files (`_map_production_classes`):

1. **FQCNs & annotation/handler mapping (`handler_priority_fqcns`):**
   - Matches explicit FQCNs (`pkg.sub.ClassName`, score `+20`).
   - Matches `@Annotation` tokens and dotted lowercase symbols (skipping `RESERVED_METHODS`). When `Handle{Cap}` or `{Cap}Handler` exists in production sources, it scores **`+32` per occurrence** and adds the FQCN to `handler_priority_fqcns` so implementation handlers outrank bare `@interface` definitions (`+10`).
2. **Explicit `ClassName.methodName[(ArgHint)]` / `ClassName#methodName`:**
   - Adds non-reserved methods (`+15`) to `method_scores` **and** to `explicit_methods` (so methods like `JsonReader.hasNext()` are never demoted below incidental methods).
   - Captures up to 4 `(fqcn, method, signature_filter)` call specs.
3. **Class-name and CamelCase phrase matches:**
   - Direct CamelCase class mentions (`+12`), multi-word spaced phrases (`+9`), and single lowercase word matches (`+5`, length ≥ 5).
4. **General method tokens:**
   - Matches `.method(`, `#method`, `method(`, and backticked camelCase identifiers (skipping `RESERVED_METHODS`, which includes Object boilerplate like `equals`/`hashCode`/`toString` **and** file extensions like `java`, `xml`, `json`, `md`, `txt`, `gradle`, `properties`).
5. **Final ranking & caps:**
   - **Classes (`[:4]`):** repo-local production class first → `handler_priority_fqcns` first → score descending → fewer package dots → shorter name.
   - **Methods (`[:4]`):** `explicit_methods` first → non-accessor before `^(get|set|is|has)[A-Z]` → score descending.

### 2.3 Extraction Pipeline (`_run_offline_sootup_extractor`)
Using one Dockerized `SootUpAnalyzer --batch` session over all compiled `target_classes_dirs` + dependency JARs (`SootUp 4.0.0`):
1. **Hierarchy:** Queries `hierarchy <cls> <primary_method>` for `classes_to_query` plus up to 2 discovered repo-local superclasses/interfaces. Skips JDK classes.
2. **Invocations:**
   - Explicit `Class.method` specs (with `signature_filter` when a single type hint was present in parens).
   - Project-wide wildcard `find-invocations * <meth>` for non-generic methods (skipping `NOISY_WILDCARD_METHODS` like `get`, `set`, `iterator`, `next`, `hasNext`, `execute`, `run`).
   - **1-hop caller expansion (+ intra-class wrapper step):** Extracts up to 3 `(ContainerClass, enclosingMethod)` targets from `Container sites overview` and fetches their callers to reveal upstream pipelines (e.g., `JodaUtils.condenseIntervals` → `MultipleIntervalSegmentSpec`).
3. **Allocations:** Queries `find-allocations` for the top 3 non-JDK classes / discovered base types.
4. **Method IR:** Queries `inspect-method` for up to 2 methods on `classes_to_query` and up to 2 on discovered inner subclasses (max 4 total).

### 2.4 Noise Control & Budgeted Assembly
- **High-fanout auto-collapse:** Wildcard invocations or allocations exceeding **`20` containers or `60` matches** (explicit specs: `30 / 90`) collapse to a 1-line summary note instead of flooding the prompt.
- **Cross-file-first sorting:** Multi-container and signature-filtered invocation blocks are sorted ahead of single-container self-invocations.
- **Per-tier character budgets (`MAX_FACTS_CHARS = 13,000`):**
  - `hierarchy`: up to `3` blocks, **`2,600`** chars
  - `invocations`: up to `6` blocks, **`7,200`** chars
  - `allocations`: up to `2` blocks, **`1,200`** chars
  - `methods`: up to `3` blocks, **`1,200`** chars
- **Stub guard:** A block is truncated with `... (truncated for budget)` only when **`>= 600` chars** remain **and** the trimmed snippet has **`>= 2` newlines**; otherwise it is moved to `overflow_blocks` and included whole only if global budget remains.

---

## 3. Condition C: Live MCP Starting Point & Decision Logic

Implemented in [`ConditionCAgent`](../llm_augmentation/agents/condition_c_agent.py) and [`SootUpMcpServer.java`](../sootup_engine/src/main/java/org/sootup/analyzer/SootUpMcpServer.java).

### 3.1 Starting Point
The agent starts with **only** the problem statement, repo/commit, and tool descriptions (`SOOTUP_TOOLS` + `SOURCE_TOOLS`). Its system prompt instructs it to:
1. Perform 1–2 quick source lookups to locate the first candidate class/method.
2. Invoke SootUp MCP early (`hierarchy`, `find_invocations`, `find_allocations`, `inspect_method`, `callgraph`) before reading long files exhaustively.
3. Avoid probing anonymous inner classes `$1, $2, $3...` sequentially — pass `include_inner=true` or use `sootup_find_invocations`.

### 3.2 Runtime Guardrails (All Repository-Agnostic)
1. **Structural cross-file SootUp enforcement:**
   If no cross-file tool (`hierarchy`, `find_allocations`, `find_invocations`, `callgraph` — *excludes* `inspect_method`) has been called yet and `(iteration >= 3 and source_used >= 4) or tokens >= 65% of budget or budget_hit`, Condition C restricts the turn to `cross_file_tools` (up to 2 attempts). Because the Uni Paderborn AI gateway ignores per-turn `tools` restrictions, **non-cross-file calls are also blocked client-side** during that turn.
2. **Tool-name typo normalization:**
   `re.sub(r"^so+th?_?up_", "sootup_", raw_tool_name, flags=re.IGNORECASE)` catches gateway/model prefix typos such as `soootup_hierarchy`, `soothup_find_invocations`, and `soot_up_inspect_method`. Unknown non-SootUp tool names receive an explicit list of valid tools.
3. **Read-range deduplication:**
   Tracks merged line intervals per resolved relative path (with unique-suffix fallback) so repeated overlapping `read_source_file` calls return a concise reminder instead of re-spending context tokens.
4. **Companion & subclass tracking:**
   - Parses `Declaring outer files/classes:` from `sootup_hierarchy` into `hierarchy_subclasses`.
   - Parses `Containers summary:` / `Container sites overview:` from `sootup_find_invocations` / `sootup_find_allocations` into separate `typed_inv_alloc_containers` (`target_class != '*'`) and `wildcard_inv_alloc_containers` (`target_class == '*'`) lists so generic wildcard noise never drowns out specific callee queries.
   - Tracks `source_checked_stems` (verified via `read_source_file`) separately from `checked_stems` (which also includes `sootup_inspect_method`).
5. **Pre-finalization verification gates (each fires at most once, with a 1-turn token-budget grace flag `_cross_file_grace_pending`):**
   - **No SootUp call yet:** Refuses finalization and requires calling SootUp first.
   - **Gate A — `SUBCLASS PRIORITY`:** On a single-file diagnosis where `sootup_hierarchy` surfaced `<= 8` subclasses outside `localized_files` that have **not** been read via `read_source_file`, prompts reading their Java source (because `SootUpAnalyzer` calls `stmt.toString()`, which omits Jimple branch target labels in compound boolean conditions).
   - **Gate B — Companion containers:** If surfaced companion containers from typed queries (or small wildcard queries) remain unchecked, prompts inspecting them before finalizing.
   - **Gate C — Dead-end `hierarchy` follow-up (even on multi-file diagnoses):** If `sootup_hierarchy` returned `Subclasses: (None)` / `Implementing Classes: (None)` and no `find_invocations`, `find_allocations`, or `callgraph` call has run yet, appends an immediate `[Analysis Tip]` and prompts one follow-up call to trace cross-file helper/callee collaborators.
   - **Gate D — Single-file invocation audit:** If still single-file with no `find_invocations` or `find_allocations` call yet, prompts one cross-file audit.

---

## 4. The 3-Stage Pipeline & 3 Verification Attempts Explained

When running with `--swebench-eval` (default `max_compile_retries: 2`, `max_verification_retries: 2`, `verification_feedback_mode: "sanitized"`), each task condition executes up to **3 Stage-3 verification attempts** (`Attempt 1`, `Attempt 2`, `Attempt 3`):

```text
Stage 1: Fault Localization (Condition A, B, or C)
  -> Produces localized_files, localized_classes, localized_methods, localized_lines, root_cause_explanation
  -> Scored immediately against gold patch (RQ1a: Recall, Precision, F1, Exact Match, Method Hit, Min Line Dist)

Stage 2: Scoped Patch Synthesis + Container Compile Check (PatchSynthesizer)
  -> LLM may ONLY edit localized_files (zero visibility into test_patch)
  -> Separate retry counters:
       * max_format_retries = 2 (invalid_json, no_search_match, partial_search_match)
       * max_compile_retries = 2 (actual compile / Checkstyle / baseline smoke-test failures)
  -> Applies candidate patch in `llm_aug.compile.*` Docker container:
       * Maven: `mvn test-compile` (+ Checkstyle if configured) + baseline smoke test (tolerates identical offline Surefire/JUnit4Provider crashes)
       * Gradle: compile + per-stem baseline smoke test (`:<subproject>:test --offline --tests *<Class>*`, online fallback + unpatched diffing)
       * Ant (Lombok): `ant compile`

Stage 3: Official SWE-bench Docker Verification (SweBenchRunner) — up to 3 attempts
  ├── Attempt 1 (Pass@1 — STRICT zero-oracle baseline):
  │     Runs `swebench.harness.run_evaluation` inside `sweb.eval.*` container.
  │     Records `initial_swebench_resolved`, `initial_f2p_passed/total`, `initial_p2p_passed/total`.
  │     - If PASS (all F2P & all P2P pass) -> STOP (`verification_attempts = 1`).
  │     - If FAIL -> slice ONLY `>>>>> Start Test Output` .. `>>>>> End Test Output`, sanitize.
  ├── Attempt 2 (Retry 2/3, Verified@2):
  │     Sends Stage-3 sanitized failure summary back to Stage 2 -> regenerates & compile-checks patch -> re-runs SWE-bench.
  │     - If PASS -> STOP (`verification_attempts = 2`).
  └── Attempt 3 (Retry 3/3, Verified@3):
        One final Stage-2 repair + Stage-3 SWE-bench run (`verification_attempts = 3`).
        Records final `swebench_resolved` (`Verified@K`).
```

### What `sanitized` Feedback Mode Keeps vs. Strips
- **Stripped (to avoid oracle/test-literal leakage):** Exact assertion expectations (`expected:<...>`, `but was:<...>`, `AssertionError` values), `test_patch` diffs, and Maven boilerplate footers (`[Help 1]`, `To see the full stack trace`, etc.).
- **Preserved (needed to fix genuine build errors):** Production-code `COMPILATION ERROR`, `cannot find symbol`, `incompatible types`, javac/ECJ/Gradle error lines, `[ERROR] /...java:\d+`, `symbol:`/`location:`, and `maven-checkstyle-plugin` / `Checkstyle violations?` lines.

> [!NOTE]
> For **academic reporting against standard SWE-bench**, cite **`initial_swebench_resolved` (`Pass@1`)** as the primary strict metric and **`swebench_resolved` (`Verified@K`)** as a secondary bounded-feedback metric.

---

## Related Documents
- [Architecture & Execution Flow](01_architecture_and_flow.md)
- [Evaluation & Metrics Specification](06_evaluation_and_metrics.md)
- [SootUp Engine & MCP Bridge](07_sootup_and_mcp_bridge.md)
- [SWE-bench Docker Performance & Smoke-Test Notes](12_swebench_docker_and_smoke_test_notes.md)
