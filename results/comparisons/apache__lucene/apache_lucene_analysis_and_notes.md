# `apache/lucene` — Per-Task Analysis, Reasoning & Thesis Notes (`N = 9`)

> **Configuration:** `SootUp 4.0.0`, Condition B `FACTS_CACHE_SCHEMA_VERSION = 4` (`MAX_FACTS_CHARS = 13000`, with JUnit/reflection stack-trace filtering), `gpt-oss-120b` (`max_tool_iterations = 30`, `token_budget = 300000`), `--swebench-eval --verification-feedback sanitized`.
> **Companion table:** [`apache_lucene_combined_condition_comparison.md`](apache_lucene_combined_condition_comparison.md).
> **Uniformity:** All 9/9 `apache/lucene` tasks ran under `FACTS_CACHE_SCHEMA_VERSION = 4` with aligned prompts and `baseline_test_passed` separation.

---

## 1. Executive Summary (`N = 9`)

| Metric | Cond A (Source Only) | Cond B (Precomputed v4) | Cond C (Live MCP) |
| :--- | :---: | :---: | :---: |
| **Mean File Recall** | 71.1% | 71.1% | **82.2%** |
| **Mean File Precision** | **77.8%** | **77.8%** | 73.0% |
| **Mean File F1** | 73.0% | 73.0% | **74.3%** |
| **Exact File Match** | 66.7% (6/9) | 66.7% (6/9) | **77.8% (7/9)** |
| **Method Hit Rate** | 44.4% (4/9) | **55.6% (5/9)** | **55.6% (5/9)** |
| **All Files + Fault Region (Method or ≤25L)** | 55.6% (5/9) | 55.6% (5/9) | 55.6% (5/9) |
| **Pass@1 (`Initial Resolved`, zero-oracle)** | 55.6% (5/9) | 55.6% (5/9) | 55.6% (5/9) |
| **Final Resolved (`Verified@3`)** | 66.7% (6/9) | 66.7% (6/9) | **77.8% (7/9)** |
| **F2P / P2P Passed** | 6/9 / 216/216 | 6/9 / 216/216 | **7/9 / 216/216** |
| **Avg Tool Calls (Src / MCP)** | 10.1 (10.1 / 0.0) | **9.0 (9.0 / 0.0)** | 17.8 (14.3 / 3.4) |
| **Avg Tokens / Latency** | **96,614 / 28.8s** | 115,131 / 48.5s | 221,642 / 77.6s |

### Key Cross-Task Takeaways
1. **Why SootUp doesn't look dramatic in `apache/lucene` blended averages:** **8 of 9 `apache/lucene` tasks are single-file Java patches** (`11760`, `12022`, `12196`, `12212`, `12626`, `13170`, `13494`, `13704`). Across the full 43-task thesis benchmark, **27/43 (62.8%) are single-file** and **12 of the 16 multi-file tasks (75.0%) are in `projectlombok/lombok`**. `google/gson` + `apache/lucene` together contain only **3** multi-file tasks (`gson-2061`, `gson-2158`, `lucene-13301`).
2. **Condition C still led `apache/lucene` overall:** Even on a single-file-heavy suite, **Condition C (On-Demand MCP)** outperformed both A and B on **Mean File Recall (`82.2%` vs `71.1%`)**, **Mean F1 (`74.3%` vs `73.0%`)**, **Exact File Match (`7/9` vs `6/9`)**, and **Final SWE-bench Resolved (`7/9` vs `6/9`)**:
   - **`apache__lucene-13494`:** Cond C **resolved** `1/1` F2P / `8/8` P2P (Attempt 2) while A (`34.0` lines off) and B (`0.0` lines) both stayed `0/1`.
   - **`apache__lucene-13704`:** Cond C **found `GeoEncodingUtils.java` (`100%` recall)** while A and B both got `0%` recall (and Cond C used *fewer* tokens: `323.7k` vs `354.1k` / `351.6k`).
