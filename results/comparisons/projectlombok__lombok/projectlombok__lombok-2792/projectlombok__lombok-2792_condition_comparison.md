# Three-Condition Comparative Evaluation: `projectlombok__lombok-2792`

**Verified Target Commit:** `9b3e84717d301d7a6829420f5849cf1465e73131` (Merge pull request #2793 from Rawi01/license)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 50% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 54.0 lines | 60.0 lines | 62.0 lines |
| **Fault Window Localized (≤25 lines)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 7 (7 Source, 0 SootUp MCP) | 6 (6 Source, 0 SootUp MCP) | 11 (9 Source, 2 SootUp MCP) |
| **Total Tokens** | 36889 | 57441 | 131965 |
| **Latency** | 16.6s | 36.0s | 53.5s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ❌ No |
| **FAIL_TO_PASS** | 0/1 | 0/1 | 0/0 |
| **PASS_TO_PASS** | 297/300 | 299/300 | 0/0 (none in task) |
| **Initial Resolved (Pass@1)** | ❌ No | ❌ No | ❌ No |
| **Verification Attempts** | 3 | 3 | 3 |
| **SWE-bench Resolved** | ❌ No | ❌ No | ❌ No |