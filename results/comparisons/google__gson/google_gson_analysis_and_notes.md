# `google/gson` — Per-Task Analysis, Reasoning & Thesis Notes (`N = 9`)

> **Configuration:** `SootUp 4.0.0`, Condition B `FACTS_CACHE_SCHEMA_VERSION = 4` (`MAX_FACTS_CHARS = 13000`), `gpt-oss-120b` (`max_tool_iterations = 30`, `token_budget = 300000`), `--swebench-eval --verification-feedback sanitized`.
> **Companion table:** [`google_gson_combined_condition_comparison.md`](google_gson_combined_condition_comparison.md).

---

## 1. Executive Summary (`N = 9`)

| Metric | Cond A (Source Only) | Cond B (Precomputed v4) | Cond C (Live MCP) | Archive (`pre_v4`, A / B / C) |
| :--- | :---: | :---: | :---: | :---: |
| **Mean File Recall** | 88.9% | **100.0%** | 94.4% | 88.9% / 100.0% / 100.0% |
| **Mean File Precision** | **100.0%** | **100.0%** | 75.9% | 100.0% / 100.0% / 94.4% |
| **Exact File Match** | 77.8% (7/9) | **100.0% (9/9)** | 88.9% (8/9) | 7/9 / 9/9 / 9/9 |
| **All Files + Fault Region (Method or ≤25L)** | 77.8% (7/9) | **100.0% (9/9)** | 88.9% (8/9) | 7/9 / 9/9 / 9/9 |
| **Pass@1 (`Initial Resolved`, zero-oracle)** | 55.6% (5/9) | **77.8% (7/9)** | 55.6% (5/9) | 5/9 / 6/9 / 6/9 |
| **Final Resolved (`Verified@3`)** | 66.7% (6/9) | **88.9% (8/9)** | **77.8% (7/9)** | 7/9 / 9/9\* / 9/9\* |
| **Avg Tool Calls (Src / MCP)** | 4.3 (4.3 / 0.0) | 4.4 (4.4 / 0.0) | 13.3 (8.9 / 4.4) | 6.4 / 4.7 / 12.9 |
| **Avg Tokens / Latency** | **20,468 / 15.9s** | 43,037 / 17.2s | 150,834 / 42.7s | 42.8k / 48.2k / 139.1k |

*\*Archive `google__gson-2479` ran with `verification_feedback_mode = "full"` (leaking `expected: Cannot override built-in adapter for class java.lang.Object` on Attempt 2); its `Pass@1` was `0/2` for all three conditions. Under strict zero-oracle `sanitized` feedback, the two runs agree on 8/9 tasks.*

### Key Cross-Task Takeaways
1. **Where SootUp clearly wins:** On multi-file polymorphism (`google__gson-2061`), Condition A got stuck at `50%` recall (`1/2` F2P, unresolved), while **both** Condition B and Condition C hit `100%` recall and **Pass@1 (`2/2` F2P, `4/4` P2P)**.
2. **Where single-file tasks equalize conditions:** 7 of the 9 `google/gson` tasks modify only 1 Java file (`1014`, `1093`, `1100`, `2024`, `2134`, `2311`, `2479`). Condition A achieves `100%` recall on all 7, so SootUp's precision/token tradeoffs show up most clearly here (Cond B stayed ultra-lean at `2.9` calls / `22.2k` tokens; Cond C occasionally flagged callers/related files as spurious: `1014`, `2134`, `2479`).
3. **Why Cond C has lower Mean File Precision (`75.9%` vs `100.0%`):** Cross-file audits prompted Cond C to inspect callers and parallel numeric adapters (`Excluder`, `DefaultDateTypeAdapter`, `DateTypeAdapter`, `GraphAdapterBuilder`, `NumberTypeAdapter`), and on 4 tasks (`1014`, `2134`, `2158`, `2479`) the model conservatively kept those files in `localized_files` even when they did not need editing.
4. **Stage-2 vs. Stage-1 separation:** `google__gson-2311` (`baseline_test_passed: False` while `compile_passed: True`) and `google__gson-2479` (exact unstated exception-message assertion) demonstrate why reporting **`Pass@1`, `compile_passed`, `baseline_test_passed`, and localization accuracy separately** is essential.
5. **Stochasticity & Stage-1/Stage-2 gap on `google__gson-2158`:** After adding the identical repo-agnostic sibling-class rule to all 3 conditions (A, B, and C), **Condition B** hit `100%` Exact Match (`9/9` across `google/gson`) and **Pass@1 (`6/6`)**, while **Condition A** stayed at `50%` (`7/9`). **Condition C** showed run-to-run variance on `2158`: an earlier draw localized all 8 inner classes (`TypeAdapters$5/6/7/11/12/13` + `Gson$1:409` + `Gson$2:433`, `100% / 100%`, `4/6` F2P because Stage 2 omitted `Gson.java`), whereas the final rerun (`23` calls, `10` MCP) still inspected `Gson$1` and `Gson$2` via `sootup_inspect_method` but explicitly dismissed them as *"for double/float. Not needed"* and kept `NumberTypeAdapter.java` (`50% / 50%`, `0/6` F2P).

