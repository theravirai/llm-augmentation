# Three-Condition Comparative Evaluation: `apache__lucene-11760`

**Verified Target Commit:** `0ea8035612344e861bbdeaffca2255e5e1480a6a` (LUCENE-10592 Better estimate memory for HNSW graph (#11743))

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 9 (9 Source, 0 SootUp MCP) | 5 (5 Source, 0 SootUp MCP) | 21 (18 Source, 3 SootUp MCP) |
| **Total Tokens** | 55744 | 30985 | 342606 |
| **Latency** | 42.0s | 46.9s | 87.0s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Valid (Base Fail)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Passed (Patch)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Impl Retries** | 1 | 1 | 1 |
| **FAIL_TO_PASS** | 0/1 | 0/1 | 0/1 |
| **PASS_TO_PASS** | 11/11 | 11/11 | 11/11 |
| **SWE-bench Resolved** | ❌ No | ❌ No | ❌ No |