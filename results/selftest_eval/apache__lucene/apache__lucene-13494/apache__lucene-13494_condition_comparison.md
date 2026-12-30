# Three-Condition Comparative Evaluation: `apache__lucene-13494`

**Verified Target Commit:** `ab291210db08276fef1b52bf7b840d431e96ce08` (Removed changes entry for #13315 entirely as it'll appear in 9.11.1 section, once released.)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ❌ No | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 34.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ❌ No | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 4 (4 Source, 0 SootUp MCP) | 8 (8 Source, 0 SootUp MCP) | 21 (18 Source, 3 SootUp MCP) |
| **Total Tokens** | 27762 | 95265 | 326738 |
| **Latency** | 11.9s | 45.0s | 57.2s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Valid (Base Fail)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Passed (Patch)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Impl Retries** | 2 | 1 | 2 |
| **FAIL_TO_PASS** | 0/1 | 0/1 | 0/1 |
| **PASS_TO_PASS** | 8/8 | 8/8 | 8/8 |
| **SWE-bench Resolved** | ❌ No | ❌ No | ❌ No |