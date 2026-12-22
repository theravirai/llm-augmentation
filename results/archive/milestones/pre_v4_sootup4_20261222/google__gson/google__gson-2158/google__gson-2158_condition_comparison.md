# Three-Condition Comparative Evaluation: `google__gson-2158`

**Verified Target Commit:** `796193d0326a2f44bc314bf24262732ea3e64014` (Improve versioning support documentation and validate version (#2214))

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 50% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ❌ No | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **Fault Window Localized (≤25 lines)** | ❌ No | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 15 (15 Source, 0 SootUp MCP) | 14 (14 Source, 0 SootUp MCP) | 18 (16 Source, 2 SootUp MCP) |
| **Total Tokens** | 81750 | 212384 | 210242 |
| **Latency** | 25.9s | 41.1s | 48.3s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 4/6 | 6/6 | 6/6 |
| **PASS_TO_PASS** | 0/4 | 4/4 | 4/4 |
| **Initial Resolved (Pass@1)** | ❌ No | ✅ Yes | ✅ Yes |
| **Verification Attempts** | 3 | 1 | 1 |
| **SWE-bench Resolved** | ❌ No | ✅ Yes | ✅ Yes |