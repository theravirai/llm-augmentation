# Three-Condition Comparative Evaluation: `apache__druid-15402`

**Verified Target Commit:** `1df53d6eb30a019fff69a5ff7533ebbd998a438d` (fix physical memory detection on OSX (#15405))

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ❌ No | ❌ No | ❌ No |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 71.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ✅ Yes | ❌ No |
| **Tool Calls Breakdown** | 8 (8 Source, 0 SootUp MCP) | 22 (22 Source, 0 SootUp MCP) | 22 (20 Source, 2 SootUp MCP) |
| **Total Tokens** | 44960 | 270190 | 343590 |
| **Latency** | 46.2s | 140.7s | 107.2s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 1/1 | 1/1 | 1/1 |
| **PASS_TO_PASS** | 2/2 | 2/2 | 2/2 |
| **SWE-bench Resolved** | ✅ Yes | ✅ Yes | ✅ Yes |