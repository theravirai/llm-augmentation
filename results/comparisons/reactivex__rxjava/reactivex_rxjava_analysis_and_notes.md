# `reactivex/rxjava` — Per-Task Analysis, Reasoning & Thesis Notes (`N = 1`)

> **Configuration:** `SootUp 4.0.0`, Condition B `FACTS_CACHE_SCHEMA_VERSION = 4` (`MAX_FACTS_CHARS = 13000`, `gradle`, JDK 11), Condition C with `[Tools unlocked:]` + unread-file source verification, `SootUpAnalyzer` with ambiguous simple-name warnings & non-JDK call-graph priority, `gpt-oss-120b` (`max_tool_iterations = 30`, `token_budget = 300000`), `--swebench-eval --verification-feedback sanitized`.
> **Uniformity:** **1/1** `reactivex/rxjava` task verified at `schema_version = 4`.
> **Companion table:** [`reactivex_rxjava_combined_condition_comparison.md`](reactivex_rxjava_combined_condition_comparison.md).

---

## 1. Executive Summary (`N = 1`)

| Metric | Cond A (Source Only) | Cond B (Precomputed v4) | Cond C (On-Demand MCP) |
| :--- | :---: | :---: | :---: |
| **File Recall / Precision / F1** | 100.0% / 100.0% / 100.0% | 100.0% / 100.0% / 100.0% | 100.0% / 100.0% / 100.0% |
| **All Gold Files (`R=100%`) / Strict Exact Set** | 1/1 / 1/1 | 1/1 / 1/1 | 1/1 / 1/1 |
| **Method Hit / All Files + Fault Region** | 1/1 / 1/1 | 1/1 / 1/1 | 1/1 / 1/1 |
| **Avg Tool Calls (Src / MCP)** | 13.0 (13.0 / 0.0) | **5.0 (5.0 / 0.0)** | 17.0 (15.0 / 2.0) |
| **Avg Tokens / Latency** | 124,519 / 58.7s | **32,628 / 36.6s** | 238,910 / 101.6s |
| **`Pass@1` / Final Resolved (`Verified@3`)** | **1/1 / 1/1** | **1/1 / 1/1** | **1/1 / 1/1** |
| **F2P / P2P Passed** | **1/1 / 56/56** | **1/1 / 56/56** | **1/1 / 56/56** |

---

## 2. Task Breakdown

### 2.1 `reactivex__rxjava-7597` — *3.x: `SwitchMapInnerObserver.queue.offer` `NullPointerException`* ⭐ Cond B Efficiency Win
- **Commit:** `13a8d8365694` | **Scope:** Single-file (`ObservableSwitchMap.java`) | **Gold tests:** `1` F2P, `56` P2P
- **Cond B v4 facts:** `8,387 B` (`3` truncations; `io.reactivex.rxjava3.core.Observable` override filter `onNext` across 156 subclasses, narrowing to 9 declaring `onNext`)

| Cond | Recall / Prec | Exact / MH / MinD | Calls (Src/MCP) | Tokens / Lat | Pass@1 / Final (F2P, P2P, Att) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| A | 100% / 100% | Yes / Yes / `0.0` | 13 (13/0) | 124,519 / 58.7s | **Yes / Yes** (`1/1`, `56/56`, att 1) |
| B | 100% / 100% | Yes / Yes / `0.0` | **5 (5/0)** | **32,628 / 36.6s** | **Yes / Yes** (`1/1`, `56/56`, att 1) |
| C | 100% / 100% | Yes / Yes / `0.0` | 17 (15/2) | 238,910 / 101.6s | **Yes / Yes** (`1/1`, `56/56`, att 1) |

- **Cond C MCP calls:** `find_invocations(ObservableSwitchMap$SwitchMapInnerObserver, onNext)`, `hierarchy(ObservableSource)` *(2 blocked turns at iters 5–6 before unlocking)*.
- **Notes:** Textbook single-file efficiency win for **Condition B**: despite an `8.4 KB` precomputed `Observable` hierarchy, Cond B converged on `ObservableSwitchMap.java` (`onNext`, `0.0` lines) in **5 calls / `32.6k` tokens / `36.6s`** — **3.8× fewer tokens than A (`124.5k`) and 7.3× fewer than C (`238.9k`)**, and **`2.6×` fewer calls than A (`13`)**. Without static context, Condition A spent turns checking `DisposableHelper`, `ObservableScalarXMap`, and `ObservableConcatMapEager` before returning to `ObservableSwitchMap.java`. All 3 conditions passed **`1/1` F2P and all `56/56` P2P on `Pass@1`**. *(Sample size `N = 1` — interpret as a case study alongside the `N = 43` aggregate.)*
