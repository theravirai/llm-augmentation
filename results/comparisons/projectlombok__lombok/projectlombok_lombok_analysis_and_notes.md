# `projectlombok/lombok` — Per-Task Analysis, Reasoning & Thesis Notes (`N = 17`)

> **Configuration:** `SootUp 4.0.0`, Condition B `FACTS_CACHE_SCHEMA_VERSION = 4` (`MAX_FACTS_CHARS = 13000`, with JUnit/reflection stack-trace filtering), Condition C with `[Tools unlocked:]` + unread-file source verification, `SootUpAnalyzer` with ambiguous simple-name warnings (`eclipse/` vs `javac/` twins) & non-JDK call-graph priority, `gpt-oss-120b` (`max_tool_iterations = 30`, `token_budget = 300000`), `--swebench-eval --verification-feedback sanitized`.
> **Uniformity:** **17/17** `projectlombok/lombok` tasks verified at `schema_version = 4` on the current harness.
> **Companion table:** [`projectlombok_lombok_combined_condition_comparison.md`](projectlombok_lombok_combined_condition_comparison.md).

---

## 1. Executive Summary (`N = 17`)

| Metric | Cond A (Source Only) | Cond B (Precomputed v4) | Cond C (On-Demand MCP) |
| :--- | :---: | :---: | :---: |
| **Mean File Recall** | 64.2% | **74.5%** *(+10.3 pp)* | 72.1% *(+7.9 pp)* |
| **Mean File Precision** | 79.4% | **97.1%** *(+17.7 pp)* | 75.8% |
| **Mean File F1** | 67.8% | **79.2%** *(+11.4 pp)* | 69.5% *(+1.7 pp)* |
| **Exact File Match (Recall = 100%)** | 47.1% (8/17) | **58.8% (10/17)** | **58.8% (10/17)** |
| **Strict Exact Set Match (R=100% & P=100%)** | 41.2% (7/17) | **52.9% (9/17)** | 41.2% (7/17) |
| **Method Hit Rate** | 47.1% (8/17) | **52.9% (9/17)** | 41.2% (7/17) |
| **All Files + Fault Region (Method or ≤25L)** | 35.3% (6/17) | **41.2% (7/17)** | 35.3% (6/17) |
| **Avg Tool Calls (Src / MCP)** | 12.9 (12.9 / 0.0) | **10.9 (10.9 / 0.0)** | 15.5 (13.1 / 2.5) |
| **Avg Tokens / Latency** | 130,119 / 69.2s | **119,130 / 65.4s** | 219,164 / 85.7s |
| **Pass@1 (`Initial Resolved`, zero-oracle)** | 29.4% (5/17) | 29.4% (5/17) | 29.4% (5/17) |
| **Final Resolved (`Verified@3`)** | **47.1% (8/17)** | 29.4% (5/17) | 41.2% (7/17) |
| **F2P / P2P Passed** | 10/17 / 1008/1009 | 9/20 / 1553/1594 | 10/21 / 1888/1922 |

### Stratified Breakdown (`lombok`, by distinct `.java` file paths in gold patch)
| Subset | Metric | Cond A | Cond B (`v4`) | Cond C (MCP) |
| :--- | :--- | :---: | :---: | :---: |
| **Single-File (`N = 5`)**<br>*`2792, 3312, 3422, 3594, 3697`* | Mean Recall / Precision / F1 | 80.0% / 80.0% / 80.0% | **100.0% / 100.0% / 100.0%** | **100.0%** / 90.0% / 93.3% |
| | Exact File Match | 4/5 (80.0%) | **5/5 (100.0%)** | **5/5 (100.0%)** |
| | All Files + Fault Region | **4/5 (80.0%)** | **4/5 (80.0%)** | 2/5 (40.0%) |
| | Pass@1 / Final Resolved | 2/5 / 2/5 | 2/5 / 2/5 | 1/5 / 2/5 |
| | Avg Tokens | **106,645** | 150,721 | 194,176 |
| **Multi-File (`N = 12`)**<br>*`3009, 3042, 3052, 3215, 3326, 3350, 3371, 3479, 3486, 3571, 3602, 3674`* | Mean Recall / Precision / F1 | 57.6% / 79.2% / 62.8% | **63.9% / 95.8% / 70.6%** | 60.4% / 69.9% / 59.6% |
| | Exact File Match | 4/12 (33.3%) | **5/12 (41.7%)** | **5/12 (41.7%)** |
| | **All Files + Fault Region** | 2/12 (16.7%) | 3/12 (25.0%) | **4/12 (33.3%)** |
| | **Pass@1 (`Initial Resolved`)** | 3/12 (25.0%) | 3/12 (25.0%) | **4/12 (33.3%)** |
| | Final Resolved (`Verified@3`) | **6/12 (50.0%)** | 3/12 (25.0%) | 5/12 (41.7%) |
| | Avg Tokens | 139,899 | **105,967 (-24.3%)** | 229,576 |

