# `google/gson` — Per-Task Analysis, Reasoning & Thesis Notes (`N = 9`)

> **Configuration:** `SootUp 4.0.0`, Condition B `FACTS_CACHE_SCHEMA_VERSION = 4` (`MAX_FACTS_CHARS = 13000`), final aligned `system_prompt` (`A: ee6874cf3e9c`, `B: 7aa75b82ec8c`, `C: 0d5848964b85`), `gpt-oss-120b` (`max_tool_iterations = 30`, `token_budget = 300000`), `--swebench-eval --verification-feedback sanitized`.
> **Uniformity:** **9/9** `google/gson` tasks verified on the exact final frozen `system_prompt`, `schema_version = 4`, `baseline_test_passed` key present, and `verification_feedback_mode = sanitized` (`1014, 1093, 1100, 2024, 2061, 2134, 2311, 2479` rerun on `2026-12-27` with `--refresh-facts`; `2158` already matched the final prompt).
> **Companion table:** [`google_gson_combined_condition_comparison.md`](google_gson_combined_condition_comparison.md).

---

## 1. Executive Summary (`N = 9`)

| Metric | Cond A (Source Only) | Cond B (Precomputed v4) | Cond C (Live MCP) | Archive (`pre_v4`, A / B / C) |
| :--- | :---: | :---: | :---: | :---: |
| **Mean File Recall** | 94.4% | **100.0%** | 94.4% | 88.9% / 100.0% / 100.0% |
| **Mean File Precision** | **100.0%** | **100.0%** | 94.4% | 100.0% / 100.0% / 94.4% |
| **Mean File F1-Score** | 96.3% | **100.0%** | 94.4% | — |
| **All Gold Files (`exact_file_match`, R=100%)** | 88.9% (8/9) | **100.0% (9/9)** | 88.9% (8/9) | 7/9 / 9/9 / 9/9 |
| **Strict Exact Set Match (R=100% & P=100%)** | 88.9% (8/9) | **100.0% (9/9)** | 88.9% (8/9) | — |
| **Method Hit Rate** | 66.7% (6/9) | 66.7% (6/9) | 66.7% (6/9) | — |
| **All Files + Fault Region (Method or ≤25L)** | 88.9% (8/9) | **100.0% (9/9)** | 88.9% (8/9) | 7/9 / 9/9 / 9/9 |
| **`Pass@1` (`Initial Resolved`, zero-oracle)** | 55.6% (5/9) | **66.7% (6/9)** | 55.6% (5/9) | 5/9 / 6/9 / 6/9 |
| **Final Resolved (`Verified@3`)** | 77.8% (7/9) | **88.9% (8/9)** | 77.8% (7/9) | 7/9 / 9/9\* / 9/9\* |
| **Avg Tool Calls (Src / MCP)** | 6.8 (6.8 / 0.0) | **5.4 (5.4 / 0.0)** | 11.7 (8.6 / 3.1) | 6.4 / 4.7 / 12.9 |
| **Avg Tokens / Latency** | **38,927 / 18.1s** | 49,258 / 19.8s | 126,774 / 31.5s | 42.8k / 48.2k / 139.1k |

*\*Archive `google__gson-2479` ran with `verification_feedback_mode = "full"` (leaking `expected: Cannot override built-in adapter for class java.lang.Object` on Attempt 2); its `Pass@1` was `0/2` for all three conditions.*

### Key Cross-Task Takeaways
1. **Rerunning the 8 older tasks on the final frozen prompt & harness dramatically improved Condition C precision:** On the prior `2026-12-24` prompt (`b99734d`), Condition C had `75.9%` Precision, `5/9 (55.6%)` Strict Exact Set Match, and `150.8k` avg tokens due to spurious callers (`Excluder`, `DefaultDateTypeAdapter`, `DateTypeAdapter`, `GraphAdapterBuilder`). On the final aligned prompt + `b4669ee` harness, **all 8 rerun tasks hit `100% / 100%` precision across A, B, and C**, lifting Condition C to **`94.4%` Precision, `94.4%` F1, `8/9 (88.9%)` Strict Exact Set Match, and `126.8k` avg tokens (-16.0%)**.
2. **Condition B stayed spotless on `google/gson`:** **`100.0%` Recall / `100.0%` Precision / `100.0%` F1 / `9/9` Strict Exact Set Match / `9/9` All Files + Fault Region**, fewest tool calls (`5.4` vs A's `6.8` and C's `11.7`), highest `Pass@1` (`6/9 = 66.7%`), and highest Final Resolved (`8/9 = 88.9%`).
3. **Aligned multi-file prompt lifted Condition A on `2061`, while `2158` remained the decisive SootUp differentiator:** With the identical `CRITICAL MULTI-FILE INSTRUCTION` block, Condition A now found both `JsonReader.java` and `JsonTreeReader.java` on `2061` (`100% / 100%`, `Pass@1 Yes`). On the harder `2158` task (anonymous inner adapters in `TypeAdapters.java` + `Gson.java`), **only Condition B** hit `100% / 100%` and `Pass@1` (`6/6` F2P, `4/4` P2P), while A stayed at `50%` (`4/6` F2P).
4. **Stage-2 vs. Stage-1 separation:** `google__gson-2311` (`compile_passed: True`, `baseline_test_passed: False`) recovered cleanly on Attempt 2 for all 3 conditions, while `google__gson-2479` (unstated exact exception string) stayed `0/2` F2P across all 3 under strict zero-oracle `sanitized` feedback despite `100% / 100%` localization and `0.0` line distance.

