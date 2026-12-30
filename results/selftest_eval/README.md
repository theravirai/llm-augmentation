# Zero-Oracle Self-Test Evaluation (`results/selftest_eval/`) — Reader Guide

Start here for a concise overview of what is in this folder and what every table row means.

---

## 1. What We Built (30-Second Summary)

This thesis tests whether **SootUp static analysis** helps an LLM (`gpt-oss-120b`) find and fix real Java bugs from **SWE-bench**.

In our earlier `v1.0` baseline ([`../comparisons/MASTER_43_TASK_SUMMARY.md`](../comparisons/MASTER_43_TASK_SUMMARY.md)), the `Verified@3` score allowed retries using hidden SWE-bench test feedback (which leaked test names). **This folder (`v2.0`) replaces that with a strictly fair, zero-oracle setup:**

1. For each bug, `gpt-oss-120b` reads **only the GitHub issue description and original (`base_commit`) source code** — never the hidden SWE-bench patch or tests.
2. It writes **one JUnit regression test** (`TestSelfRepro_<id>`) that **compiles and fails** on the original buggy code (checked inside Docker and manually audited).
3. That **same frozen test** is shared across all 3 experimental conditions (**A**, **B**, **C**) so only the Stage-1 localization differs.
4. During patching, if the LLM's fix fails the frozen self-test, it may revise its **production code only** (up to 2 retries). The test never changes and is deleted before submission.
5. Finally, the official hidden SWE-bench evaluation runs **exactly once** (zero feedback ever returns to the LLM).

```mermaid
flowchart LR
    A["Issue description<br/>(no hidden tests)"] --> B["LLM generates<br/>1 shared JUnit test"]
    B --> C["Verify on original code<br/>(must compile & fail + audit)"]
    C --> D["Stage 2: LLM patches<br/>localized files (A/B/C)"]
    D --> E{"Frozen self-test<br/>passes?"}
    E -- "No (up to 2 retries)" --> D
    E -- "Yes / retries exhausted" --> F["Remove self-test & run<br/>hidden SWE-bench ONCE"]
```

**Why only 19 of 43 tasks?** Generating valid, compilable, bug-reproducing Java tests blind (without seeing hidden tests) is hard — especially for annotation processors like Lombok. Across all 43 tasks: **19** passed both Docker execution and manual audit (`57/57` single-shot runs here), while **24** (`15 compile_error`, `7 audit_rejected`, `2 passed` on buggy code) retain their clean zero-oracle `v1.0` `Pass@1` scores in [`MASTER_43_TASK_SUMMARY.md`](../comparisons/MASTER_43_TASK_SUMMARY.md). Full details: [`docs/13`](../../docs/13_zero_oracle_self_test_verification_and_audit.md).

---

## 2. The Three Experimental Conditions

| Condition | What the LLM Sees in Stage 1 (Bug Localization) | Role |
| :--- | :--- | :--- |
| **A — Source Only** | Raw repository source code tools (`find`, `search`, `read`) | Baseline |
| **B — AOT SootUp `v4`** | Source tools **+** precomputed SootUp static analysis facts injected up front | "Push" static analysis |
| **C — Live SootUp MCP** | Source tools **+** on-demand SootUp MCP tools (call graph, hierarchy, invocations, allocations) | "Pull" static analysis |

---

## 3. What's Inside This Folder

| Path | What It Contains |
| :--- | :--- |
| [`MASTER_19_TASK_SELFTEST_SUMMARY.md`](MASTER_19_TASK_SELFTEST_SUMMARY.md) | One-page rollup across all 19 audited-valid tasks and the combined 43-task snapshot. |
| `<repo>/<prefix>_combined_condition_comparison.md` | Repo-level summary + task matrix + side-by-side A/B/C metric table for every valid task. |
| `<repo>/<prefix>_analysis_and_notes.md` | Human-written observations, key wins/losses, edge cases, and caveats for that repo. |
| `<repo>/<task_id>/` | Raw outputs per task: `*_eval.json` (metrics), `*_patch.diff` (final patch), `*_pred.jsonl` (SWE-bench submission), `*_report.md` (single-run report), `*_trace.json` (tool/LLM trace), `*_condition_comparison.md` (A/B/C table). |

*(Note: `apache__lucene-13704` and `projectlombok__lombok-3486` remain inside the repo subfolders as archived pilot runs from before the Phase 4a audit rejected them; they are **excluded** from `MASTER_19_TASK_SELFTEST_SUMMARY.md` and all `combined_condition_comparison.md` totals.)*

---

## 4. Glossary (Every Term in the Tables)

### Header & Matrix Terms

