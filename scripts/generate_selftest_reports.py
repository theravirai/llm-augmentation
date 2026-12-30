"""
Generates per-repository `{repo_prefix}_combined_condition_comparison.md` reports
and `MASTER_19_TASK_SELFTEST_SUMMARY.md` inside `results/selftest_eval/`,
mirroring the structure of `results/comparisons/`.
"""
import json
import re
from datetime import datetime
from pathlib import Path
from typing import Dict, List


REPO_ROOT = Path(__file__).resolve().parent.parent
SELFTEST_ROOT = REPO_ROOT / "results" / "selftest_eval"
COMP_ROOT = REPO_ROOT / "results" / "comparisons"
ST_CACHE_ROOT = REPO_ROOT / "datasets" / "self_tests"


def load_gold_java_counts() -> Dict[str, int]:
    counts: Dict[str, int] = {}
    for f in (REPO_ROOT / "datasets").glob("*_tasks.json"):
        raw = json.loads(f.read_text(encoding="utf-8"))
        for it in (raw if isinstance(raw, list) else raw.get("tasks", [])):
            paths = sorted(set(re.findall(r"^diff --git a/(.*?\.java) b/", it.get("patch", ""), re.M)))
            counts[it["instance_id"]] = len(paths)
    return counts


def generate_repo_combined(repo_slug: str, gold_counts: Dict[str, int]) -> Dict:
    repo_dir = SELFTEST_ROOT / repo_slug
    tasks = []
    for d in sorted(repo_dir.iterdir()):
        if not d.is_dir() or d.name.startswith("."):
            continue
        meta_path = ST_CACHE_ROOT / repo_slug / d.name / "self_test.meta.json"
        if not meta_path.is_file():
            continue
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        if meta.get("valid") is True:
            tasks.append(d.name)
    if not tasks:
        return None
    repo_name = repo_slug.replace("__", "/")
    prefix = repo_slug.replace("__", "_")

    data = {"A": [], "B": [], "C": []}
    entries = []
    for t in tasks:
        tdir = repo_dir / t
        odir = COMP_ROOT / repo_slug / t
        comp_file = tdir / f"{t}_condition_comparison.md"
        ev_map = {c: json.loads((tdir / f"{t}_cond_{c}_eval.json").read_text(encoding="utf-8")) for c in ("A", "B", "C")}
        old_map = {c: json.loads((odir / f"{t}_cond_{c}_eval.json").read_text(encoding="utf-8")) for c in ("A", "B", "C")}
        meta_path = ST_CACHE_ROOT / repo_slug / t / "self_test.meta.json"
        meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.is_file() else {}

        for c in ("A", "B", "C"):
            rq1 = ev_map[c]["rq1_accuracy"]
            rq2 = ev_map[c]["rq2_cost"]
            rn = ev_map[c].get("rq1b_repair", {})
            ro = old_map[c].get("rq1b_repair", {})
            data[c].append({
                "recall": rq1["file_recall"],
                "precision": rq1["file_precision"],
                "f1": rq1["file_f1"],
                "exact": rq1["exact_file_match"],
                "strict": rq1["file_recall"] == 1.0 and rq1["file_precision"] == 1.0,
                "method_hit": rq1["method_hit"],
                "fw": rq1["fault_window_localized"],
                "v1_p1": bool(ro.get("initial_swebench_resolved", False)),
                "v2_p1": bool(rn.get("swebench_resolved", False)),
                "st_valid": bool(rn.get("self_test_valid", False)),
                "st_pass": rn.get("self_test_passed"),
                "st_retries": rn.get("self_test_retries", 0),
                "rep_tokens": rn.get("repair_tokens", 0),
                "rep_lat": rn.get("repair_latency_seconds", 0.0),
                "eval_lat": rn.get("verification_latency_seconds", 0.0),
                "f2p_p": rn.get("f2p_passed", 0),
                "f2p_t": rn.get("f2p_total", 0),
                "p2p_p": rn.get("p2p_passed", 0),
                "p2p_t": rn.get("p2p_total", 0),
                "compile_passed": rn.get("compile_passed", False),
                "baseline_passed": rn.get("baseline_test_passed"),
                "patch_applied": rn.get("patch_applied", False),
                "loc_tokens": rq2["total_tokens"],
            })

        commit = ev_map["A"]["target_commit"]
        subj = ev_map["A"]["target_commit_subject"]
        table_lines = [ln for ln in comp_file.read_text(encoding="utf-8").splitlines() if ln.startswith("|")]
        nf = gold_counts.get(t, 1)
        scope = f"Multi-file ({nf})" if nf >= 2 else "Single-file (1)"
        entries.append({
            "task": t,
            "id_num": t.split("-")[-1],
            "commit": commit,
            "commit_short": commit[:8],
            "subj": subj,
            "scope": scope,
            "meta": meta,
            "ev": ev_map,
            "old": old_map,
            "clean_table": "\n".join(table_lines),
        })

    N = len(tasks)
    out: List[str] = []
    out.append(f"# Zero-Oracle Self-Test Evaluation (`v2.0`): `{repo_name}`\n")
    out.append(
        f"> **Protocol:** Reuses frozen Stage-1 localizations (`A/B/C`) from `v1.0-thesis-43tasks-aligned` "
        f"with **ONE shared, frozen self-generated JUnit test per task** (`gpt-oss-120b`, blind to `test_patch` and `A/B/C`), "
        f"bounded implementation retries (`max_self_test_retries = 2`), zero test files in `model_patch`, and a "
        f"**single-shot official hidden SWE-bench evaluation (`max_verification_retries = 0`)**.\n"
    )
    out.append(f"- **Repository:** [`{repo_name}`](https://github.com/{repo_name})")
    out.append(f"- **Audited-Valid Tasks Evaluated:** {N}")
    out.append(f"- **Report Date:** {datetime.now().strftime('%B %Y')}")
    out.append(f"- **Companion Analysis:** [`{prefix}_analysis_and_notes.md`]({prefix}_analysis_and_notes.md) · **New here?** [`../README.md` (reader guide & glossary)](../README.md) · [`docs/13`](../../../docs/13_zero_oracle_self_test_verification_and_audit.md)\n")
    out.append("---\n")

    def pct(val: float) -> str:
        return f"{val:.1f}%"

    def agg(c: str) -> Dict:
        ds = data[c]
        st_p = sum(1 for d in ds if d["st_pass"] is True)
        return {
            "rec": sum(d["recall"] for d in ds) / N * 100,
            "prec": sum(d["precision"] for d in ds) / N * 100,
            "f1": sum(d["f1"] for d in ds) / N * 100,
            "exact": sum(1 for d in ds if d["exact"]),
            "strict": sum(1 for d in ds if d["strict"]),
            "v1": sum(1 for d in ds if d["v1_p1"]),
            "v2": sum(1 for d in ds if d["v2_p1"]),
            "st_pass": st_p,
            "avg_r": sum(d["st_retries"] for d in ds) / N,
            "avg_rep_tok": sum(d["rep_tokens"] for d in ds) / N,
            "avg_rep_lat": sum(d["rep_lat"] for d in ds) / N,
            "avg_eval_lat": sum(d["eval_lat"] for d in ds) / N,
            "f2p_p": sum(d["f2p_p"] for d in ds),
            "f2p_t": sum(d["f2p_t"] for d in ds),
            "p2p_p": sum(d["p2p_p"] for d in ds),
            "p2p_t": sum(d["p2p_t"] for d in ds),
        }

    sA, sB, sC = agg("A"), agg("B"), agg("C")
    out.append(f"## 1. Aggregated Summary (`N = {N}` Audited-Valid Tasks)\n")
    out.append("| Metric | Cond A (Source Only) | Cond B (AOT SootUp `v4`) | Cond C (Live SootUp MCP) |")
    out.append("| :--- | :---: | :---: | :---: |")
    out.append(f"| Mean File Recall (reused Stage-1) | {pct(sA['rec'])} | {pct(sB['rec'])} | {pct(sC['rec'])} |")
    out.append(f"| Mean File Precision (reused Stage-1) | {pct(sA['prec'])} | {pct(sB['prec'])} | {pct(sC['prec'])} |")
    out.append(f"| Mean File F1 (reused Stage-1) | {pct(sA['f1'])} | {pct(sB['f1'])} | {pct(sC['f1'])} |")
    out.append(f"| All Gold Files (`R=100%`) / Strict Exact | {sA['exact']}/{N} / {sA['strict']}/{N} | {sB['exact']}/{N} / {sB['strict']}/{N} | {sC['exact']}/{N} / {sC['strict']}/{N} |")
    out.append(f"| **`v1.0` `Pass@1` (no self-test, zero-oracle)** | {sA['v1']}/{N} ({pct(sA['v1']/N*100)}) | {sB['v1']}/{N} ({pct(sB['v1']/N*100)}) | {sC['v1']}/{N} ({pct(sC['v1']/N*100)}) |")
    out.append(f"| **`v2.0` `Pass@1 + Self-Test` (single-shot hidden)** | **{sA['v2']}/{N}** ({pct(sA['v2']/N*100)}) | **{sB['v2']}/{N}** ({pct(sB['v2']/N*100)}) | **{sC['v2']}/{N}** ({pct(sC['v2']/N*100)}) |")
    out.append(f"| Frozen Self-Test Passed on Patch | {sA['st_pass']}/{N} | {sB['st_pass']}/{N} | {sC['st_pass']}/{N} |")
    out.append(f"| Avg Self-Test Impl Retries | {sA['avg_r']:.2f} | {sB['avg_r']:.2f} | {sC['avg_r']:.2f} |")
    out.append(f"| Total `FAIL_TO_PASS` Passed | {sA['f2p_p']}/{sA['f2p_t']} | {sB['f2p_p']}/{sB['f2p_t']} | {sC['f2p_p']}/{sC['f2p_t']} |")
    out.append(f"| Total `PASS_TO_PASS` Passed | {sA['p2p_p']}/{sA['p2p_t']} | {sB['p2p_p']}/{sB['p2p_t']} | {sC['p2p_p']}/{sC['p2p_t']} |")
    out.append(f"| Avg Stage-2 Repair Tokens / Task | {sA['avg_rep_tok']:,.0f} | {sB['avg_rep_tok']:,.0f} | {sC['avg_rep_tok']:,.0f} |")
    out.append(f"| Avg Stage-2 Repair / Stage-3 Eval Latency | {sA['avg_rep_lat']:.1f}s / {sA['avg_eval_lat']:.1f}s | {sB['avg_rep_lat']:.1f}s / {sB['avg_eval_lat']:.1f}s | {sC['avg_rep_lat']:.1f}s / {sC['avg_eval_lat']:.1f}s |\n")
    out.append("---\n")

    out.append("## 2. Multi-Task Comparative Matrix\n")
    out.append("| Task ID | Commit | Scope | Shared Self-Test (`kind`, `gen_att`) | `v1.0` `P@1` (A/B/C) | Self-Test Passed (A/B/C) | `v2.0` `P@1` (A/B/C) | F2P (A/B/C) | P2P (A/B/C) |")
    out.append("| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |")
    for e in entries:
        anchor = e["task"].replace("__", "").replace("-", "")
        m = e["meta"]
        st_lbl = f"`{m.get('test_class', '').rsplit('.', 1)[-1]}` (`{m.get('base_failure_kind', '-')}`, att {m.get('generation_attempts', '?')})"
        fmt_yn = lambda b: "✅" if b else "❌"
        fmt_st = lambda x: "✅" if x is True else ("❌" if x is False else "—")
        v1_s = " / ".join(fmt_yn(e["old"][c]["rq1b_repair"]["initial_swebench_resolved"]) for c in ("A", "B", "C"))
        st_s = " / ".join(fmt_st(e["ev"][c]["rq1b_repair"].get("self_test_passed")) for c in ("A", "B", "C"))
        v2_s = " / ".join(fmt_yn(e["ev"][c]["rq1b_repair"]["swebench_resolved"]) for c in ("A", "B", "C"))
        f2p_s = " / ".join(f"{e['ev'][c]['rq1b_repair']['f2p_passed']}/{e['ev'][c]['rq1b_repair']['f2p_total']}" for c in ("A", "B", "C"))
        p2p_s = " / ".join(f"{e['ev'][c]['rq1b_repair']['p2p_passed']}/{e['ev'][c]['rq1b_repair']['p2p_total']}" for c in ("A", "B", "C"))
        out.append(
            f"| [`{e['task']}`](#{anchor}) | [`{e['commit_short']}` ↗](https://github.com/{repo_name}/commit/{e['commit']}) "
            f"| {e['scope']} | {st_lbl} | {v1_s} | {st_s} | {v2_s} | {f2p_s} | {p2p_s} |"
        )
    out.append("\n---\n")

    out.append("## 3. Individual Task Comparative Tables\n")
    out.append("<details>")
    out.append("<summary><strong>Quick Glossary — What do these table rows mean?</strong> (click to expand, or see <a href=\"../README.md\"><code>results/selftest_eval/README.md</code></a>)</summary>\n")
    out.append("| Term | Plain-English Meaning |")
    out.append("| :--- | :--- |")
    out.append("| `gen_tokens` | One-time LLM tokens spent generating & verifying the shared test across A/B/C (separate from `Total Tokens`). |")
    out.append("| `File Recall` / `File Precision` | % of real gold files found / % of predicted files that were actually in the gold patch. |")
    out.append("| `Exact Match` | `✅ Yes` if **all** gold files were found (`Recall = 100%`; `Strict Exact` in Section 1 also requires `Precision = 100%`). |")
    out.append("| `Method Hit` / `Min Line Distance` | Whether a predicted method name matches the gold patch / closest line gap (`0.0` = exact line hit). |")
    out.append("| `All Files + Fault Region (Method or ≤25L)` | `Exact Match` **and** (`Method Hit`, exact line hit, or within `25` lines of a gold edit). |")
    out.append("| `Tool Calls Breakdown` / `Total Tokens` / `Latency` | Stage-1 localization tool calls (`Source` vs `SootUp MCP`), tokens, and seconds (Stage-2 repair cost is in Section 1). |")
    out.append("| `Patch Generated` / `Container Compile Pass` | Non-empty diff produced / final patch compiled cleanly in Docker. |")
    out.append("| `Self-Test Valid (Base Fail)` | Shared test compiled & **failed** on unpatched buggy code, and passed manual audit. |")
    out.append("| `Self-Test Passed (Patch)` | Whether the patch passed the frozen test (`N/A` / `—` = stopped at compile or baseline check first). |")
    out.append("| `Self-Test Impl Retries` | Code-revision retries after compile, baseline, or self-test failure (`0`–`2`). |")
    out.append("| `FAIL_TO_PASS` / `PASS_TO_PASS` | Hidden tests proving the bug is fixed (`F2P`) / no existing behavior broke (`P2P`). |")
    out.append("| `SWE-bench Resolved` | Final single-shot verdict: `✅ Yes` only when **all** F2P and **all** P2P tests pass. |")
    out.append("\n</details>\n")
    for idx, e in enumerate(entries, start=1):
        anchor = e["task"].replace("__", "").replace("-", "")
        m = e["meta"]
        out.append(f"### 3.{idx}. `{e['task']}` <a id=\"{anchor}\"></a>\n")
        out.append(
            f"**Verified Base Commit:** [`{e['commit']}` ↗](https://github.com/{repo_name}/commit/{e['commit']}) ({e['subj']}) | "
            f"**Shared Test:** `{m.get('test_class', 'N/A')}` (`{m.get('test_rel_path', 'N/A')}`, `gen_tokens={m.get('token_usage', {}).get('total_tokens', 0):,}`)\n"
        )
        out.append(e["clean_table"])
        out.append("\n---\n")

    target = repo_dir / f"{prefix}_combined_condition_comparison.md"
    target.write_text("\n".join(out), encoding="utf-8")
    print(f"[+] Wrote {target.relative_to(REPO_ROOT)}")
    return {"repo_slug": repo_slug, "repo_name": repo_name, "prefix": prefix, "N": N, "sA": sA, "sB": sB, "sC": sC}


