# Three-Condition Comparative Evaluation: `apache__lucene-13170`

**Verified Target Commit:** `3f4413567d2d41ecee16fcfe2c91a4b84bec0df8` (Fix TestFloatVectorSimilarityQuery.testBoostQuery (#13176))

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 3 (3 Source, 0 SootUp MCP) | 4 (4 Source, 0 SootUp MCP) | 12 (10 Source, 2 SootUp MCP) |
| **Total Tokens** | 13356 | 21914 | 117564 |
| **Latency** | 16.8s | 47.9s | 65.1s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ❌ No | ✅ Yes | ✅ Yes |
| **Self-Test Valid (Base Fail)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Passed (Patch)** | N/A | ✅ Yes | ✅ Yes |
| **Self-Test Impl Retries** | 1 | 1 | 1 |
| **FAIL_TO_PASS** | 0/1 | 1/1 | 1/1 |
| **PASS_TO_PASS** | 7/8 | 8/8 | 8/8 |
| **SWE-bench Resolved** | ❌ No | ✅ Yes | ✅ Yes |