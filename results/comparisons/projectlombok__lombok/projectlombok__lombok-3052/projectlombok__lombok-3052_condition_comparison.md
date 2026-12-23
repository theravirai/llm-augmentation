# Three-Condition Comparative Evaluation: `projectlombok__lombok-3052`

**Verified Target Commit:** `ff7b1fbb438dbb378f9e0f725ed5f80fa7b82f55` (Patch getMethodDeclarationNode method instead of individual calls)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 50% | 50% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ❌ No | ❌ No | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ❌ No | ❌ No | ✅ Yes |
| **Tool Calls Breakdown** | 12 (12 Source, 0 SootUp MCP) | 12 (12 Source, 0 SootUp MCP) | 17 (13 Source, 4 SootUp MCP) |
| **Total Tokens** | 100080 | 103161 | 169748 |
| **Latency** | 79.0s | 43.0s | 60.6s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 0/2 | 0/2 | 0/2 |
| **PASS_TO_PASS** | 302/302 | 299/302 | 299/302 |
| **Initial Resolved (Pass@1)** | ❌ No | ❌ No | ❌ No |
| **Verification Attempts** | 3 | 3 | 3 |
| **SWE-bench Resolved** | ❌ No | ❌ No | ❌ No |