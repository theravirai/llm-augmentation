# `javaparser/javaparser` — Per-Task Analysis, Reasoning & Thesis Notes (`N = 2`)

> **Configuration:** `SootUp 4.0.0`, Condition B `FACTS_CACHE_SCHEMA_VERSION = 4` (`MAX_FACTS_CHARS = 13000`, `mvnw`, JDK 17), Condition C with `[Tools unlocked:]` + unread-file source verification, `SootUpAnalyzer` with ambiguous simple-name warnings & non-JDK call-graph priority, `gpt-oss-120b` (`max_tool_iterations = 30`, `token_budget = 300000`), `--swebench-eval --verification-feedback sanitized`.
> **Uniformity:** **2/2** `javaparser/javaparser` tasks verified at `schema_version = 4`.
> **Companion table:** [`javaparser_javaparser_combined_condition_comparison.md`](javaparser_javaparser_combined_condition_comparison.md).

---

## 1. Executive Summary (`N = 2`)

| Metric | Cond A (Source Only) | Cond B (Precomputed v4) | Cond C (On-Demand MCP) |
| :--- | :---: | :---: | :---: |
| **Mean File Recall** | **100.0%** | **100.0%** | **100.0%** |
| **Mean File Precision** | **100.0%** | 75.0% | **100.0%** |
| **Mean File F1** | **100.0%** | 83.3% | **100.0%** |
| **All Gold Files (`exact_file_match`, R=100%)** | **100.0% (2/2)** | **100.0% (2/2)** | **100.0% (2/2)** |
| **Strict Exact Set Match (R=100% & P=100%)** | **100.0% (2/2)** | 50.0% (1/2) | **100.0% (2/2)** |
| **Method Hit Rate** | **100.0% (2/2)** | **100.0% (2/2)** | **100.0% (2/2)** |
| **All Files + Fault Region (Method or ≤25L)** | **100.0% (2/2)** | **100.0% (2/2)** | **100.0% (2/2)** |
| **Avg Tool Calls (Src / MCP)** | 10.5 (10.5 / 0.0) | **7.5 (7.5 / 0.0)** | 17.5 (15.5 / 2.0) |
| **Avg Tokens / Latency** | 73,016 / 40.9s | **64,867 / 38.9s** | 192,922 / 71.1s |
| **`Pass@1` (`Initial Resolved`, zero-oracle)** | **100.0% (2/2)** | **100.0% (2/2)** | **100.0% (2/2)** |
| **Final Resolved (`Verified@3`)** | **100.0% (2/2)** | **100.0% (2/2)** | **100.0% (2/2)** |
| **F2P / P2P Passed** | **2/2 / 2/2** | **2/2 / 2/2** | **2/2 / 2/2** |

### Key Cross-Task Takeaways
1. **Ceiling-effect single-file suite:** Both tasks are single-file JavaParser defects solved on **`Pass@1` (`1/1` F2P, `1/1` P2P)** by all 3 conditions — confirming JDK 17 + `mvnw` container compilation, SootUp extraction, and MCP wiring work cleanly on JavaParser.
2. **Condition B was the most efficient overall:** Fewest tool calls (`7.5` vs A `10.5`, C `17.5`), fewest tokens (`64.9k` vs A `73.0k`, C `192.9k`), and lowest latency (`38.9s` vs A `40.9s`, C `71.1s`), with one spurious companion (`DefaultVisitorAdapter.java` on `4561`).
3. **Condition C matched 100% accuracy/precision with zero false positives:** Used exactly `2` MCP calls per task, though its forced exploration overhead pushed tokens to `2.6×` Condition A (`192.9k` vs `73.0k`).

---

## 2. Task-by-Task Breakdown

### 2.1 `javaparser__javaparser-4538` — *`Node.PostOrderIterator` broken for root without children*
- **Commit:** `e0eb16b8870f` | **Scope:** Single-file (`Node.java`) | **Gold tests:** `1` F2P, `1` P2P
- **Cond B v4 facts:** `12,847 B` (`5` truncations; `Node` hierarchy across 113 subclasses with override filter `next` showing `0` overriding `next`)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 100% / 100% | Yes / Yes / `0.0` | 3 (3/0) | **8,897 / 11.0s** | **Yes / Yes** (`1/1`, `1/1`, att 1) |
| B | 100% / 100% | Yes / Yes / `0.0` | **2 (2/0)** | 15,176 / 24.7s | **Yes / Yes** (`1/1`, `1/1`, att 1) |
| C | 100% / 100% | Yes / Yes / `0.0` | 15 (13/2) | 169,221 / 55.0s | **Yes / Yes** (`1/1`, `1/1`, att 1) |

- **Cond C MCP calls:** `find_invocations(Node$PostOrderIterator, next)`, `hierarchy(Node, next)` *(1 blocked turn at iter 5)*.
- **Notes:** Simple empty-stack guard inside `Node.PostOrderIterator.next()`. Cond B localized in just **2 tool calls** (`15.2k` tok, slightly more tokens than A because of the `12.8 KB` injected facts block). Cond C spent extra turns verifying `GeneratedJavaParserBase` / `ParseException` after the turn-5 block (`169.2k` tok) before reaching the exact same `Pass@1` patch. *(Minor trace note: Cond C briefly hallucinated an `apply_patch` tool name early and received a tool-name hint before continuing cleanly.)*

---

### 2.2 `javaparser__javaparser-4561` — *Does not solve `String.format` on multiline strings*
- **Commit:** `5be2e76b62e4` | **Scope:** Single-file (`TypeExtractor.java`) | **Gold tests:** `1` F2P, `1` P2P
- **Cond B v4 facts:** `5,657 B` (`4` truncations; `ClassLoaderTypeSolver` override filter `formatted`)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 100% / 100% | Yes / Yes / `0.0` | 18 (18/0) | 137,135 / 70.9s | **Yes / Yes** (`1/1`, `1/1`, att 1) |
| B | 100% / **50%** | Yes / Yes / `0.0` | **13 (13/0)** | **114,558 / 53.1s** | **Yes / Yes** (`1/1`, `1/1`, att 1) |
| C | 100% / 100% | Yes / Yes / `14.0` | 20 (18/2) | 216,624 / 87.1s | **Yes / Yes** (`1/1`, `1/1`, att 1) |

- **Cond C MCP calls:** `hierarchy(LiteralStringValueExpr)`, `find_invocations(java.lang.String, formatted)`.
- **Notes:** All 3 correctly diagnosed missing `visit(TextBlockLiteralExpr, Boolean)` in `TypeExtractor.java` and resolved `1/1` F2P + `1/1` P2P on **`Pass@1`**. Cond B saved 5 tool calls, `22.6k` tokens (`-16.5%`), and `17.8s` (`-25.1%`) vs. A, though it also flagged the parent class `DefaultVisitorAdapter.java` (`Precision = 50%`, `Strict Exact Set = No`).
