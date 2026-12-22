# Three-Condition Comparative Evaluation: `google__gson-2061`

**Verified Target Commit:** `be0a1f4ff74bcd01580887cc9f3ec592d773f24c` (Remove Gradle build support (#2063))

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 50% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ❌ No | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **Fault Window Localized (≤25 lines)** | ❌ No | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 6 (6 Source, 0 SootUp MCP) | 5 (5 Source, 0 SootUp MCP) | 10 (8 Source, 2 SootUp MCP) |
| **Total Tokens** | 35176 | 32852 | 76837 |
| **Latency** | 13.2s | 24.0s | 33.4s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 1/2 | 2/2 | 2/2 |
| **PASS_TO_PASS** | 0/4 | 4/4 | 4/4 |
| **SWE-bench Resolved** | ❌ No | ✅ Yes | ✅ Yes |