# Three-Condition Comparative Evaluation: `apache__lucene-12626`

**Verified Target Commit:** `de820b67cc6d7fc90446affeb756e70a2ddf6b92` (Fix CheckIndex to detect major corruption with old (not the latest) commit point (#12530))

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ❌ No | ❌ No | ❌ No |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 8 (8 Source, 0 SootUp MCP) | 3 (3 Source, 0 SootUp MCP) | 17 (14 Source, 3 SootUp MCP) |
| **Total Tokens** | 46323 | 20872 | 159794 |
| **Latency** | 22.2s | 38.7s | 65.4s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 1/1 | 1/1 | 1/1 |
| **PASS_TO_PASS** | 106/106 | 106/106 | 106/106 |
| **SWE-bench Resolved** | ✅ Yes | ✅ Yes | ✅ Yes |