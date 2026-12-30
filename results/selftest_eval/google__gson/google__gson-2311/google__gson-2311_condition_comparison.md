# Three-Condition Comparative Evaluation: `google__gson-2311`

**Verified Target Commit:** `9f26679e7a96f0bb9952c326b2d9f79ef03ea9f5` (Adds Error Prone to the `maven-compiler-plugin` (#2308))

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 3 (3 Source, 0 SootUp MCP) | 3 (3 Source, 0 SootUp MCP) | 5 (4 Source, 1 SootUp MCP) |
| **Total Tokens** | 13503 | 19403 | 35058 |
| **Latency** | 15.9s | 13.1s | 19.1s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ❌ No | ✅ Yes | ❌ No |
| **Self-Test Valid (Base Fail)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Passed (Patch)** | N/A | ✅ Yes | N/A |
| **Self-Test Impl Retries** | 0 | 0 | 0 |
| **FAIL_TO_PASS** | 1/1 | 0/1 | 1/1 |
| **PASS_TO_PASS** | 2/2 | 0/2 | 2/2 |
| **SWE-bench Resolved** | ✅ Yes | ❌ No | ✅ Yes |