def generate_master_19(repo_summaries: List[Dict]) -> None:
    out: List[str] = []
    out.append("# Master 19-Task Zero-Oracle Self-Test Summary (`v2.0`)\n")
    out.append(
        "> **Scope:** Covers all **19/43 audited-valid** tasks (`57/57` single-shot official hidden SWE-bench runs, "
        "`max_verification_retries = 0`, zero `SelfRepro` diff leaks, zero hidden test feedback). "
        "The remaining 24 tasks (`15 compile_error`, `7 audit_rejected`, `2 passed`) retain their clean zero-oracle `v1.0` `Pass@1` "
        "scores in [`../comparisons/MASTER_43_TASK_SUMMARY.md`](../comparisons/MASTER_43_TASK_SUMMARY.md). "
        "New here? Start with [`README.md`](README.md) (reader guide & metric glossary). "
        "Full audit & false-positive catalog: [`../../docs/13_zero_oracle_self_test_verification_and_audit.md`](../../docs/13_zero_oracle_self_test_verification_and_audit.md).\n"
    )
    out.append("## 1. Per-Repository Breakdown (Audited-Valid Subset)\n")
    out.append("| Repository | `N` Valid / Total | `v1.0` `P@1` (A / B / C) | `v2.0` `P@1 + Self-Test` (A / B / C) | Self-Test Passed (A / B / C) | Reports |")
    out.append("| :--- | :---: | :---: | :---: | :---: | :--- |")

    repo_totals = {"apache__druid": 5, "apache__lucene": 9, "google__gson": 9, "javaparser__javaparser": 2, "projectlombok__lombok": 17, "reactivex__rxjava": 1}
    tot_v1 = {"A": 0, "B": 0, "C": 0}
    tot_v2 = {"A": 0, "B": 0, "C": 0}
    tot_st = {"A": 0, "B": 0, "C": 0}
    for s in repo_summaries:
        N = s["N"]
        tot_n = repo_totals.get(s["repo_slug"], N)
        for c, k in (("A", "sA"), ("B", "sB"), ("C", "sC")):
            tot_v1[c] += s[k]["v1"]
            tot_v2[c] += s[k]["v2"]
            tot_st[c] += s[k]["st_pass"]
        p = s["prefix"]
        out.append(
            f"| `{s['repo_name']}` | {N}/{tot_n} | {s['sA']['v1']}/{N} / {s['sB']['v1']}/{N} / {s['sC']['v1']}/{N} "
            f"| {s['sA']['v2']}/{N} / {s['sB']['v2']}/{N} / {s['sC']['v2']}/{N} "
            f"| {s['sA']['st_pass']}/{N} / {s['sB']['st_pass']}/{N} / {s['sC']['st_pass']}/{N} "
            f"| [combined]({s['repo_slug']}/{p}_combined_condition_comparison.md) · [notes]({s['repo_slug']}/{p}_analysis_and_notes.md) |"
        )
    out.append(
        "| `reactivex/rxjava` | 0/1 | — *(no valid self-test)* | — *(retains `v1.0` `1/1`)* | — | *(see [docs/13](../../docs/13_zero_oracle_self_test_verification_and_audit.md))* |"
    )
    out.append(
        f"| **Total (`N = {sum(s['N'] for s in repo_summaries)}`)** | **{sum(s['N'] for s in repo_summaries)}/43** | **{tot_v1['A']}/19 / {tot_v1['B']}/19 / {tot_v1['C']}/19** "
        f"| **{tot_v2['A']}/19 / {tot_v2['B']}/19 / {tot_v2['C']}/19** "
        f"| **{tot_st['A']}/19 / {tot_st['B']}/19 / {tot_st['C']}/19** | — |\n"
    )
    out.append("## 2. Combined 43-Task Zero-Oracle Snapshot\n")
    out.append("| Scope | Metric | Cond A | Cond B (`v4`) | Cond C (MCP) |")
    out.append("| :--- | :--- | :---: | :---: | :---: |")
    out.append("| All 43 *(19 + 24 `v1.0`)* | `v1.0` `Pass@1` → `v2.0` `Pass@1 + Self-Test` | 21/43 (48.8%) → 20/43 (46.5%) | **23/43 (53.5%)** → 20/43 (46.5%) | 21/43 (48.8%) → **22/43 (51.2%)** |")
    out.append("| Multi-File (`N = 16`) | `v1.0` `Pass@1` → `v2.0` `Pass@1 + Self-Test` | 5/16 (31.2%) → 4/16 (25.0%) | **7/16 (43.8%)** → **5/16 (31.2%)** | 6/16 (37.5%) → **5/16 (31.2%)** |")
    out.append("| Single-File (`N = 27`) | `v1.0` `Pass@1` → `v2.0` `Pass@1 + Self-Test` | **16/27 (59.3%)** → 16/27 (59.3%) | **16/27 (59.3%)** → 15/27 (55.6%) | 15/27 (55.6%) → **17/27 (63.0%)** |\n")
    out.append("**Quick reading key:** `A` = Source code only · `B` = AOT SootUp `v4` facts · `C` = Live SootUp MCP tools · `v1.0 P@1` = single repair attempt, zero hidden feedback · `v2.0 P@1 + Self-Test` = frozen shared JUnit self-test (up to 2 code retries) + single-shot official hidden SWE-bench eval. Full glossary & worked example: [`README.md`](README.md).\n")

    target = SELFTEST_ROOT / "MASTER_19_TASK_SELFTEST_SUMMARY.md"
    target.write_text("\n".join(out), encoding="utf-8")
    print(f"[+] Wrote {target.relative_to(REPO_ROOT)}")


def main() -> None:
    gold_counts = load_gold_java_counts()
    repo_dirs = sorted(d.name for d in SELFTEST_ROOT.iterdir() if d.is_dir() and not d.name.startswith("."))
    summaries = [s for slug in repo_dirs if (s := generate_repo_combined(slug, gold_counts)) is not None]
    generate_master_19(summaries)


if __name__ == "__main__":
    main()
