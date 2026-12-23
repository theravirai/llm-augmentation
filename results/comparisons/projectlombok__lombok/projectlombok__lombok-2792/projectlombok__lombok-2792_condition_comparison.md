# Three-Condition Comparative Evaluation: `projectlombok__lombok-2792`

**Verified Target Commit:** `9b3e84717d301d7a6829420f5849cf1465e73131` (Merge pull request #2793 from Rawi01/license)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 60.0 lines | 60.0 lines | 67.0 lines |
| **Fault Window Localized (≤25 lines)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 10 (10 Source, 0 SootUp MCP) | 4 (4 Source, 0 SootUp MCP) | 14 (8 Source, 6 SootUp MCP) |
| **Total Tokens** | 70813 | 23003 | 113888 |
| **Latency** | 68.4s | 37.8s | 58.3s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 0/1 | 0/1 | 0/1 |
| **PASS_TO_PASS** | 300/300 | 300/300 | 300/300 |
| **Initial Resolved (Pass@1)** | ❌ No | ❌ No | ❌ No |
| **Verification Attempts** | 3 | 3 | 3 |
| **SWE-bench Resolved** | ❌ No | ❌ No | ❌ No |