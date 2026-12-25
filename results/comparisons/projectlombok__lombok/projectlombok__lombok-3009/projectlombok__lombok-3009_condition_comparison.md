# Three-Condition Comparative Evaluation: `projectlombok__lombok-3009`

**Verified Target Commit:** `8bbac04478cb088eedceb4c63dcb45e30f0948ed` (Merge pull request #2998 from YonatanSherwin/fixingBeansSpecTests)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ❌ No | ❌ No | ❌ No |
| **Min Line Distance** | 71.0 lines | 72.0 lines | 72.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ❌ No | ❌ No | ❌ No |
| **Tool Calls Breakdown** | 5 (5 Source, 0 SootUp MCP) | 5 (5 Source, 0 SootUp MCP) | 9 (8 Source, 1 SootUp MCP) |
| **Total Tokens** | 27496 | 33509 | 96801 |
| **Latency** | 37.9s | 38.1s | 60.5s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 1/1 | 1/1 | 1/1 |
| **PASS_TO_PASS** | 322/322 | 321/322 | 321/322 |
| **Initial Resolved (Pass@1)** | ❌ No | ❌ No | ❌ No |
| **Verification Attempts** | 2 | 3 | 3 |
| **SWE-bench Resolved** | ✅ Yes | ❌ No | ❌ No |