| Term | Plain-English Meaning |
| :--- | :--- |
| **`Verified Base Commit`** | Exact Git commit hash of the buggy repository before the fix (clickable link to GitHub). |
| **`Shared Test`** | Name and path of the single frozen JUnit test (`TestSelfRepro_<id>`) generated blind from the issue and shared across A, B, and C. |
| **`gen_tokens`** | Total LLM tokens used **once** to generate and verify that shared self-test (not added to each condition's `Total Tokens`). |
| **`kind` (`assertion` / `exception`)** | How the self-test failed on the original buggy code: a failed JUnit assertion (`assertion`) or a thrown runtime error like `NullPointerException` (`exception`). |
| **`gen_att`** | Which test-generation attempt produced the valid test (`1` or `2`). |
| **`Scope`** | Whether the real ("gold") fix edits **1** Java file (`Single-file`) or **≥2** Java files (`Multi-file`). |
| **`v1.0 P@1` (Pass@1)** | Zero-oracle baseline score **without** self-test retries (one repair attempt, then single-shot hidden evaluation). |
| **`v2.0 P@1 + Self-Test`** | New zero-oracle score **with** the frozen self-test loop (up to 2 code-revision retries, then single-shot hidden evaluation). |
| **`Verified@3`** *(deprecated, `v1.0`)* | Older retry loop that fed sanitized hidden SWE-bench test names back to the LLM — kept only for historical comparison and replaced here. |

### Stage-1: Bug Localization Rows (Did the LLM Find the Right Code?)

These rows compare the files, methods, and lines the LLM pointed to against the real developer patch ("gold patch"):

| Table Row | Plain-English Meaning |
| :--- | :--- |
| **`File Recall`** | Of the files actually fixed in the gold patch, what % did the LLM find? *(e.g. 1 of 3 files = `33%`)* |
| **`File Precision`** | Of the files the LLM predicted, what % were actually part of the gold patch? *(higher = fewer wrong guesses)* |
| **`File F1`** | Balanced average (harmonic mean) of File Recall and File Precision. |
| **`Exact Match`** | `✅ Yes` if **all** gold files were found (`File Recall = 100%`). Note: in the code this allows extra predicted files; **Strict Exact** in Section 1 requires both `Recall = 100%` **and** `Precision = 100%`. |
| **`Method Hit`** | `✅ Yes` if at least one method name the LLM flagged matches a method changed in the gold patch (short name, case-insensitive). |
| **`Min Line Distance`** | Closest gap in line numbers between a predicted line and an actually edited line (`0.0` = exact line hit). |
| **`All Files + Fault Region (Method or ≤25L)`** | `✅ Yes` only if **all** gold files were found **AND** the LLM hit a gold method, an exact line, or landed within `25` lines of the real bug. |

### Cost & Speed Rows (Stage 1)

| Table Row | Plain-English Meaning |
| :--- | :--- |
| **`Tool Calls Breakdown`** | How many tool calls the Stage-1 agent made, split into **Source** tools (`find`/`search`/`read`) vs **SootUp MCP** tools (only Cond C can call SootUp MCP). |
| **`Total Tokens`** | Total LLM input + output tokens used during **Stage-1 localization** for that condition. *(Stage-2 patching tokens are listed separately in Section 1 as `Avg Stage-2 Repair Tokens / Task`.)* |
| **`Latency`** | Wall-clock time in seconds for **Stage-1 localization** for that condition. *(Section 1 also reports `Avg Stage-2 Repair / Stage-3 Eval Latency`.)* |

### Stage-2: Patching & Self-Test Rows (Did the LLM Write a Fix That Passed Its Own Test?)

| Table Row | Plain-English Meaning |
| :--- | :--- |
| **`Patch Generated`** | `✅ Yes` if the LLM produced a non-empty unified diff editing production code. |
| **`Container Compile Pass`** | `✅ Yes` if the final submitted patch compiled cleanly inside the official SWE-bench Docker container. |
| **`Self-Test Valid (Base Fail)`** | `✅ Yes` confirms the shared self-test compiled and **failed** on the original unpatched code (and passed manual audit). |
| **`Self-Test Passed (Patch)`** | `✅ Yes` if the patched code passed the frozen self-test; `❌ No` if it ran and failed; **`N/A` / `—`** if it never ran because the patch failed compilation or broke an existing `base_commit` baseline test first. |
| **`Self-Test Impl Retries`** | How many times the LLM revised its code after a compile, baseline, or self-test failure (`0` = no retry, max `2`). |

### Stage-3: Official Hidden Evaluation Rows (The Final Grade)

| Table Row | Plain-English Meaning |
| :--- | :--- |
| **`FAIL_TO_PASS` (F2P)** | Hidden SWE-bench tests that **fail on the buggy code** and **must pass** after the fix (proves the bug is fixed). |
| **`PASS_TO_PASS` (P2P)** | Hidden SWE-bench regression tests that **already pass on the buggy code** and **must keep passing** (proves nothing else broke). |
| **`SWE-bench Resolved`** | Final official pass/fail grade (run **once**). `✅ Yes` **only** if the patch applied cleanly and passed **every** F2P and **every** P2P test. |

---

## 5. Worked Example: Reading `apache__druid-14136`

Using the first task in [`apache_druid_combined_condition_comparison.md`](apache__druid/apache_druid_combined_condition_comparison.md):

1. **Test setup (`gen_tokens=100,212`):** `gpt-oss-120b` spent ~100k tokens once to write `TestSelfRepro_14136`, which failed cleanly on the buggy code (`Self-Test Valid = ✅ Yes`).
2. **Stage 1 (Localization):** All 3 conditions found **1 of 3** gold files (`File Recall = 33%`), with no false-positive files (`File Precision = 100%`), hit a real buggy method (`Method Hit = ✅ Yes`, `12.0 lines` away), so `Exact Match = ❌ No` and `All Files + Fault Region = ❌ No`. Cond C made `2` SootUp MCP calls (`10` total calls, `94,555` tokens, `62.3s`).
3. **Stage 2 (Patching + Self-Test):** All 3 generated a patch (`Patch Generated = ✅ Yes`), **but** all 3 failed compilation/Checkstyle inside the container (`Container Compile Pass = ❌ No`), so the self-test could not score them (`Self-Test Passed = N/A`).
4. **Stage 3 (Official Hidden Eval):** Because none compiled cleanly, all 3 scored `0/3 FAIL_TO_PASS`, `0/2 PASS_TO_PASS`, and `SWE-bench Resolved = ❌ No`.
