# Three-Condition Comparative Evaluation: `apache__lucene-13301`

**Verified Target Commit:** `0345fcabb3ceb71fb39c1aa77502bae220f259ca` (UnifiedHighlighter highlight on multiple fields (#13268))

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 40% | 40% | 40% |
| **File Precision** | 100% | 100% | 40% |
| **Exact Match** | ❌ No | ❌ No | ❌ No |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ❌ No | ❌ No | ❌ No |
| **Tool Calls Breakdown** | 8 (8 Source, 0 SootUp MCP) | 11 (11 Source, 0 SootUp MCP) | 16 (13 Source, 3 SootUp MCP) |
| **Total Tokens** | 41146 | 106580 | 167522 |
| **Latency** | 21.7s | 51.4s | 72.3s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Valid (Base Fail)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Passed (Patch)** | ✅ Yes | ✅ Yes | ❌ No |
| **Self-Test Impl Retries** | 2 | 1 | 2 |
| **FAIL_TO_PASS** | 0/1 | 0/1 | 0/1 |
| **PASS_TO_PASS** | 0/0 (none in task) | 0/0 (none in task) | 0/0 (none in task) |
| **SWE-bench Resolved** | ❌ No | ❌ No | ❌ No |