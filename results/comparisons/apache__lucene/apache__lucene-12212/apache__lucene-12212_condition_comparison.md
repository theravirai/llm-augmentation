# Three-Condition Comparative Evaluation: `apache__lucene-12212`

**Verified Target Commit:** `b84b360f588c60e2ebdcaa2ce2e6d49f99dd9deb` (Upgrade forbiddenapis to version 3.5 (#12215))

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 4 (4 Source, 0 SootUp MCP) | 5 (5 Source, 0 SootUp MCP) | 14 (12 Source, 2 SootUp MCP) |
| **Total Tokens** | 22887 | 44543 | 199616 |
| **Latency** | 14.5s | 38.1s | 69.0s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 1/1 | 1/1 | 1/1 |
| **PASS_TO_PASS** | 10/10 | 10/10 | 10/10 |
| **SWE-bench Resolved** | ✅ Yes | ✅ Yes | ✅ Yes |