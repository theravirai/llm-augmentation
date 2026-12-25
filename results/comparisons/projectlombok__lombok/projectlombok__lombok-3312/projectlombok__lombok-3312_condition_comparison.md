# Three-Condition Comparative Evaluation: `projectlombok__lombok-3312`

**Verified Target Commit:** `b69ff85b9494a1a05a5763ef53069437328d443a` (Merge pull request #3299 from YassinHajaj/master)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 0% | 100% | 100% |
| **File Precision** | 0% | 100% | 100% |
| **Exact Match** | ❌ No | ✅ Yes | ✅ Yes |
| **Method Hit** | ❌ No | ❌ No | ❌ No |
| **Min Line Distance** | N/A | 55.0 lines | 36.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ❌ No | ❌ No | ❌ No |
| **Tool Calls Breakdown** | 10 (10 Source, 0 SootUp MCP) | 8 (8 Source, 0 SootUp MCP) | 11 (9 Source, 2 SootUp MCP) |
| **Total Tokens** | 82410 | 100481 | 117173 |
| **Latency** | 91.5s | 109.7s | 101.3s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 0/1 | 1/1 | 1/1 |
| **PASS_TO_PASS** | 8/8 | 6/8 | 8/8 |
| **Initial Resolved (Pass@1)** | ❌ No | ❌ No | ✅ Yes |
| **Verification Attempts** | 3 | 3 | 1 |
| **SWE-bench Resolved** | ❌ No | ❌ No | ✅ Yes |