# Three-Condition Comparative Evaluation: `apache__lucene-12196`

**Verified Target Commit:** `0651d25713dde144df6541663b18accbc93cdc64` (Fixup TestLongValueFacetCounts after GITHUB#11744. (#12192))

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ❌ No | ❌ No | ❌ No |
| **Min Line Distance** | 24.0 lines | 27.0 lines | 26.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ❌ No | ❌ No |
| **Tool Calls Breakdown** | 6 (6 Source, 0 SootUp MCP) | 3 (3 Source, 0 SootUp MCP) | 7 (5 Source, 2 SootUp MCP) |
| **Total Tokens** | 38457 | 20232 | 54591 |
| **Latency** | 26.0s | 43.4s | 48.8s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Valid (Base Fail)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Passed (Patch)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Impl Retries** | 1 | 1 | 1 |
| **FAIL_TO_PASS** | 1/1 | 1/1 | 1/1 |
| **PASS_TO_PASS** | 11/11 | 11/11 | 11/11 |
| **SWE-bench Resolved** | ✅ Yes | ✅ Yes | ✅ Yes |