---

## 2. Task-by-Task Breakdown

### 2.1 `google__gson-1014` — *Bug when skipping a value while using `JsonTreeReader`*
- **Commit:** `7719e73a108c` | **Scope:** Single-file (`JsonTreeReader.java`) | **Gold tests:** `2` F2P, `0` P2P
- **Cond B v4 facts:** `10,242 B` (`0` truncations)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 100% / 100% | Yes / No / `0.0` | 3 (3/0) | 12,401 / 14.2s | **Yes / Yes** (`2/2`, `0/0`, att 1) |
| B | 100% / 100% | Yes / No / `0.0` | 3 (3/0) | 23,192 / 16.7s | **Yes / Yes** (`2/2`, `0/0`, att 1) |
| C | 100% / **50%** | Yes / No / `0.0` | 14 (12/2) | 156,750 / 81.6s | **Yes / Yes** (`2/2`, `0/0`, att 1) |

- **Cond C MCP calls:** `sootup_find_invocations(JsonTreeReader, skipValue)`, `sootup_hierarchy(JsonReader)`.
- **Reasoning & notes:** Straightforward single-file missing `if (stackSize > 0)` guard in `JsonTreeReader.skipValue()`. All three resolved on **Pass@1**. Cond C's cross-file check surfaced `Excluder.java` (a caller of `skipValue()`) and included it as a spurious file (`Precision = 50%`), costing `156.8k` tokens vs. `12.4k` (A) / `23.2k` (B). *(Note: `Exact Match` is `Yes` because the metric checks zero missed gold files; `Precision` captures the extra file.)*

---

### 2.2 `google__gson-1093` — *`JsonWriter#value(Number)` lenient vs. `value(double)`*
- **Commit:** `0aaef0fd1bb1` | **Scope:** Single-file (`JsonWriter.java`) | **Gold tests:** `1` F2P, `4` P2P
- **Cond B v4 facts:** `11,698 B` (`0` truncations)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 100% / 100% | Yes / Yes / `0.0` | 5 (5/0) | 27,371 / 8.6s | **Yes / Yes** (`1/1`, `4/4`, att 1) |
| B | 100% / 100% | Yes / Yes / `0.0` | 4 (4/0) | 39,369 / 18.4s | **Yes / Yes** (`1/1`, `4/4`, att 1) |
| C | 100% / 100% | Yes / Yes / `0.0` | 12 (7/5) | 125,739 / 31.2s | **Yes / Yes** (`1/1`, `4/4`, att 1) |

- **Cond C MCP calls:** `inspect_method(JsonWriter, value)` (single + `include_inner=True`), `find_invocations(JsonWriter, value, signature_filter='double')`, `hierarchy(JsonWriter)`, `inspect_method(JsonTreeWriter, value)`.
- **Reasoning & notes:** Textbook clean result across all 3 conditions (`Pass@1`, `100%` recall/precision, `Method Hit: Yes`, `0.0` lines). Notably, Cond C inspected the subclass `JsonTreeWriter.value()` and **correctly excluded** it from `localized_files` (`Precision = 100%`).

---

### 2.3 `google__gson-1100` — *`GsonBuilder().setDateFormat("yyyy-MM-dd").create().toJson` exception*
- **Commit:** `f0aa1118e9ef` | **Scope:** Single-file (`DefaultDateTypeAdapter.java`) | **Gold tests:** `1` F2P, `2` P2P
- **Cond B v4 facts:** `7,852 B` (`1` truncation)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 100% / 100% | Yes / No / `0.0` | 4 (4/0) | 15,624 / 14.9s | No / **Yes** (`1/1`, `2/2`, att 2) |
| B | 100% / 100% | Yes / No / `0.0` | 2 (2/0) | 13,510 / 16.7s | No / **Yes** (`1/1`, `2/2`, att 2) |
| C | 100% / 100% | Yes / No / `0.0` | 15 (7/8) | 205,041 / 55.4s | No / **Yes** (`1/1`, `2/2`, att 2) |