3. **Condition B excelled on token efficiency for targeted single-file bugs:** On `11760` (`5` calls / `31.0k` tokens vs A's `55.7k`), `12196` (`3` calls / `20.2k` tokens vs A's `38.5k`), and `12626` (`3` calls / `20.9k` tokens vs A's `46.3k`), AOT facts cut exploration roughly in half while keeping `100%` precision and matching resolution.
4. **Why stack-trace filtering mattered on `13301`:** Removing JUnit/reflection frames (`org.junit.Assert`, `Method.invoke`, `testEqualsAndHashCode`) cleaned up Condition B's facts from noisy reflection blasts to `XYGeometry` (5 subclasses) + `Geometry` (12 subclasses), lifting Condition B Precision from `67%` → **`100%`**.
5. **Limits of static analysis surfaced cleanly:** On `13301`, `Rectangle2D` implements `Component2D` outside the `Geometry` hierarchy, and the bug is a `==` vs `Float/Double.compare` operator issue (`*.equals` matches `1,165` sites across `478` files). On `12022`, all 3 conditions got distracted by `GeoPolygonFactory` / `Tessellator` instead of `ShapeField.java` (`0%` recall).

---

## 2. Task-by-Task Breakdown

### 2.1 `apache__lucene-11760` — *`IntervalBuilder.NO_INTERVALS` returns wrong `docId` when unpositioned*
- **Commit:** `0ea803561234` | **Scope:** Single-file (`IntervalBuilder.java`) | **Gold tests:** `1` F2P, `11` P2P
- **Cond B v4 facts:** `3,446 B` (`0` truncations)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 100% / 100% | Yes / Yes / `0.0` | 9 (9/0) | 55,744 / 42.0s | No / **Yes** (`1/1`, `11/11`, att 2) |
| B | 100% / 100% | Yes / Yes / `0.0` | **5 (5/0)** | **30,985 / 46.9s** | No / **Yes** (`1/1`, `11/11`, att 2) |
| C | 100% / 100% | Yes / Yes / `0.0` | 21 (18/3) | 342,606 / 87.0s | No / **Yes** (`1/1`, `11/11`, att 2) |

- **Cond C MCP calls:** `find_invocations(IntervalsSource, intervals)`, `find_invocations(IntervalIterator, docID)`, `find_invocations(IntervalBuilder, NO_INTERVALS)`.
- **Reasoning & notes:** All three localized `IntervalBuilder.java` to `0.0` lines and resolved on Attempt 2 (`1/1` F2P, `11/11` P2P). **Cond B used almost half the calls and tokens of Cond A** (`5` / `31.0k` vs `9` / `55.7k`). Cond C ran 3 targeted MCP calls (hitting the `300k` token budget while verifying `ConjunctionUtils` / `ConjunctionDISI`), excluded all companion files (`Precision = 100%`), and resolved cleanly on Attempt 2 (down from Attempt 3 in the pre-v4 run).

---

### 2.2 `apache__lucene-12022` — *Very flat polygons give incorrect `contains` result*
- **Commit:** `11f2bc205652` | **Scope:** Single-file (`ShapeField.java`; gold patch also updated `CHANGES.txt`) | **Gold tests:** `1` F2P, `23` P2P
- **Cond B v4 facts:** `4,770 B` (`0` truncations)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | **0%** / 0% | No / No / `N/A` | 25 (25/0) | 269,772 / 68.6s | No / No (`0/1`, `23/23`, att 3) |
| B | **0%** / 0% | No / No / `N/A` | 21 (21/0) | 344,187 / 49.3s | No / No (`0/1`, `23/23`, att 3) |
| C | **0%** / 0% | No / No / `N/A` | 30 (25/5) | 302,673 / 75.8s | No / No (`0/1`, `23/23`, att 3) |

- **Cond C MCP calls:** `hierarchy(GeoPolygonFactory)`, `find_invocations(GeoPolygonFactory, makeGeoPolygon)`, `inspect_method(GeoPolygonFactory, makeGeoPolygon / generateGeoPolygon / buildPolygonShape)`.
- **Reasoning & notes:** The issue described polygon triangle simplification in prose without naming `ShapeField.java` or any class/method. All 3 conditions chased the wrong module/classes (`GeoPolygonFactory.java` in A and C, `Tessellator.java` in B) and hit the token/iteration budget. *(An earlier attempt in `task-1064` hit a transient Docker/Gradle failure; rerun with the verified immutable cache resolved compilation and ran all 3 cleanly.)*

---

### 2.3 `apache__lucene-12196` — *Slop is missing when boost is passed to `MultiFieldQueryParser`*
- **Commit:** `0651d25713dd` | **Scope:** Single-file (`MultiFieldQueryParser.java`; gold patch also updated `CHANGES.txt`) | **Gold tests:** `1` F2P, `11` P2P
- **Cond B v4 facts:** `4,385 B` (`0` truncations)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 100% / 100% | Yes / No / `24.0` | 6 (6/0) | 38,457 / 26.0s | **Yes / Yes** (`1/1`, `11/11`, att 1) |
| B | 100% / 100% | Yes / No / `27.0` | **3 (3/0)** | **20,232 / 43.4s** | **Yes / Yes** (`1/1`, `11/11`, att 1) |
| C | 100% / 100% | Yes / No / `26.0` | 7 (5/2) | 54,591 / 48.8s | **Yes / Yes** (`1/1`, `11/11`, att 1) |

- **Cond C MCP calls:** `hierarchy(MultiFieldQueryParser)`, `find_invocations(MultiFieldQueryParser, getFieldQuery)`.
- **Reasoning & notes:** Classic order-of-operations bug (wrapping in `BoostQuery` before calling `applySlop`). All 3 resolved on **Pass@1 (`1/1`, `11/11`)**. Notably, **Cond B used half the calls and tokens of Cond A** (`3` / `20.2k` vs `6` / `38.5k`). Cond B (`27.0` lines) and Cond C (`26.0` lines) landed just 1–2 lines outside the `≤25L` window threshold for `All Files + Fault Region`, while A landed at `24.0` lines. *(Rerun cleanly after a transient Docker/Gradle failure in `task-1064`.)*

---

### 2.4 `apache__lucene-12212` — *Searches via `DrillSideways` may miss documents*
- **Commit:** `b84b360f588c` | **Scope:** Single-file (`DrillSidewaysScorer.java`) | **Gold tests:** `1` F2P, `10` P2P
- **Cond B v4 facts:** `12,389 B` (`0` truncations)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 100% / 100% | Yes / Yes / `0.0` | 4 (4/0) | 22,887 / 14.5s | **Yes / Yes** (`1/1`, `10/10`, att 1) |
| B | 100% / 100% | Yes / Yes / `0.0` | 5 (5/0) | 44,543 / 38.1s | **Yes / Yes** (`1/1`, `10/10`, att 1) |
| C | 100% / 100% | Yes / Yes / `0.0` | 14 (12/2) | 199,616 / 69.0s | **Yes / Yes** (`1/1`, `10/10`, att 1) |

- **Cond C MCP calls:** `hierarchy(DrillSidewaysScorer)`, `find_invocations(target_method='nextDoc', signature_filter='DocIdSetIterator')`.
- **Reasoning & notes:** The issue named the exact file, method, line, and replacement (`baseApproximation.nextDoc()`). All 3 achieved perfection (`100% / 100%`, `0.0` lines, `Pass@1`). Cond C inspected 4 companion callers (`Lucene95HnswVectorsWriter`, `LatLonPointDistanceFeatureQuery`, `LongDistanceFeatureQuery`, `SpatialQuery`) and correctly excluded all 4 (`Precision = 100%`).

---

### 2.5 `apache__lucene-12626` — *`segmentInfos.replace()` doesn't set `userData`*
- **Commit:** `de820b67cc6d` | **Scope:** Single-file (`SegmentInfos.java`; gold patch also updated `CHANGES.txt`) | **Gold tests:** `1` F2P, `106` P2P
- **Cond B v4 facts:** `11,795 B` (`2` truncations)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 100% / 100% | Yes / No / `0.0` | 8 (8/0) | 46,323 / 22.2s | **Yes / Yes** (`1/1`, `106/106`, att 1) |
| B | 100% / 100% | Yes / No / `0.0` | **3 (3/0)** | **20,872 / 38.7s** | **Yes / Yes** (`1/1`, `106/106`, att 1) |
| C | 100% / 100% | Yes / No / `0.0` | 17 (14/3) | 159,794 / 65.4s | **Yes / Yes** (`1/1`, `106/106`, att 1) |

- **Cond C MCP calls:** `find_invocations(SegmentInfos, replace)`, `hierarchy(SegmentInfos)`, `find_allocations(SegmentInfos)`.
- **Reasoning & notes:** All 3 passed `1/1` F2P and all `106/106` P2P tests on **Pass@1**. **Cond B was again the leanest** (`3` calls / `20.9k` tokens vs A's `8` / `46.3k` and C's `17` / `159.8k`).

---

### 2.6 `apache__lucene-13170` — *`ArrayIndexOutOfBoundsException` in `OpenNLPSentenceBreakIterator`*
- **Commit:** `3f4413567d2d` | **Scope:** Single-file (`OpenNLPSentenceBreakIterator.java`) | **Gold tests:** `1` F2P, `8` P2P
- **Cond B v4 facts:** `2,952 B` (`0` truncations)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 100% / 100% | Yes / Yes / `0.0` | 3 (3/0) | 13,356 / 16.8s | **Yes / Yes** (`1/1`, `8/8`, att 1) |
| B | 100% / 100% | Yes / Yes / `0.0` | 4 (4/0) | 21,914 / 47.9s | **Yes / Yes** (`1/1`, `8/8`, att 1) |
| C | 100% / 100% | Yes / Yes / `0.0` | 12 (10/2) | 117,564 / 65.1s | **Yes / Yes** (`1/1`, `8/8`, att 1) |

- **Cond C MCP calls:** `find_invocations(OpenNLPSentenceBreakIterator, preceding)`, `find_allocations(OpenNLPSentenceBreakIterator)`.
- **Reasoning & notes:** Clean single-file bug; all 3 nailed `100% / 100%`, `Method Hit: Yes`, `0.0` lines, and **Pass@1 (`1/1`, `8/8`)**.

---

### 2.7 `apache__lucene-13301` — *Reproducible failure in `TestXYPoint.testEqualsAndHashCode`* ⚠️ Multi-file Test-Masking Case
- **Commit:** `0345fcabb3ce` | **Scope:** Multi-file (`5` files: `Circle`, `Point`, `Rectangle2D`, `XYCircle`, `XYPoint`) | **Gold tests:** `1` F2P (`TestXYPoint`), `0` P2P
- **Cond B v4 facts:** `8,835 B` (`0` truncations, after JUnit/reflection stack-trace filtering) — explicitly surfaced `XYGeometry` (5 subclasses) and `Geometry` (12 subclasses, including `Point` & `Circle`)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 40% / **100%** | No / Yes / `0.0` | 8 (8/0) | 41,146 / 21.7s | **Yes / Yes** (`1/1`, `0/0`, att 1) |
| B | 40% / **100%** | No / Yes / `0.0` | 11 (11/0) | 106,580 / 51.4s | **Yes / Yes** (`1/1`, `0/0`, att 1) |
| C | 40% / 40% | No / Yes / `0.0` | 16 (13/3) | 167,522 / 72.3s | **Yes / Yes** (`1/1`, `0/0`, att 1) |

- **Cond C MCP calls:** `hierarchy(XYGeometry)`, `inspect_method(XYRectangle, equals)`, `inspect_method(XYCircle, equals)`.
- **Key thesis findings:**
  1. **Test suite masks incomplete recall:** Because only `1` F2P test (`TestXYPoint > testEqualsAndHashCode`) and `0` P2P tests exist, all 3 pass `Pass@1` despite missing 3/5 gold files (`Circle`, `Point`, `Rectangle2D`).
  2. **Condition B stack-trace fix worked cleanly:** Before filtering `org.junit.Assert`, `Method.invoke`, and `testEqualsAndHashCode`, Condition B had `67%` precision (falsely flagged `XYRectangle.java`) and wasted its budget on `*.invoke` noise. After the fix, Condition B surfaced `XYGeometry` and `Geometry`, inspected `XYRectangle.java`, properly excluded it, and hit **`100%` precision**.
  3. **Structural limit of hierarchy-only discovery:** `Rectangle2D` is `final class Rectangle2D implements Component2D` (outside `Geometry`), and `equals()` is a universal `Object` method (`1,165` matches across `478` files). Even with `Geometry` listed in B, the model focused on `== x &&` because the issue framed the bug around `float` (`-0.0f` / `Float.compare`) rather than `double`. Cond C stopped at `XYGeometry` without climbing to `Geometry` and kept `XYLine`, `XYPolygon`, and `XYRectangle` (`Precision = 40%`).

---

### 2.8 `apache__lucene-13494` — *`NullPointerException` in `StringValueFacetCounts` with `MultiCollectorManager`* ⭐ Cond C Win
- **Commit:** `ab291210db08` | **Scope:** Single-file (`StringValueFacetCounts.java`; gold patch also updated `CHANGES.txt`) | **Gold tests:** `1` F2P, `8` P2P
- **Cond B v4 facts:** `10,942 B` (`1` truncation)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 100% / 100% | Yes / No / `34.0` | 4 (4/0) | 27,762 / 11.9s | No / No (`0/1`, `8/8`, att 3) |
| B | 100% / 100% | Yes / Yes / `0.0` | 8 (8/0) | 95,265 / 45.0s | No / No (`0/1`, `8/8`, att 3) |
| C | 100% / 100% | Yes / Yes / `0.0` | 21 (18/3) | 326,738 / 57.2s | No / **Yes** (`1/1`, `8/8`, att 2) |

- **Cond C MCP calls:** `hierarchy(StringValueFacetCounts)`, `find_invocations(StringValueFacetCounts, <init>, signature_filter=StringDocValuesReaderState)`, `find_invocations(StringValueFacetCounts, getTopChildren)`.
- **Reasoning & notes:** **Both SootUp conditions (B & C) localized the exact method and line (`getTopChildren`, `0.0` lines)**, whereas Condition A missed the exact method/line (`34.0` lines off, patching `denseCounts = new ...` in the constructor at line 115 instead of `getAllChildren`/`getTopChildren`). Condition C resolved `1/1` F2P and `8/8` P2P on Attempt 2; Condition B hit `All Files + Fault Region: Yes` and patched `getAllChildren` but stayed `0/1` on F2P.

---

### 2.9 `apache__lucene-13704` — *Narrow polygons close to latitude 90 do not match any points* ⭐ Cond C Localization Win
- **Commit:** `ce4f56e74ad1` | **Scope:** Single-file (`GeoEncodingUtils.java`; gold patch also updated `CHANGES.txt`) | **Gold tests:** `1` F2P, `39` P2P
- **Cond B v4 facts:** `12,901 B` (`0` truncations)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | **0%** / 0% | No / No / `N/A` | 24 (24/0) | 354,079 / 35.8s | No / No (`0/1`, `39/39`, att 3) |
| B | **0%** / 0% | No / No / `N/A` | 21 (21/0) | 351,602 / 76.0s | No / No (`0/1`, `39/39`, att 3) |
| C | **100%** / 17% | Yes / No / `123.0` | 22 (14/8) | **323,677** / 157.8s | No / No (`0/1`, `39/39`, att 3) |

- **Cond C MCP calls:** `hierarchy(GeoEncodingUtils)`, `find_invocations(GeoEncodingUtils, createComponentPredicate)`, `inspect_method(LatLonDocValuesQuery, createWeight)`, `hierarchy(Component2DPredicate)`, `find_invocations(Component2DPredicate, test)`, `find_invocations(GeoEncodingUtils, encodeLatitudeCeil)`, `inspect_method(GeoEncodingUtils, encodeLongitudeCeil / encodeLatitudeCeil)`.
- **Reasoning & notes:** **Textbook example of Condition C tracing an indirect bug chain that both A and B missed completely.** A and B both got trapped in `Polygon2D.java` (`0%` recall, `>351k` tokens). Condition C followed `createComponentPredicate` → `LatLonDocValuesQuery.createWeight` → `Component2DPredicate` → `encodeLatitudeCeil`/`encodeLongitudeCeil` via MCP and found **`GeoEncodingUtils.java` (`100%` recall)** using **fewer tokens** (`323.7k` vs `354.1k` / `351.6k`). Because it kept 5 companion callers (`Point2D`, `LatLonDocValuesBoxQuery`, `Rectangle2D`, `LatLonPoint`, `LatLonShapeBoundingBoxQuery`) and landed `123` lines away from the gold hunk inside `GeoEncodingUtils.java`, Stage 2 still stayed `0/1` F2P (`39/39` P2P).
