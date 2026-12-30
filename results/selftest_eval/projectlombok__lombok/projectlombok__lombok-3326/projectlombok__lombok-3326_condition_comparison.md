# Three-Condition Comparative Evaluation: `projectlombok__lombok-3326`

**Verified Target Commit:** `9e6f66c557205bff3c87eefb4c7a7631d0b89ff0` (Merge pull request #3325 from Rawi01/builder-default-array)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 50% | 50% | 50% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ❌ No | ❌ No | ❌ No |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ❌ No | ❌ No | ❌ No |
| **Tool Calls Breakdown** | 4 (4 Source, 0 SootUp MCP) | 6 (6 Source, 0 SootUp MCP) | 10 (7 Source, 3 SootUp MCP) |
| **Total Tokens** | 30927 | 55158 | 101600 |
| **Latency** | 36.2s | 43.3s | 71.0s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ❌ No | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | N/A | ✅ Yes |
| **Self-Test Valid (Base Fail)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Passed (Patch)** | ❌ No | N/A | ❌ No |
| **Self-Test Impl Retries** | 2 | 0 | 2 |
| **FAIL_TO_PASS** | 1/1 | 0/0 | 0/1 |
| **PASS_TO_PASS** | 3/4 | 0/0 (none in task) | 3/4 |
| **SWE-bench Resolved** | ❌ No | ❌ No | ❌ No |