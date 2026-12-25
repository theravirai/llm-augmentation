# Three-Condition Comparative Evaluation: `projectlombok__lombok-3052`

**Verified Target Commit:** `ff7b1fbb438dbb378f9e0f725ed5f80fa7b82f55` (Patch getMethodDeclarationNode method instead of individual calls)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 50% | 50% | 50% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ❌ No | ❌ No | ❌ No |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ❌ No | ❌ No | ❌ No |
| **Tool Calls Breakdown** | 11 (11 Source, 0 SootUp MCP) | 10 (10 Source, 0 SootUp MCP) | 20 (14 Source, 6 SootUp MCP) |
| **Total Tokens** | 85991 | 77751 | 229647 |
| **Latency** | 36.8s | 47.3s | 71.6s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ❌ No | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | N/A | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 0/0 | 0/2 | 0/2 |
| **PASS_TO_PASS** | 0/0 (none in task) | 297/302 | 302/302 |
| **Initial Resolved (Pass@1)** | ❌ No | ❌ No | ❌ No |
| **Verification Attempts** | 3 | 3 | 3 |
| **SWE-bench Resolved** | ❌ No | ❌ No | ❌ No |