# Three-Condition Comparative Evaluation: `apache__druid-16875`

**Verified Target Commit:** `483a03f26c7221f10493d86715985a58e61af967` (Web console: Server context defaults (#16868))

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ❌ No |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 12 (12 Source, 0 SootUp MCP) | 8 (8 Source, 0 SootUp MCP) | 21 (19 Source, 2 SootUp MCP) |
| **Total Tokens** | 92365 | 66072 | 332521 |
| **Latency** | 79.5s | 61.4s | 126.9s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ❌ No | ✅ Yes | ❌ No |
| **Baseline Smoke Test** | N/A | ✅ Yes | N/A |
| **FAIL_TO_PASS** | 0/1 | 0/1 | 0/1 |
| **PASS_TO_PASS** | 0/2 | 0/2 | 0/2 |
| **Initial Resolved (Pass@1)** | ❌ No | ❌ No | ❌ No |
| **Verification Attempts** | 3 | 3 | 3 |
| **SWE-bench Resolved** | ❌ No | ❌ No | ❌ No |