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
| **Tool Calls Breakdown** | 2 (2 Source, 0 SootUp MCP) | 2 (2 Source, 0 SootUp MCP) | 7 (3 Source, 4 SootUp MCP) |
| **Total Tokens** | 7907 | 20503 | 69865 |
| **Latency** | 6.1s | 27.3s | 35.8s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ❌ No | ❌ No | ❌ No |
| **FAIL_TO_PASS** | 1/1 | 1/1 | 1/1 |
| **PASS_TO_PASS** | 2/2 | 2/2 | 2/2 |
| **Initial Resolved (Pass@1)** | ✅ Yes | ❌ No | ❌ No |
| **Verification Attempts** | 1 | 2 | 3 |
| **SWE-bench Resolved** | ✅ Yes | ✅ Yes | ✅ Yes |