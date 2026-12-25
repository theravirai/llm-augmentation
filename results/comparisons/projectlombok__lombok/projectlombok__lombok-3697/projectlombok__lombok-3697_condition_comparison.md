# Three-Condition Comparative Evaluation: `projectlombok__lombok-3697`

**Verified Target Commit:** `fdafa9a0a69009d508578287e53d9cb57edc5deb` (Merge pull request #3690 from Rawi01/eclipse_2024_06)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ❌ No |
| **Min Line Distance** | 1.0 lines | 2.0 lines | 154.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ✅ Yes | ❌ No |
| **Tool Calls Breakdown** | 13 (13 Source, 0 SootUp MCP) | 21 (21 Source, 0 SootUp MCP) | 13 (12 Source, 1 SootUp MCP) |
| **Total Tokens** | 121891 | 307905 | 153238 |
| **Latency** | 57.1s | 151.1s | 72.2s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 1/1 | 1/1 | 0/1 |
| **PASS_TO_PASS** | 34/34 | 34/34 | 34/34 |
| **Initial Resolved (Pass@1)** | ✅ Yes | ✅ Yes | ❌ No |
| **Verification Attempts** | 1 | 1 | 3 |
| **SWE-bench Resolved** | ✅ Yes | ✅ Yes | ❌ No |