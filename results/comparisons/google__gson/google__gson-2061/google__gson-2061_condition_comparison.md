# Three-Condition Comparative Evaluation: `google__gson-2061`

**Verified Target Commit:** `be0a1f4ff74bcd01580887cc9f3ec592d773f24c` (Remove Gradle build support (#2063))

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 50% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ❌ No | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ❌ No | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 5 (5 Source, 0 SootUp MCP) | 4 (4 Source, 0 SootUp MCP) | 9 (7 Source, 2 SootUp MCP) |
| **Total Tokens** | 21511 | 26912 | 69829 |
| **Latency** | 11.5s | 22.6s | 15.9s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 1/2 | 2/2 | 2/2 |
| **PASS_TO_PASS** | 0/4 | 4/4 | 4/4 |
| **Initial Resolved (Pass@1)** | ❌ No | ✅ Yes | ✅ Yes |
| **Verification Attempts** | 3 | 1 | 1 |
| **SWE-bench Resolved** | ❌ No | ✅ Yes | ✅ Yes |