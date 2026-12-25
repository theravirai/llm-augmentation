# Three-Condition Comparative Evaluation: `projectlombok__lombok-3674`

**Verified Target Commit:** `c61a404b410bd482fcd6a48d303fb483932214d0` ([trivial])

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 50% | 50% | 50% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ❌ No | ❌ No | ❌ No |
| **Min Line Distance** | 18.0 lines | 17.0 lines | 17.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 16 (16 Source, 0 SootUp MCP) | 9 (9 Source, 0 SootUp MCP) | 22 (20 Source, 2 SootUp MCP) |
| **Total Tokens** | 191431 | 93975 | 373435 |
| **Latency** | 150.2s | 85.9s | 152.7s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 0/2 | 0/2 | 0/2 |
| **PASS_TO_PASS** | 1/1 | 1/1 | 1/1 |
| **Initial Resolved (Pass@1)** | ❌ No | ❌ No | ❌ No |
| **Verification Attempts** | 3 | 3 | 3 |
| **SWE-bench Resolved** | ❌ No | ❌ No | ❌ No |