### Cross-Repo Snapshot So Far (`gson + lucene + lombok`, `N = 35 / 43`)
- **All Completed (`N = 35`):** Mean Recall A `72.3%` / B `80.2%` / **C `80.4%`** · Mean Precision A `84.3%` / **B `92.9%`** / C `75.1%` · Mean F1 A `75.5%` / **B `83.0%`** / C `73.8%` · Exact Match (`R=100%`) A `21/35` / **B `25/35`** / **C `25/35`** · Strict Exact Set (`R=100% & P=100%`) A `20/35` / **B `24/35`** / C `18/35` · All Files + Fault Region A `18/35` / **B `21/35`** / C `19/35` · Pass@1 A `15/35` / **B `17/35`** / C `15/35` · Final A `20/35` / B `19/35` / **C `21/35`**.
- **Multi-File Only (`N = 15`):** Mean Recall A `55.4%` / **B `67.1%`** / C `61.0%` · Mean Precision A `83.3%` / **B `96.7%`** / C `68.6%` · Exact Match A `4/15 (26.7%)` / **B `7/15 (46.7%)`** / C `6/15 (40.0%)` · **All Files + Fault Region A `2/15 (13.3%)` / B `5/15 (33.3%)` / C `5/15 (33.3%)`** · **Pass@1 A `4/15 (26.7%)` / B `6/15 (40.0%)` / C `6/15 (40.0%)`** · Avg Tokens A `117.6k` / **B `108.0k`** / C `218.2k`.

