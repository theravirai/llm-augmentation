# Three-Condition Comparative Evaluation: `projectlombok__lombok-3479`

**Verified Target Commit:** `8e55a957589cf1a45d6c3890c1d5d0d1b51558b0` (Merge pull request #3478 from Rawi01/extensionmethod-widening)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 50% | 100% | 50% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ❌ No | ✅ Yes | ❌ No |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ❌ No | ✅ Yes | ❌ No |
| **Tool Calls Breakdown** | 10 (10 Source, 0 SootUp MCP) | 8 (8 Source, 0 SootUp MCP) | 10 (8 Source, 2 SootUp MCP) |
| **Total Tokens** | 58701 | 53767 | 104692 |
| **Latency** | 43.0s | 41.7s | 35.6s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 1/1 | 1/1 | 1/1 |
| **PASS_TO_PASS** | 2/2 | 2/2 | 2/2 |
| **SWE-bench Resolved** | ✅ Yes | ✅ Yes | ✅ Yes |