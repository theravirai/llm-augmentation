# Three-Condition Comparative Evaluation: `projectlombok__lombok-3215`

**Verified Target Commit:** `f090e50d0d5d75c121b6170927b1e776160eb37d` ([tests] testing eclipse-full works on more platforms.)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ❌ No | ❌ No | ❌ No |
| **Min Line Distance** | 466.0 lines | 474.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ❌ No | ❌ No | ✅ Yes |
| **Tool Calls Breakdown** | 17 (17 Source, 0 SootUp MCP) | 14 (14 Source, 0 SootUp MCP) | 21 (19 Source, 2 SootUp MCP) |
| **Total Tokens** | 257889 | 154571 | 297021 |
| **Latency** | 159.8s | 65.9s | 96.0s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ❌ No | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | N/A | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 0/0 | 0/1 | 0/1 |
| **PASS_TO_PASS** | 0/0 (none in task) | 282/311 | 282/311 |
| **Initial Resolved (Pass@1)** | ❌ No | ❌ No | ❌ No |
| **Verification Attempts** | 3 | 3 | 3 |
| **SWE-bench Resolved** | ❌ No | ❌ No | ❌ No |