### Key Cross-Task Takeaways & Methodology Caveats
1. **Both SootUp conditions clearly beat Condition A on Lombok localization:** On `N = 17`, **Condition B** led Recall (`+10.3 pp`), Precision (`+17.7 pp`!), F1 (`+11.4 pp`), Exact Match (`10/17` vs `8/17`), Method Hit (`9/17` vs `8/17`), and All Files + Fault Region (`7/17` vs `6/17`) — while using **8.5% fewer tokens (`119.1k` vs `130.1k`) and fewer tool calls (`10.9` vs `12.9`)** than Condition A! **Condition C** matched B on Exact Match (`10/17`) and led **multi-file** `All Files + Fault Region` (`4/12 = 33.3%` vs A's `2/12 = 16.7%`) and **multi-file** `Pass@1` (`4/12 = 33.3%` vs A & B's `3/12`).
2. **Textbook Push vs. Pull contrast:**
   - **Condition C (Pull / Live MCP)** dominated `3602` (3-file bytecode `ClassWriter.<init>(ClassReader)` discovered in **1 MCP call** → `100%` recall, `Pass@1 Yes`!), `3312` (`ExtensionMethod`, A `0%` → C `100%`, `Pass@1 Yes`!), and `3371` (`Pass@1 Yes` in half of A's tokens).
   - **Condition B (Push / AOT v4)** dominated `3571` (`25%` recall / `100%` prec / **`Pass@1 Yes` `2/2`**, while A & C both got `0%`!), `3479` (`100% / 100%` Exact Match, `Pass@1 Yes` in `53.8k` tok), and `3350` (`33% / 100%`, half the tokens of A & C).
3. **Methodology Caveat — Basename Matching in File Metrics:** The shared evaluator deduplicates gold/predicted paths by filename stem in Lombok's parallel `eclipse/` and `javac/` packages. As a result, `3009` (`HandleFieldDefaults`), `3215` (`HandleSuperBuilder`), `3371` (`HandleNonNull`), and `3674` (`HandleStandardException`) show `Scope: Single-file (1)` in the combined matrix even though each edits **2** distinct `.java` paths (`eclipse/...` and `javac/...`), and `3486` shows `Multi-file (4)` despite editing **6** distinct `.java` paths (4 unique basenames). All 35 completed tasks share this exact evaluator consistently; the stratified tables above use actual distinct `.java` path counts.
4. **Stage-3 Patch-Apply Footnote:** Four runs recorded `Patch failed to apply cleanly` (`0/0` F2P/P2P, unrelated to Stage-1 FL): `2792` Cond A, `3052` Cond A, `3215` Cond A, and `3486` Cond B. They are counted as `swebench_resolved = False` as recorded.
5. **Run-to-Run Metric Definition Note (`exact_file_match`):** Consistent with `metrics.py:186` and `docs/06_evaluation_and_metrics.md`, `exact_file_match` checks `Recall = 100%` (zero missed gold files) without requiring `Precision = 100%`. Both `Recall = 100%` and **Strict Exact Set Match (`R=100% & P=100%`)** are now reported side-by-side in the executive summary and generated combined tables (`scripts/generate_combined_report.py`).
6. **Stochastic Variance Note (`2792` / `3052` Cond C vs. `f87dffd`):** In the pre-rename `f87dffd` draw, Cond C scored `100%/100%` on `2792` (`113.9k` tok, stopped after `visitLocal`) and `100%/100%` on `3052` (`169.7k` tok, queried `sootup_find_invocations(HandleBuilder, generateDefaultProvider)`). In this uniform `schema_version = 4` rerun, Cond C over-included `JavacResolution.java` on `2792` (`100%/50%`) and probed `*.$default*` / `*.build` instead of `generateDefaultProvider` on `3052` (`50%/100%`, dropping `HandleSuperBuilder.java` even after reading it). Both kept the same Stage-3 F2P outcomes (`0/1` and `0/2`), and the full uniform rerun batch is retained without cherry-picking.

---

## 2. Task-by-Task Breakdown

### 2.1 `projectlombok__lombok-2792` — *`@val` raises "Type cannot be resolved" on generic code*
- **Commit:** `9b3e84717d30` | **Scope:** Single-file (`HandleVal.java`) | **Gold tests:** `1` F2P, `300` P2P
- **Cond B v4 facts:** `2,015 B` (`0` truncations)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 100% / 100% | Yes / Yes / `60.0` | 14 (14/0) | 114,197 / 42.3s | No / No (`0/0`, `0/0`, att 3)\* |
| B | 100% / 100% | Yes / Yes / `60.0` | **2 (2/0)** | **11,664 / 34.1s** | No / No (`0/1`, `300/300`, att 3) |
| C | 100% / **50%** | Yes / Yes / `113.0` | 19 (15/4) | 284,065 / 109.2s | No / No (`0/1`, `300/300`, att 3) |

- **Cond C MCP calls:** `hierarchy(HandleVal, handle)`, `inspect_method(javac.HandleVal, handle)`, `inspect_method(javac.HandleVal, visitLocal)`, `find_invocations(JavacResolution, resolveMethodMember)`.
- **Notes:** *\*Cond A hit `Patch failed to apply cleanly` (`0/0`).* Cond B nailed `HandleVal.java` in only **2 calls / 11.7k tokens** (10× cheaper than A!). All 3 hit `All Files + Fault Region: Yes` via `Method Hit`, yet Stage 2 couldn't solve the subtle generic resolution bug (`0/1` F2P, `300/300` P2P).

---

### 2.2 `projectlombok__lombok-3009` — *`lombok.fieldDefaults.default*` errors with records*
- **Commit:** `8bbac04478cb` | **Scope:** Multi-file (2 paths: `eclipse/.../HandleFieldDefaults.java`, `javac/.../HandleFieldDefaults.java`) | **Gold tests:** `1` F2P, `322` P2P
- **Cond B v4 facts:** `3,391 B` (`0` truncations)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 100% / 100% | Yes / No / `71.0` | 5 (5/0) | 27,496 / 37.9s | No / **Yes** (`1/1`, `322/322`, att 2) |
| B | 100% / 100% | Yes / No / `72.0` | 5 (5/0) | 33,509 / 38.1s | No / No (`1/1`, `321/322`, att 3) |
| C | 100% / 100% | Yes / No / `72.0` | 9 (8/1) | 96,801 / 60.5s | No / No (`1/1`, `321/322`, att 3) |

- **Cond C MCP calls:** `find_invocations(HandleFieldDefaults, generateFieldDefaultsForType)`.
- **Notes:** All 3 localized cleanly (`100% / 100%`) and **all 3 passed `1/1` F2P**. B and C regressed just **1 of 322** P2P tests (`321/322`), while A cleared all `322/322` on Attempt 2.

---

### 2.3 `projectlombok__lombok-3042` — *Annotation with array argument on generated constructor causes NPE*
- **Commit:** `5155060ddf48` | **Scope:** Multi-file (2 files: `EclipseHandlerUtil.java`, `JavacHandlerUtil.java`) | **Gold tests:** `1` F2P, `301` P2P
- **Cond B v4 facts:** `8,721 B` (`0` truncations)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 50% / **100%** | No / Yes / `0.0` | 12 (12/0) | 99,611 / 150.2s | **Yes / Yes** (`1/1`, `301/301`, att 1) |
| B | 50% / **100%** | No / Yes / `0.0` | **6 (6/0)** | **63,959 / 43.0s** | **Yes / Yes** (`1/1`, `301/301`, att 1) |
| C | 50% / 14% | No / Yes / `0.0` | 19 (16/3) | 343,717 / 105.2s | No / **Yes** (`1/1`, `301/301`, att 2) |

- **Cond C MCP calls:** `find_invocations(javac.JavacHandlerUtil, unboxAndRemoveAnnotationParameter)`, `inspect_method(javac.JavacHandlerUtil, unboxAndRemoveAnnotationParameter)` (×2).
- **Notes:** All 3 resolved (`1/1`, `301/301`); A & B passed on **Pass@1** (B used 36% fewer tokens and 3.5× less latency than A). All 3 found only 1 of the 2 twins (`JavacHandlerUtil.java` vs `EclipseHandlerUtil.java`).

---

### 2.4 `projectlombok__lombok-3052` — *`@Builder.Default` with Java 11 leads to wrong generic type*
- **Commit:** `ff7b1fbb438d` | **Scope:** Multi-file (2 files: `HandleBuilder.java`, `HandleSuperBuilder.java`) | **Gold tests:** `2` F2P, `302` P2P
- **Cond B v4 facts:** `2,830 B` (`1` truncation)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 50% / 100% | No / Yes / `0.0` | 11 (11/0) | 85,991 / 36.8s | No / No (`0/0`, `0/0`, att 3)\* |
| B | 50% / 100% | No / Yes / `0.0` | 10 (10/0) | 77,751 / 47.3s | No / No (`0/2`, `297/302`, att 3) |
| C | 50% / 100% | No / Yes / `0.0` | 20 (14/6) | 229,647 / 71.6s | No / No (`0/2`, `302/302`, att 3) |

- **Cond C MCP calls:** 6 wildcard `find_invocations('*', ...)` probes for `$default$foo` / `$default$` / `default$` / `build`.
- **Notes:** *\*Cond A hit `Patch failed to apply cleanly` (`0/0`).* All 3 matched `HandleBuilder.java` (`Method Hit: Yes`, `0.0` lines) and missed `HandleSuperBuilder.java`. Cond C preserved all `302/302` P2P tests (vs B's `297/302`).

---

### 2.5 `projectlombok__lombok-3215` — *`@SuperBuilder` compilation issue*
- **Commit:** `f090e50d0d5d` | **Scope:** Multi-file (2 paths: `eclipse/.../HandleSuperBuilder.java`, `javac/.../HandleSuperBuilder.java`) | **Gold tests:** `1` F2P, `311` P2P
- **Cond B v4 facts:** `9,436 B` (`1` truncation)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 100% / 100% | Yes / No / `466.0` | 17 (17/0) | 257,889 / 159.8s | No / No (`0/0`, `0/0`, att 3)\* |
| B | 100% / 100% | Yes / No / `474.0` | 14 (14/0) | **154,571 / 65.9s** | No / No (`0/1`, `282/311`, att 3) |
| C | 100% / 100% | Yes / No / **`0.0`** | 21 (19/2) | 297,021 / 96.0s | No / No (`0/1`, `282/311`, att 3) |

- **Cond C MCP calls:** `hierarchy(HandleSuperBuilder)`, `find_invocations(HandleSuperBuilder, generateNonclashingNameFor)`.
- **Notes:** *\*Cond A hit `Patch failed to apply cleanly` (`0/0`).* **Only Condition C nailed the exact fault line (`0.0` lines, `All Files + Fault Region: Yes`)** via `find_invocations(..., generateNonclashingNameFor)` — A (`466.0` lines) and B (`474.0` lines) missed by ~470 lines! Stage 2 still failed `0/1` F2P (`282/311` P2P) for both B and C.

---

### 2.6 `projectlombok__lombok-3312` — *`ExtensionMethod` transforms unrelated method call* ⭐ SootUp Win (Cond C Pass@1!)
- **Commit:** `b69ff85b9494` | **Scope:** Single-file (`HandleExtensionMethod.java`) | **Gold tests:** `1` F2P, `8` P2P
- **Cond B v4 facts:** `8,307 B` (`1` truncation)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | **0%** / 0% | No / No / `N/A` | 10 (10/0) | 82,410 / 91.5s | No / No (`0/1`, `8/8`, att 3) |
| B | **100% / 100%** | **Yes** / No / `55.0` | 8 (8/0) | 100,481 / 109.7s | No / No (`1/1`, `6/8`, att 3) |
| C | **100% / 100%** | **Yes** / No / `36.0` | 11 (9/2) | 117,173 / 101.3s | **Yes / Yes** (`1/1`, `8/8`, att 1) |

- **Cond C MCP calls:** `hierarchy(ExtensionMethod)`, `find_invocations(HandleExtensionMethod, handleMethodCall)`.
- **Notes:** **Clean dual SootUp win:** Condition A completely missed `HandleExtensionMethod.java` (`0%` recall, `0/1` F2P). **Both** B and C found `HandleExtensionMethod.java` (`100% / 100%`) and passed `1/1` F2P; **Condition C passed all `8/8` P2P on `Pass@1`**, while B broke 2/8 P2P tests.

---

### 2.7 `projectlombok__lombok-3326` — *`@UtilityClass` with generics produces NPE in Javac*
- **Commit:** `9e6f66c55720` | **Scope:** Multi-file (2 files: `HandleUtilityClass.java`, `src/stubs/.../Symbol.java`) | **Gold tests:** `1` F2P, `4` P2P
- **Cond B v4 facts:** `2,783 B` (`1` truncation)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 50% / 100% | No / Yes / `0.0` | 4 (4/0) | 30,927 / 36.2s | No / No (`1/1`, `3/4`, att 3) |
| B | 50% / 100% | No / Yes / `0.0` | 6 (6/0) | 55,158 / 43.3s | No / No (`0/1`, `1/4`, att 3) |
| C | 50% / 100% | No / Yes / `0.0` | 10 (7/3) | 101,600 / 71.0s | No / No (`1/1`, `3/4`, att 3) |

- **Cond C MCP calls:** `hierarchy(HandleUtilityClass)`, `hierarchy(eclipse.HandleUtilityClass)`, `find_invocations(javac.HandleUtilityClass, createPrivateDefaultConstructor)`.
- **Notes:** All 3 localized `HandleUtilityClass.java` (`0.0` lines, `Method Hit: Yes`) and missed the javac stub `src/stubs/com/sun/tools/javac/code/Symbol.java` (`50%` recall). A and C both passed `1/1` F2P and `3/4` P2P.

---

### 2.8 `projectlombok__lombok-3350` — *`[FEATURE]` Support Jakarta Nonnull/Nullable annotations*
- **Commit:** `984cd1d5cf0a` | **Scope:** Multi-file (3 files: `ConfigurationKeys.java`, `NullAnnotationLibrary.java`, `HandlerUtil.java`) | **Gold tests:** `1` F2P, `2` P2P
- **Cond B v4 facts:** `2,825 B` (`1` truncation)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 0% / 0% | No / No / `N/A` | 28 (28/0) | 333,510 / 69.2s | No / No (`0/1`, `2/2`, att 3) |
| B | **33% / 100%** | No / No / **`22.0`** | **16 (16/0)** | **169,380 / 63.6s** | No / No (`0/1`, `2/2`, att 3) |
| C | 0% / 0% | No / No / `N/A` | 19 (18/1) | 335,706 / 83.6s | No / No (`0/1`, `2/2`, att 3) |

- **Cond C MCP calls:** `hierarchy(HandleBuilder)` *(triggered both the ambiguous simple-name warning for `eclipse`/`javac` `HandleBuilder` AND `[Tools unlocked:]`!)*.
- **Notes:** Diagnostic task that uncovered 3 harness bugs (`b4669ee`). Because it is a `[FEATURE]` request adding `"jakarta.annotation.Nullable"` to hardcoded lists in `HandlerUtil.java:103,161` while framing the report around `@Builder`/`first()`, A and C spent the budget inside `HandleBuilder.java`. **Only Condition B localized `HandlerUtil.java` (`33%` recall, `100%` precision, `22.0` lines away, half the tokens of A and C).**

---

### 2.9 `projectlombok__lombok-3371` — *`@NonNull` on a primitive array field on a record isn't working* ⭐ Cond C Pass@1 Win
- **Commit:** `13642eb896ae` | **Scope:** Multi-file (2 paths: `eclipse/.../HandleNonNull.java`, `javac/.../HandleNonNull.java`) | **Gold tests:** `1` F2P, `2` P2P
- **Cond B v4 facts:** `3,933 B` (`1` truncation)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 100% / 100% | Yes / No / `0.0` | 20 (20/0) | 240,028 / 89.2s | No / **Yes** (`1/1`, `2/2`, att 2) |
| B | 100% / 100% | Yes / No / `0.0` | 12 (12/0) | 121,546 / 88.8s | No / No (`0/1`, `1/2`, att 3) |
| C | 100% / 100% | Yes / **Yes** / `0.0` | **11 (10/1)** | **116,797 / 47.8s** | **Yes / Yes** (`1/1`, `2/2`, att 1) |

- **Cond C MCP calls:** `find_invocations(javac.HandleNonNull, addNullCheckIfNeeded)`.
- **Notes:** **Condition C won on every metric:** only one to hit `Method Hit: Yes`, **Pass@1 (`1/1`, `2/2`)**, lowest calls (`11`), lowest tokens (`116.8k`, **half of A's `240.0k`**), and lowest latency (`47.8s`).

---

### 2.10 `projectlombok__lombok-3422` — *`@Helper` fails directly inside a method's body*
- **Commit:** `dbd6ad41df78` | **Scope:** Single-file (`HandleHelper.java`) | **Gold tests:** `1` F2P, `1` P2P
- **Cond B v4 facts:** `11,922 B` (`2` truncations)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 100% / 100% | Yes / No / `0.0` | 4 (4/0) | **20,858 / 22.6s** | **Yes / Yes** (`1/1`, `1/1`, att 1) |
| B | 100% / 100% | Yes / No / `0.0` | 6 (6/0) | 52,958 / 42.4s | **Yes / Yes** (`1/1`, `1/1`, att 1) |
| C | 100% / 100% | Yes / No / `0.0` | 8 (6/2) | 87,366 / 83.4s | No / **Yes** (`1/1`, `1/1`, att 3) |

- **Cond C MCP calls:** `hierarchy(HandleHelper)`, `find_invocations(javac.HandleHelper, handle)`.
- **Notes:** Clean single-file bug; all 3 nailed `100% / 100%`, `0.0` lines, and resolved (`1/1`, `1/1`). A & B passed on **Pass@1**; C resolved on Attempt 3.

---

### 2.11 `projectlombok__lombok-3479` — *`@ExtensionMethod` on records* ⭐ Cond B Multi-File Win
- **Commit:** `8e55a957589c` | **Scope:** Multi-file (2 files: `HandleExtensionMethod.java`, `JavacHandlerUtil.java`) | **Gold tests:** `1` F2P, `2` P2P
- **Cond B v4 facts:** `2,828 B` (`1` truncation)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 50% / 100% | No / Yes / `0.0` | 10 (10/0) | 58,701 / 43.0s | **Yes / Yes** (`1/1`, `2/2`, att 1) |
| B | **100% / 100%** | **Yes / Yes / `0.0`** | **8 (8/0)** | **53,767 / 41.7s** | **Yes / Yes** (`1/1`, `2/2`, att 1) |
| C | 50% / 100% | No / Yes / `0.0` | 10 (8/2) | 104,692 / 35.6s | **Yes / Yes** (`1/1`, `2/2`, att 1) |

- **Cond C MCP calls:** `hierarchy(JavacHandlerUtil)`, `find_invocations(JavacHandlerUtil, isClassOrEnumOrInterface)`.
- **Notes:** All 3 passed on **Pass@1** (`1/1`, `2/2`), and **only Condition B got both `HandleExtensionMethod.java` and `JavacHandlerUtil.java` (`100% / 100%`, `All Files + Fault Region: Yes`, fewest tokens `53.8k`!)**.

---

### 2.12 `projectlombok__lombok-3486` — *`@SuperBuilder` does not generate Javadoc*
- **Commit:** `28e5ddb075b6` | **Scope:** Multi-file (6 paths / 4 unique basenames: `EclipseHandlerUtil`, `JavacHandlerUtil`, `eclipse`/`javac` `HandleBuilder`, `eclipse`/`javac` `HandleSuperBuilder`) | **Gold tests:** `1` F2P, `328` P2P
- **Cond B v4 facts:** `2,746 B` (`1` truncation)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 25% / 100% | No / Yes / `0.0` | 17 (17/0) | 193,455 / 37.9s | **Yes / Yes** (`1/1`, `328/328`, att 1) |
| B | 25% / 100% | No / Yes / `0.0` | 22 (22/0) | 257,664 / 78.1s | No / No (`0/0`, `0/0`, att 3)\* |
| C | 25% / 100% | No / Yes / `0.0` | 21 (14/7) | 345,673 / 119.2s | **Yes / Yes** (`1/1`, `328/328`, att 1) |

- **Cond C MCP calls:** `hierarchy(HandleBuilder)`, `inspect_method(HandleBuilder, generateBuilderMethod / makePrefixedSetterMethodForBuilder / copyJavadocFromParam)`, `find_invocations(JavacHandlerUtil, copyJavadoc)`, `inspect_method(JavacHandlerUtil, copyJavadoc)`.
- **Notes:** *\*Cond B hit `Patch failed to apply cleanly` (`0/0`).* A and C both localized `HandleBuilder.java` (`0.0` lines, `Method Hit: Yes`) and passed `1/1` F2P + all `328/328` P2P on **Pass@1**.

---

### 2.13 `projectlombok__lombok-3571` — *`@Builder` requires nested record to be explicitly static* ⭐ Cond B Pass@1 Win
- **Commit:** `55f3a0290995` | **Scope:** Multi-file (4 files: `EclipseNode.java`, `EclipseHandlerUtil.java`, `JavacNode.java`, `JavacHandlerUtil.java`) | **Gold tests:** `2` F2P, `2` P2P
- **Cond B v4 facts:** `2,747 B` (`1` truncation)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 0% / 0% | No / No / `N/A` | 15 (15/0) | 122,008 / 56.2s | No / No (`0/2`, `2/2`, att 3) |
| B | **25% / 100%** | No / **Yes** / **`0.0`** | **12 (12/0)** | **120,376 / 38.5s** | **Yes / Yes** (`2/2`, `2/2`, att 1) |
| C | 0% / 0% | No / No / `N/A` | 24 (22/2) | 322,484 / 92.5s | No / No (`0/2`, `1/2`, att 3) |

- **Cond C MCP calls:** `hierarchy(HandleBuilder)`, `find_invocations(JavacHandlerUtil, copyTypeParams)`.
- **Notes:** **Clean repeat win for Condition B** (identical to the earlier `v7` draw!): A & C both got stuck in `HandleBuilder.java` (`0%` recall, `0/2` F2P), while **Condition B found `JavacHandlerUtil.java` (`Method Hit: Yes`, `0.0` lines, fewest tokens `120.4k`, fastest `38.5s`) and passed `2/2` F2P + `2/2` P2P on `Pass@1`!**

---

### 2.14 `projectlombok__lombok-3594` — *`@SuperBuilder` + annotation on generic type: wrong number of type arguments*
- **Commit:** `2773ed5943f3` | **Scope:** Single-file (`HandleSuperBuilder.java`) | **Gold tests:** `1` F2P, `2` P2P
- **Cond B v4 facts:** `3,623 B` (`0` truncations)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 100% / 100% | Yes / Yes / `0.0` | 17 (17/0) | 193,868 / 73.0s | No / No (`0/1`, `2/2`, att 3) |
| B | 100% / 100% | Yes / Yes / `0.0` | 22 (22/0) | 280,597 / 99.2s | No / No (`0/1`, `2/2`, att 3) |
| C | 100% / 100% | Yes / No / `597.0` | 19 (17/2) | 329,039 / 96.0s | No / No (`0/1`, `0/2`, att 3) |

- **Cond C MCP calls:** `hierarchy(lombok.experimental.SuperBuilder)`, `find_invocations(JavacHandlerUtil, namePlusTypeParamsToTypeReference)`.
- **Notes:** All 3 localized `HandleSuperBuilder.java` (`100% / 100%`); A & B nailed `Method Hit: Yes` / `0.0` lines (`All Files + Fault Region: Yes`), while C landed 597 lines away. Hard Javac AST patch — all 3 stayed `0/1` F2P.

---

### 2.15 `projectlombok__lombok-3602` — *`@SneakyThrows` leaves traces to lombok in class files* ⭐ Headline Cond C Push-vs-Pull Win
- **Commit:** `f3a4b1b4151a` | **Scope:** Multi-file (3 files: `FixedClassWriter.java`, `PreventNullAnalysisRemover.java`, `SneakyThrowsRemover.java`) | **Gold tests:** `2` F2P, `0` P2P
- **Cond B v4 facts:** `11,375 B` (`0` truncations)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 67% / **100%** | No / No / `0.0` | 6 (6/0) | 37,745 / 22.6s | No / **Yes** (`2/2`, `0/0`, att 3) |
| B | 33% / **100%** | No / No / `0.0` | 7 (7/0) | 69,943 / 41.6s | No / No (`1/2`, `0/0`, att 3) |
| C | **100%** / 75% | **Yes** / No / `0.0` | 8 (7/1) | 87,341 / 58.5s | **Yes / Yes** (`2/2`, `0/0`, att 1) |

- **Cond C MCP calls:** `find_invocations(org.objectweb.asm.ClassWriter, <init>, signature_filter=ClassReader)`.
- **Notes:** **Cleanest Push-vs-Pull example in the entire thesis.** Condition B (Push) could only query keywords visible in the issue (`lombok.Lombok.sneakyThrow`, `HandleSneakyThrows`) and missed `FixedClassWriter` and `PreventNullAnalysisRemover` (`33%`, failed `1/2`). Condition C (Pull) read `SneakyThrowsRemover.java` first, recognized `new ClassWriter(reader, 0)` as the root-cause API, fired **one MCP call**, received all 4 containers (`AsmUtil`, `FixedClassWriter`, `PreventNullAnalysisRemover`, `SneakyThrowsRemover`), read the companions right after `[Tools unlocked:]`, and solved **`2/2` F2P on `Pass@1`** (`8` calls, `87.3k` tokens). *(Spurious file: `AsmUtil.java`, `Precision = 75%`.)*

---

### 2.16 `projectlombok__lombok-3674` — *`@StandardException` + `@AllArgsConstructor` creates ambiguous constructor*
- **Commit:** `c61a404b410b` | **Scope:** Multi-file (2 paths: `eclipse/.../HandleStandardException.java`, `javac/.../HandleStandardException.java`) | **Gold tests:** `2` F2P, `1` P2P
- **Cond B v4 facts:** `2,675 B` (`0` truncations)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 100% / 50% | Yes / No / `18.0` | 16 (16/0) | 191,431 / 150.2s | No / No (`0/2`, `1/1`, att 3) |
| B | 100% / 50% | Yes / No / `17.0` | **9 (9/0)** | **93,975 / 85.9s** | No / No (`0/2`, `1/1`, att 3) |
| C | 100% / 50% | Yes / No / `17.0` | 22 (20/2) | 373,435 / 152.7s | No / No (`0/2`, `1/1`, att 3) |

- **Cond C MCP calls:** `hierarchy(StandardException)`, `find_invocations(HandleConstructor, generateConstructor)`.
- **Notes:** All 3 localized `HandleStandardException.java` within `17–18` lines (`All Files + Fault Region: Yes`, `Precision = 50%` from also flagging `HandleConstructor`). **Condition B used half the tokens of A and 4× fewer than C (`94.0k`).** All 3 failed `0/2` F2P (`1/1` P2P).

---

### 2.17 `projectlombok__lombok-3697` — *`@SuperBuilder` fails when binding generics to an array*
- **Commit:** `fdafa9a0a690` | **Scope:** Single-file (`HandleSuperBuilder.java`) | **Gold tests:** `1` F2P, `34` P2P
- **Cond B v4 facts:** `8,374 B` (`0` truncations)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 100% / 100% | Yes / Yes / `1.0` | 13 (13/0) | 121,891 / 57.1s | **Yes / Yes** (`1/1`, `34/34`, att 1) |
| B | 100% / 100% | Yes / Yes / `2.0` | 21 (21/0) | 307,905 / 151.1s | **Yes / Yes** (`1/1`, `34/34`, att 1) |
| C | 100% / 100% | Yes / No / `154.0` | 13 (12/1) | 153,238 / 72.2s | No / No (`0/1`, `34/34`, att 3) |

- **Cond C MCP calls:** `find_invocations(HandleBuilder, namePlusTypeParamsToTypeReference)`.
- **Notes:** All 3 nailed `HandleSuperBuilder.java` (`100% / 100%`). A (`1.0` line) and B (`2.0` lines) hit `Method Hit: Yes` and resolved `1/1` F2P + `34/34` P2P on **Pass@1**; C landed 154 lines away (`0/1` F2P, `34/34` P2P).
