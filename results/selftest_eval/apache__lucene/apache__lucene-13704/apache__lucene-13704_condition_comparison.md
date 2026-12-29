# Three-Condition Comparative Evaluation: `apache__lucene-13704`

**Verified Target Commit:** `ce4f56e74ad1087df8bdc019fc09d1b40438e8b3` (Add jdk 23-ea to nightly smoke tester run. #13700)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 0% | 0% | 100% |
| **File Precision** | 0% | 0% | 17% |
| **Exact Match** | ❌ No | ❌ No | ✅ Yes |
| **Method Hit** | ❌ No | ❌ No | ❌ No |
| **Min Line Distance** | N/A | N/A | 123.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ❌ No | ❌ No | ❌ No |
| **Tool Calls Breakdown** | 24 (24 Source, 0 SootUp MCP) | 21 (21 Source, 0 SootUp MCP) | 22 (14 Source, 8 SootUp MCP) |
| **Total Tokens** | 354079 | 351602 | 323677 |
| **Latency** | 35.8s | 76.0s | 157.8s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Valid (Base Fail)** | ❌ No | ❌ No | ❌ No |
| **Self-Test Passed (Patch)** | N/A | N/A | N/A |
| **Self-Test Impl Retries** | 0 | 0 | 0 |
| **FAIL_TO_PASS** | 0/0 | 0/1 | 0/1 |
| **PASS_TO_PASS** | 0/0 (none in task) | 39/39 | 32/39 |
| **SWE-bench Resolved** | ❌ No | ❌ No | ❌ No |