---

## 2. Task-by-Task Breakdown

### 2.1 `google__gson-1014` — *Bug when skipping a value while using `JsonTreeReader`*
- **Commit:** `7719e73a108c` | **Scope:** Single-file (`JsonTreeReader.java`) | **Gold tests:** `2` F2P, `0` P2P
- **Cond B v4 facts:** `10,919 B` (`8` truncations)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 100% / 100% | Yes / No / `0.0` | 9 (9/0) | 59,165 / 29.8s | **Yes / Yes** (`2/2`, `0/0`, att 1) |
| B | 100% / 100% | Yes / No / `0.0` | **5 (5/0)** | **38,724 / 23.2s** | **Yes / Yes** (`2/2`, `0/0`, att 1) |
| C | 100% / 100% | Yes / No / `0.0` | 12 (10/2) | 127,841 / 33.4s | **Yes / Yes** (`2/2`, `0/0`, att 1) |

- **Cond C MCP calls:** `sootup_hierarchy(JsonReader, skipValue)`, `sootup_find_invocations(*, skipValue)`.
- **Notes:** All 3 passed `2/2` F2P on **Pass@1** with **`100% / 100%`** precision (Cond C no longer over-included `Excluder.java`, and Cond B was cheapest at `5` calls / `38.7k` tokens).

---

### 2.2 `google__gson-1093` — *`JsonWriter#value(Number)` lenient vs. `value(double)`*
- **Commit:** `0aaef0fd1bb1` | **Scope:** Single-file (`JsonWriter.java`) | **Gold tests:** `1` F2P, `4` P2P
- **Cond B v4 facts:** `11,698 B` (`7` truncations)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 100% / 100% | Yes / Yes / `0.0` | **5 (5/0)** | **28,006** / 14.0s | **Yes / Yes** (`1/1`, `4/4`, att 1) |
| B | 100% / 100% | Yes / Yes / `0.0` | 6 (6/0) | 43,997 / **13.4s** | **Yes / Yes** (`1/1`, `4/4`, att 1) |
| C | 100% / 100% | Yes / Yes / `0.0` | 19 (15/4) | 260,016 / 37.8s | **Yes / Yes** (`1/1`, `4/4`, att 1) |

- **Cond C MCP calls:** `find_invocations(*, value, double)`, `find_invocations(JsonWriter, value, double)`, plus 2 further `find_invocations` checks.
- **Notes:** Clean triple `Pass@1` (`1/1`, `4/4`, `Method Hit: Yes`, `0.0` lines); Cond C verified overload callers and kept `100%` precision.

---

### 2.3 `google__gson-1100` — *`GsonBuilder().setDateFormat("yyyy-MM-dd").create().toJson` exception*
- **Commit:** `f0aa1118e9ef` | **Scope:** Single-file (`DefaultDateTypeAdapter.java`) | **Gold tests:** `1` F2P, `2` P2P
- **Cond B v4 facts:** `7,323 B` (`6` truncations)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 100% / 100% | Yes / No / `0.0` | 15 (15/0) | 101,149 / 30.8s | No / **Yes** (`1/1`, `2/2`, att 2) |
| B | 100% / 100% | Yes / No / `0.0` | **2 (2/0)** | **13,096 / 12.1s** | No / **Yes** (`1/1`, `2/2`, att 2) |
| C | 100% / 100% | Yes / No / `0.0` | 11 (10/1) | 132,052 / 37.3s | No / **Yes** (`1/1`, `2/2`, att 2) |