- **Cond C MCP calls:** `hierarchy(DefaultDateTypeAdapter)`, `find_invocations(DefaultDateTypeAdapter, write)`, plus 6 `inspect_method` calls on `Gson`, `TypeAdapter`, `ArrayTypeAdapter`, `CollectionTypeAdapterFactory$Adapter`, `Excluder$1`, and `Streams`.
- **Reasoning & notes:** All 3 localized cleanly to `0.0` lines (Cond B took only **2 calls / 13.5k tokens**, cheaper than Cond A). All 3 missed on Attempt 1 and recovered cleanly on Attempt 2 via `sanitized` feedback (`1/1` F2P, `2/2` P2P). Cond C spent extra tokens inspecting 6 unrelated `write` implementations before properly excluding all 6 (`Precision = 100%`).

---

### 2.4 `google__gson-2024` — *New `FieldNamingPolicy: UPPER_CASE_WITH_UNDERSCORES`*
- **Commit:** `16b42ff58050` | **Scope:** Single-file (`FieldNamingPolicy.java`) | **Gold tests:** `3` F2P, `0` P2P
- **Cond B v4 facts:** `8,702 B` (`0` truncations)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 100% / 100% | Yes / No / `2.0` | 3 (3/0) | 10,816 / 15.5s | **Yes / Yes** (`3/3`, `0/0`, att 1) |
| B | 100% / 100% | Yes / No / `0.0` | 2 (2/0) | 14,323 / 18.6s | **Yes / Yes** (`3/3`, `0/0`, att 1) |
| C | 100% / 100% | Yes / No / `3.0` | 6 (3/3) | 49,570 / 30.6s | **Yes / Yes** (`3/3`, `0/0`, att 1) |

- **Cond C MCP calls:** `find_invocations(FieldNamingStrategy, translateName)` (auto-corrected from a typo on the first attempt via `^so+th?_?up_`!), `inspect_method(ReflectiveTypeAdapterFactory, getFieldNames)`.
- **Reasoning & notes:** All 3 nailed `FieldNamingPolicy.java` and passed `3/3` F2P on **Pass@1**. Bonus live validation: Cond C's tool-name typo normalizer caught and repaired a model typo mid-run without wasting turns.

---

