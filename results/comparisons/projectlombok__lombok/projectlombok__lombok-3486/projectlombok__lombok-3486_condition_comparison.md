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
| **Tool Calls Breakdown** | 15 (15 Source, 0 SootUp MCP) | 12 (12 Source, 0 SootUp MCP) | 25 (22 Source, 3 SootUp MCP) |
| **Total Tokens** | 121558 | 97814 | 305966 |
| **Latency** | 32.8s | 37.5s | 58.0s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ❌ No | ✅ Yes |
| **FAIL_TO_PASS** | 1/1 | 0/0 | 1/1 |
| **PASS_TO_PASS** | 328/328 | 0/0 (none in task) | 328/328 |
| **Initial Resolved (Pass@1)** | ✅ Yes | ❌ No | ✅ Yes |
| **Verification Attempts** | 1 | 3 | 1 |
| **SWE-bench Resolved** | ✅ Yes | ❌ No | ✅ Yes |