- **Cond C MCP calls:** `sootup_find_invocations(DefaultDateTypeAdapter, write)`.
- **Notes:** All 3 localized cleanly to `0.0` lines and recovered on Attempt 2 (`1/1`, `2/2`). **Condition B used just `2` calls / `13.1k` tokens (`7.7×` cheaper than A and `10.1×` cheaper than C!).**

---

### 2.4 `google__gson-2024` — *New `FieldNamingPolicy: UPPER_CASE_WITH_UNDERSCORES`*
- **Commit:** `16b42ff58050` | **Scope:** Single-file (`FieldNamingPolicy.java`) | **Gold tests:** `3` F2P, `0` P2P
- **Cond B v4 facts:** `8,702 B` (`5` truncations)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 100% / 100% | Yes / No / `13.0` | 6 (6/0) | 27,305 / **8.9s** | **Yes / Yes** (`3/3`, `0/0`, att 1) |
| B | 100% / 100% | Yes / No / **`3.0`** | **2 (2/0)** | **14,727** / 23.4s | **Yes / Yes** (`3/3`, `0/0`, att 1) |
| C | 100% / 100% | Yes / No / **`3.0`** | 7 (4/3) | 55,889 / 35.1s | **Yes / Yes** (`3/3`, `0/0`, att 1) |

- **Cond C MCP calls:** `hierarchy(FieldNamingStrategy)`, `find_invocations(FieldNamingStrategy, translateName)`, `inspect_method(ReflectiveTypeAdapterFactory, getFieldNames)`.
- **Notes:** Triple `Pass@1` (`3/3` F2P). Cond B used only `2` calls / `14.7k` tokens (`1.9×` cheaper than A) and landed 10 lines closer to the gold hunk (`3.0` vs `13.0`).

---

### 2.5 `google__gson-2061` — *`JsonReader.hasNext()` returns `true` at `END_DOCUMENT`*
- **Commit:** `be0a1f4ff74b` | **Scope:** Multi-file (`JsonReader.java`, `JsonTreeReader.java`) | **Gold tests:** `2` F2P, `4` P2P
- **Cond B v4 facts:** `10,390 B` (`7` truncations)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 100% / 100% | Yes / Yes / `0.0` | 9 (9/0) | 52,943 / **14.2s** | **Yes / Yes** (`2/2`, `4/4`, att 1) |
| B | 100% / 100% | Yes / Yes / `0.0` | **7 (7/0)** | **47,963** / 21.5s | **Yes / Yes** (`2/2`, `4/4`, att 1) |
| C | 100% / 100% | Yes / Yes / `0.0` | 10 (9/1) | 69,944 / **14.2s** | **Yes / Yes** (`2/2`, `4/4`, att 1) |

- **Cond C MCP calls:** `sootup_hierarchy(JsonReader)`.
- **Notes:** Under the aligned multi-file `system_prompt`, **Condition A now also discovered `JsonTreeReader.java`** (prior prompt stopped at `50%` recall / `1/2` F2P!). All 3 achieved `100% / 100%` and `Pass@1` (`2/2`, `4/4`), with **Condition B** using the fewest calls (`7`) and tokens (`48.0k`).

---

### 2.6 `google__gson-2134` — *`ISO8601Utils.parse()` accepts non-existent dates*
- **Commit:** `96ab171eb48d` | **Scope:** Single-file (`ISO8601Utils.java`) | **Gold tests:** `2` F2P, `1` P2P
- **Cond B v4 facts:** `8,167 B` (`3` truncations)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 100% / 100% | Yes / Yes / `0.0` | **3 (3/0)** | **15,570 / 11.8s** | **Yes / Yes** (`2/2`, `1/1`, att 1) |
| B | 100% / 100% | Yes / Yes / `0.0` | 4 (4/0) | 34,051 / 22.9s | **Yes / Yes** (`2/2`, `1/1`, att 1) |
| C | 100% / 100% | Yes / Yes / `0.0` | 7 (4/3) | 74,756 / 32.8s | **Yes / Yes** (`2/2`, `1/1`, att 1) |

- **Cond C MCP calls:** `find_invocations(ISO8601Utils, parse)`, `inspect_method(DateTypeAdapter, deserializeToDate)`, `inspect_method(DefaultDateTypeAdapter, deserializeToDate)`.
- **Notes:** Triple `Pass@1` (`2/2`, `1/1`). Huge precision win for Cond C vs. the old prompt: after inspecting both callers, it properly excluded them (`33%` → **`100%` precision**).

---

