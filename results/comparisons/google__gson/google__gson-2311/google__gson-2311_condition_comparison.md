# Three-Condition Comparative Evaluation: `google__gson-2311`

**Verified Target Commit:** `9f26679e7a96f0bb9952c326b2d9f79ef03ea9f5` (Adds Error Prone to the `maven-compiler-plugin` (#2308))

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **Fault Window Localized (≤25 lines)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 2 (2 Source, 0 SootUp MCP) | 2 (2 Source, 0 SootUp MCP) | 8 (5 Source, 3 SootUp MCP) |
| **Total Tokens** | 7859 | 13460 | 81991 |
| **Latency** | 5.4s | 22.2s | 44.0s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ❌ No | ✅ Yes |
| **FAIL_TO_PASS** | 0/1 | 1/1 | 0/1 |
| **PASS_TO_PASS** | 0/2 | 2/2 | 0/2 |
| **SWE-bench Resolved** | ❌ No | ✅ Yes | ❌ No |