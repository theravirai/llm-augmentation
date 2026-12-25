# Three-Condition Comparative Evaluation: `apache__lucene-12022`

**Verified Target Commit:** `11f2bc205652f1f2b2f61ba286cbfd2d77fd2d1b` (Fix SimpleTextKnnVectorsReader to handle changes introduced in GITHUB#12004 (#12024))

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 0% | 0% | 0% |
| **File Precision** | 0% | 0% | 0% |
| **Exact Match** | ❌ No | ❌ No | ❌ No |
| **Method Hit** | ❌ No | ❌ No | ❌ No |
| **Min Line Distance** | N/A | N/A | N/A |
| **All Files + Fault Region (Method or ≤25L)** | ❌ No | ❌ No | ❌ No |
| **Tool Calls Breakdown** | 25 (25 Source, 0 SootUp MCP) | 21 (21 Source, 0 SootUp MCP) | 30 (25 Source, 5 SootUp MCP) |
| **Total Tokens** | 269772 | 344187 | 302673 |
| **Latency** | 68.6s | 49.3s | 75.8s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 0/1 | 0/1 | 0/1 |
| **PASS_TO_PASS** | 23/23 | 23/23 | 23/23 |
| **Initial Resolved (Pass@1)** | ❌ No | ❌ No | ❌ No |
| **Verification Attempts** | 3 | 3 | 3 |
| **SWE-bench Resolved** | ❌ No | ❌ No | ❌ No |