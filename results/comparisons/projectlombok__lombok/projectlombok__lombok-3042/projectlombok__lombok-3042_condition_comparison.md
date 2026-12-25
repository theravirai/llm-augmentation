# Three-Condition Comparative Evaluation: `projectlombok__lombok-3042`

**Verified Target Commit:** `5155060ddf48b683a902b9d354d0fd07df7a79a1` ([fixes #3043] Add null check for end positions)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 50% | 50% | 50% |
| **File Precision** | 100% | 100% | 14% |
| **Exact Match** | ❌ No | ❌ No | ❌ No |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ❌ No | ❌ No | ❌ No |
| **Tool Calls Breakdown** | 12 (12 Source, 0 SootUp MCP) | 6 (6 Source, 0 SootUp MCP) | 19 (16 Source, 3 SootUp MCP) |
| **Total Tokens** | 99611 | 63959 | 343717 |
| **Latency** | 150.2s | 42.9s | 105.2s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 1/1 | 1/1 | 1/1 |
| **PASS_TO_PASS** | 301/301 | 301/301 | 301/301 |
| **Initial Resolved (Pass@1)** | ✅ Yes | ✅ Yes | ❌ No |
| **Verification Attempts** | 1 | 1 | 2 |
| **SWE-bench Resolved** | ✅ Yes | ✅ Yes | ✅ Yes |