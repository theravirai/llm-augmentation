# Three-Condition Comparative Evaluation: `projectlombok__lombok-3594`

**Verified Target Commit:** `2773ed5943f3ca3055c915dda325b0503944e9b0` ([changelog] [#3529] Record this bug fixed in previous commit in the changelog)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ❌ No |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 597.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ✅ Yes | ❌ No |
| **Tool Calls Breakdown** | 17 (17 Source, 0 SootUp MCP) | 22 (22 Source, 0 SootUp MCP) | 19 (17 Source, 2 SootUp MCP) |
| **Total Tokens** | 193868 | 280597 | 329039 |
| **Latency** | 73.0s | 99.2s | 96.0s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 0/1 | 0/1 | 0/1 |
| **PASS_TO_PASS** | 2/2 | 2/2 | 0/2 |
| **Initial Resolved (Pass@1)** | ❌ No | ❌ No | ❌ No |
| **Verification Attempts** | 3 | 3 | 3 |
| **SWE-bench Resolved** | ❌ No | ❌ No | ❌ No |