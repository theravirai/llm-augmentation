# Three-Condition Comparative Evaluation: `projectlombok__lombok-3486`

**Verified Target Commit:** `28e5ddb075b61525ba686f3ed6ecbf7f762fc558` ([#3314] Add line to changelog)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 25% | 25% | 25% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ❌ No | ❌ No | ❌ No |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ❌ No | ❌ No | ❌ No |
| **Tool Calls Breakdown** | 17 (17 Source, 0 SootUp MCP) | 22 (22 Source, 0 SootUp MCP) | 21 (14 Source, 7 SootUp MCP) |
| **Total Tokens** | 193455 | 257664 | 345673 |
| **Latency** | 37.9s | 78.1s | 119.2s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ❌ No | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | N/A | ✅ Yes |
| **Self-Test Valid (Base Fail)** | ❌ No | ❌ No | ❌ No |
| **Self-Test Passed (Patch)** | N/A | N/A | N/A |
| **Self-Test Impl Retries** | 0 | 0 | 0 |
| **FAIL_TO_PASS** | 1/1 | 0/0 | 1/1 |
| **PASS_TO_PASS** | 328/328 | 0/0 (none in task) | 328/328 |
| **SWE-bench Resolved** | ✅ Yes | ❌ No | ✅ Yes |