### 2.7 `google__gson-2158` — *Primitive type adapters don't perform numeric conversion* ⭐ Multi-file Cond B Win
- **Commit:** `796193d0326a` | **Scope:** Multi-file (`TypeAdapters.java`, `Gson.java`) | **Gold tests:** `6` F2P, `4` P2P
- **Cond B v4 facts:** `12,836 B` (`8` truncations) — **explicitly listed `Gson$1 (doubleAdapter)`, `Gson$2 (floatAdapter)`, and `Gson:409, 433 [JsonWriter.value]`**

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | **50%** / 100% | **No** / Yes / `0.0` | 6 (6/0) | 22,337 / 20.9s | No / No (`4/6`, `0/4`, att 3) |
| B | **100% / 100%** | **Yes / Yes / `0.0`** | 17 (17/0) | 214,810 / 32.1s | **Yes / Yes** (`6/6`, `4/4`, att 1) |
| C | **50%** / **50%** | **No** / Yes / `0.0` | 23 (13/10) | 280,723 / 46.1s | No / No (`0/6`, `0/4`, att 3) |

- **Notes:** Retained unchanged (already on the final frozen `system_prompt`). Even with the identical sibling-class rule, A stopped at `TypeAdapters.java` (`50%`, `4/6`), while **Condition B** hit `100% / 100%` and **`Pass@1` (`6/6`, `4/4`)**. Cond C inspected `Gson$1`/`Gson$2` via `sootup_inspect_method` yet dismissed them as *"for double/float. Not needed."* and kept `NumberTypeAdapter.java` (`50% / 50%`, `0/6`).

---

### 2.8 `google__gson-2311` — *`JsonPrimitive#equals` incorrect with `BigInteger`*
- **Commit:** `9f26679e7a96` | **Scope:** Single-file (`JsonPrimitive.java`) | **Gold tests:** `1` F2P, `2` P2P
- **Cond B v4 facts:** `5,594 B` (`4` truncations)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Compile / BaseTest | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| A | 100% / 100% | Yes / Yes / `0.0` | 3 (3/0) | **13,503** / 15.9s | **Yes** / No | No / **Yes** (`1/1`, `2/2`, att 2) |
| B | 100% / 100% | Yes / Yes / `0.0` | 3 (3/0) | 19,403 / **13.1s** | **Yes** / No | No / **Yes** (`1/1`, `2/2`, att 2) |
| C | 100% / 100% | Yes / Yes / `0.0` | 5 (4/1) | 35,058 / 19.2s | **Yes** / No | No / **Yes** (`1/1`, `2/2`, att 2) |

- **Cond C MCP calls:** `sootup_find_invocations(JsonPrimitive, equals)`.
- **Notes:** All 3 localized cleanly (`0.0` lines, `Method Hit: Yes`), compiled cleanly (`compile_passed = True`), failed `baseline_test_passed` on Attempt 1, and recovered on Attempt 2 (`1/1`, `2/2` across A/B/C). Cond C trimmed from `16` calls / `165.7k` tokens (old draw) down to **`5` calls / `35.1k` tokens**.

---

### 2.9 `google__gson-2479` — *`GsonBuilder` should throw for `Object` or `JsonElement`* ⚠️ Test-Message Exactness Artifact
- **Commit:** `4dfae77af3d5` | **Scope:** Single-file (`GsonBuilder.java`; gold patch also edited `UserGuide.md`, excluded from Java code files) | **Gold tests:** `2` F2P, `1` P2P
- **Cond B v4 facts:** `5,621 B` (`4` truncations)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 100% / 100% | Yes / Yes / `0.0` | 5 (5/0) | 30,365 / 17.1s | No / No (`0/2`, `0/1`, att 3) |
| B | 100% / 100% | Yes / Yes / `0.0` | **3 (3/0)** | **16,549 / 17.0s** | No / No (`0/2`, `0/1`, att 3) |
| C | 100% / 100% | Yes / Yes / `0.0` | 11 (8/3) | 104,689 / 27.2s | No / No (`0/2`, `0/1`, att 3) |

- **Cond C MCP calls:** `find_invocations(GsonBuilder, registerTypeAdapter)`, `inspect_method(GsonBuilder, registerTypeAdapter)`, `inspect_method(GsonBuilder, registerTypeHierarchyAdapter)`.
- **Notes:** Cond C cleaned up its prior spurious file (`GraphAdapterBuilder.java`), rising from `50%` → **`100%` precision** at half the tokens (`104.7k` vs `219.6k`). All 3 still scored `0/2` F2P solely because the gold test asserts the unstated exact message `"Cannot override built-in adapter for " + type`, which strict zero-oracle `sanitized` feedback properly redacts.