### 2.5 `google__gson-2061` — *`JsonReader.hasNext()` returns `true` at `END_DOCUMENT`* ⭐ Multi-file SootUp Win
- **Commit:** `be0a1f4ff74b` | **Scope:** Multi-file (`JsonReader.java`, `JsonTreeReader.java`) | **Gold tests:** `2` F2P, `4` P2P
- **Cond B v4 facts:** `10,390 B` (`1` truncation; `explicit_methods` kept `hasNext` #1 and surfaced `JsonTreeReader [declares hasNext]` at the top)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | **50%** / 100% | **No** / Yes / `0.0` | 5 (5/0) | 21,511 / 11.5s | **No / No** (`1/2`, `0/4`, att 3) |
| B | **100% / 100%** | **Yes / Yes / `0.0`** | **4 (4/0)** | **26,912 / 22.6s** | **Yes / Yes** (`2/2`, `4/4`, att 1) |
| C | **100% / 100%** | **Yes / Yes / `0.0`** | 9 (7/2) | 69,829 / 15.9s | **Yes / Yes** (`2/2`, `4/4`, att 1) |

- **Cond C MCP calls:** `sootup_hierarchy(JsonReader)`, `sootup_inspect_method(JsonTreeReader, hasNext)`.
- **Reasoning & notes:** **Canonical thesis example of SootUp overcoming source-only tunnel vision.** Condition A fixed `JsonReader.hasNext()` only (`1/2` F2P, missing subclass `JsonTreeReader.java`). Both **B** (via `explicit_methods` ranking putting `hasNext` first) and **C** (via `sootup_hierarchy(JsonReader)` + `SUBCLASS PRIORITY` source verification) found **both** files and resolved `2/2` F2P, `4/4` P2P on **Pass@1**.

---

### 2.6 `google__gson-2134` — *`ISO8601Utils.parse()` accepts non-existent dates*
- **Commit:** `96ab171eb48d` | **Scope:** Single-file (`ISO8601Utils.java`) | **Gold tests:** `2` F2P, `1` P2P
- **Cond B v4 facts:** `8,167 B` (`0` truncations)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 100% / 100% | Yes / Yes / `5.0` | 5 (5/0) | 32,219 / 37.6s | **Yes / Yes** (`2/2`, `1/1`, att 1) |
| B | 100% / 100% | Yes / Yes / `0.0` | 3 (3/0) | 23,487 / 13.0s | **Yes / Yes** (`2/2`, `1/1`, att 1) |
| C | 100% / **33%** | Yes / Yes / `0.0` | 8 (6/2) | 84,544 / 36.8s | **Yes / Yes** (`2/2`, `1/1`, att 1) |

- **Cond C MCP calls:** `sootup_find_invocations(ISO8601Utils, parse)`, `sootup_hierarchy(ISO8601Utils)`.
- **Reasoning & notes:** All 3 passed `2/2` F2P, `1/1` P2P on **Pass@1**. Cond B was the fastest and cheapest (`3` calls, `23.5k` tokens, `13.0s`, `0.0` line distance). Cond C kept 2 upstream callers (`DefaultDateTypeAdapter.java`, `DateTypeAdapter.java`) in `localized_files`, lowering precision to `33%` without hurting resolution.

---

### 2.7 `google__gson-2158` — *Primitive type adapters don't perform numeric conversion* ⭐ Multi-file SootUp Win (Cond B) / Cond C Variance
- **Commit:** `796193d0326a` | **Scope:** Multi-file (`TypeAdapters.java`, `Gson.java`) | **Gold tests:** `6` F2P, `4` P2P
- **Cond B v4 facts:** `12,836 B` (`1` truncation) — **explicitly listed `Gson$1 (doubleAdapter)`, `Gson$2 (floatAdapter)`, and `Gson:409, 433 [JsonWriter.value]`**

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | **50%** / 100% | **No** / Yes / `0.0` | 6 (6/0) | 22,337 / 20.9s | No / No (`4/6`, `0/4`, att 3) |
| B | **100% / 100%** | **Yes / Yes / `0.0`** | 17 (17/0) | 214,810 / 32.1s | **Yes / Yes** (`6/6`, `4/4`, att 1) |
| C | **50%** / **50%** | **No** / Yes / `0.0` | 23 (13/10) | 280,723 / 46.1s | No / No (`0/6`, `0/4`, att 3) |

- **Gold patch:** Converts `BYTE`/`SHORT`/`INTEGER`/`LONG`/`FLOAT`/`DOUBLE` in `TypeAdapters.java` **AND** updates `Gson.doubleAdapter` (`out.value(doubleValue)`) and `Gson.floatAdapter` (`Number floatNumber = value instanceof Float ? value : floatValue; out.value(floatNumber);`) in `Gson.java`.
- **Outcome after identical sibling-class rule across A/B/C:**
  - **Condition A** still stopped at `TypeAdapters.java` (`50%`, `4/6` F2P, unresolved) even with the exact same prompt rule.
  - **Condition B** hit **`100%` recall/precision, Exact Match, and Pass@1 (`6/6` F2P, `4/4` P2P)**.
  - **Condition C (final rerun — honest single-draw outcome kept):** SootUp surfaced `Gson$1` and `Gson$2` and the agent explicitly called `sootup_inspect_method` on both (Steps 13–14), yet its final diagnosis dismissed them (*"they are not part of primitive adapters; they are for double/float. Not needed."*) and included `NumberTypeAdapter.java` instead (`50%` recall / `50%` precision). In Stage 2, two `TypeAdapters.java` search blocks failed verbatim matching on the final attempt (leaving `BYTE` and `SHORT` unpatched; only `INTEGER`, `LONG`, `FLOAT`, `DOUBLE`, and `NumberTypeAdapter` were patched), yielding `0/6` F2P. *(Prior draw under the same prompt localized all 8 inner classes + `Gson.java:409, 433` for `100% / 100%` Exact Match and `4/6` F2P; the latest rerun is retained as recorded rather than cherry-picking. Note also that the other 8 `google/gson` tasks ran prior to this identical sibling-class prompt line — keep prompts frozen from here on for `apache/druid`, `javaparser`, `rxjava`, `lombok`, and `lucene`.)*

---

### 2.8 `google__gson-2311` — *`JsonPrimitive#equals` incorrect with `BigInteger`*
- **Commit:** `9f26679e7a96` | **Scope:** Single-file (`JsonPrimitive.java`) | **Gold tests:** `1` F2P, `2` P2P
- **Cond B v4 facts:** `5,594 B` (`1` truncation)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Compile / BaseTest | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| A | 100% / 100% | Yes / Yes / `0.0` | 3 (3/0) | 12,463 / 9.6s | **Yes** / No | **Yes / Yes** (`1/1`, `2/2`, att 1) |
| B | 100% / 100% | Yes / Yes / `0.0` | 3 (3/0) | 19,158 / 7.7s | **Yes** / No | **Yes / Yes** (`1/1`, `2/2`, att 1) |
| C | 100% / 100% | Yes / Yes / `0.0` | 16 (13/3) | 165,718 / 34.5s | **Yes** / No | No / **Yes** (`1/1`, `2/2`, att 3) |

- **Cond C MCP calls:** `hierarchy(JsonPrimitive)`, `hierarchy(JsonElement)`, `find_invocations(JsonPrimitive, equals)`.
- **Reasoning & notes:**
  - Initially, Condition B failed `0/1` F2P because Stage 2 wrote `value instanceof BigInteger && other.value instanceof BigInteger` instead of `||` (truncating mixed `Integer(5)` vs. `BigInteger(2^64+5)` via `.longValue()`). Adding the repo-agnostic Stage-2 guideline to handle asymmetric mixed-type `instanceof` pairs resolved B on **Pass@1**.
  - Splitting `compile_passed` from `baseline_test_passed` eliminated the earlier misleading `Container Compile Pass: ❌ No` display — all 3 compiled cleanly, hit `baseline_test_passed = False` on `JsonPrimitiveTest.testEqualsIntegerAndBigInteger`, and still passed Stage 3 (`3/3` resolved!).

---

### 2.9 `google__gson-2479` — *`GsonBuilder` should throw for `Object` or `JsonElement`* ⚠️ Test-Message Exactness Artifact
- **Commit:** `4dfae77af3d5` | **Scope:** Single-file (`GsonBuilder.java`; gold patch also edited `UserGuide.md`, excluded from Java code files) | **Gold tests:** `2` F2P, `1` P2P
- **Cond B v4 facts:** `5,621 B` (`1` truncation)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 100% / 100% | Yes / Yes / `0.0` | 5 (5/0) | 29,471 / 10.2s | No / No (`0/2`, `0/1`, att 3) |
| B | 100% / 100% | Yes / Yes / `0.0` | 2 (2/0) | 12,571 / 8.9s | No / No (`0/2`, `0/1`, att 3) |
| C | 100% / **50%** | Yes / Yes / `0.0` | 17 (12/5) | 219,591 / 51.9s | No / No (`0/2`, `0/1`, att 3) |

- **Cond C MCP calls:** `find_invocations(GsonBuilder, registerTypeAdapter)`, `find_invocations(GsonBuilder, registerTypeHierarchyAdapter)`, `find_invocations(ObjectTypeAdapter, getFactory)`, `inspect_method(GsonBuilder, registerTypeHierarchyAdapter)`, `inspect_method(GsonBuilder, registerTypeAdapter)`.
- **Root cause (NOT a localization or logic failure):**
  - The gold `test_patch` strictly asserts:
    ```java
    final String ERROR_MESSAGE = "Cannot override built-in adapter for ";
    assertThat(e).hasMessageThat().isEqualTo(ERROR_MESSAGE + type);
    ```
  - The problem statement only says *"should throw an exception"* — `"Cannot override built-in adapter for "` never appears anywhere in the issue or base repository.
  - Both B and C implemented the **functionally exact fix** (`IllegalArgumentException` on `Object.class` and `JsonElement` subtypes in `registerTypeAdapter`, and `JsonElement` subtypes in `registerTypeHierarchyAdapter`).
  - Under strict zero-oracle `sanitized` feedback, `expected:` literals are properly stripped, so no honest run can guess the exact wording. *(The archived `pre_v4` run passed `2479` on Attempt 2 **only** because it used `verification_feedback_mode = "full"`, which leaked the expected message string; its `Pass@1` was `0/2` for all three conditions too.)*
- **Note:** Cond C also added `extras/.../GraphAdapterBuilder.java` (a caller of `registerTypeAdapter`) as a spurious file (`Precision = 50%`). **Intentionally NOT rerun:** under strict zero-oracle `sanitized` feedback, rerunning `2479` cannot legitimately recover the unstated exact string `"Cannot override built-in adapter for " + type`.
