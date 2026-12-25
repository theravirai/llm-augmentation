# Three-Condition Comparative Evaluation: `projectlombok__lombok-2792`

**Verified Target Commit:** `9b3e84717d301d7a6829420f5849cf1465e73131` (Merge pull request #2793 from Rawi01/license)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 50% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 60.0 lines | 60.0 lines | 113.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 14 (14 Source, 0 SootUp MCP) | 2 (2 Source, 0 SootUp MCP) | 19 (15 Source, 4 SootUp MCP) |
| **Total Tokens** | 114197 | 11664 | 284065 |
| **Latency** | 42.3s | 34.1s | 109.2s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ❌ No | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | N/A | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 0/0 | 0/1 | 0/1 |
| **PASS_TO_PASS** | 0/0 (none in task) | 300/300 | 300/300 |
| **Initial Resolved (Pass@1)** | ❌ No | ❌ No | ❌ No |
| **Verification Attempts** | 3 | 3 | 3 |
| **SWE-bench Resolved** | ❌ No | ❌ No | ❌ No |