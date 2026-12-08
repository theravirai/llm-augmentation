# Three-Condition Comparative Evaluation: `google__gson-2158`

**Verified Target Commit:** `796193d0326a2f44bc314bf24262732ea3e64014` (Improve versioning support documentation and validate version (#2214))

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 50% | 50% | 100% |
| **File Precision** | 100% | 100% | 67% |
| **Exact Match** | ❌ No | ❌ No | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | N/A | 0.0 lines | 0.0 lines |
| **Fault Window Localized (≤25 lines)** | ❌ No | ❌ No | ✅ Yes |
| **Tool Calls Breakdown** | 14 (14 Source, 0 SootUp MCP) | 9 (9 Source, 0 SootUp MCP) | 20 (14 Source, 6 SootUp MCP) |
| **Total Tokens** | 66997 | 96583 | 264568 |
| **Latency** | 52.8s | 26.7s | 87.9s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 4/6 | 0/6 | 4/6 |
| **PASS_TO_PASS** | 0/4 | 0/4 | 0/4 |
| **SWE-bench Resolved** | ❌ No | ❌ No | ❌ No |