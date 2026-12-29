# Three-Condition Comparative Evaluation: `projectlombok__lombok-3602`

**Verified Target Commit:** `f3a4b1b4151a9dd1646f1b170c17f5f29903f45a` (Merge pull request #3600 from Rawi01/eclipse-dependency-download-with-version-support)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 67% | 33% | 100% |
| **File Precision** | 100% | 100% | 75% |
| **Exact Match** | ❌ No | ❌ No | ✅ Yes |
| **Method Hit** | ❌ No | ❌ No | ❌ No |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ❌ No | ❌ No | ✅ Yes |
| **Tool Calls Breakdown** | 6 (6 Source, 0 SootUp MCP) | 7 (7 Source, 0 SootUp MCP) | 8 (7 Source, 1 SootUp MCP) |
| **Total Tokens** | 37745 | 69943 | 87341 |
| **Latency** | 22.6s | 41.6s | 58.5s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Valid (Base Fail)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Passed (Patch)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Impl Retries** | 1 | 2 | 0 |
| **FAIL_TO_PASS** | 1/2 | 1/2 | 2/2 |
| **PASS_TO_PASS** | 0/0 (none in task) | 0/0 (none in task) | 0/0 (none in task) |
| **SWE-bench Resolved** | ❌ No | ❌ No | ✅ Yes |