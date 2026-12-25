# Three-Condition Comparative Evaluation: `projectlombok__lombok-3350`

**Verified Target Commit:** `984cd1d5cf0af7263efaf167dc308ab59406cd68` ([trivial] code style)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 0% | 33% | 0% |
| **File Precision** | 0% | 100% | 0% |
| **Exact Match** | ❌ No | ❌ No | ❌ No |
| **Method Hit** | ❌ No | ❌ No | ❌ No |
| **Min Line Distance** | N/A | 22.0 lines | N/A |
| **All Files + Fault Region (Method or ≤25L)** | ❌ No | ❌ No | ❌ No |
| **Tool Calls Breakdown** | 28 (28 Source, 0 SootUp MCP) | 16 (16 Source, 0 SootUp MCP) | 19 (18 Source, 1 SootUp MCP) |
| **Total Tokens** | 333510 | 169380 | 335706 |
| **Latency** | 69.2s | 63.6s | 83.6s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 0/1 | 0/1 | 0/1 |
| **PASS_TO_PASS** | 2/2 | 2/2 | 2/2 |
| **Initial Resolved (Pass@1)** | ❌ No | ❌ No | ❌ No |
| **Verification Attempts** | 3 | 3 | 3 |
| **SWE-bench Resolved** | ❌ No | ❌ No | ❌ No |