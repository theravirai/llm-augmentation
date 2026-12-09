# Three-Condition Comparative Evaluation: `google__gson-2158`

**Verified Target Commit:** `796193d0326a2f44bc314bf24262732ea3e64014` (Improve versioning support documentation and validate version (#2214))

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 50% | 100% | 100% |
| **File Precision** | 100% | 67% | 67% |
| **Exact Match** | ❌ No | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | N/A | 0.0 lines | 0.0 lines |
| **Fault Window Localized (≤25 lines)** | ❌ No | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 18 (18 Source, 0 SootUp MCP) | 8 (8 Source, 0 SootUp MCP) | 16 (11 Source, 5 SootUp MCP) |
| **Total Tokens** | 105974 | 90119 | 188646 |
| **Latency** | 40.5s | 23.7s | 74.2s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 4/6 | 6/6 | 6/6 |
| **PASS_TO_PASS** | 0/4 | 4/4 | 4/4 |
| **SWE-bench Resolved** | ❌ No | ✅ Yes | ✅ Yes |