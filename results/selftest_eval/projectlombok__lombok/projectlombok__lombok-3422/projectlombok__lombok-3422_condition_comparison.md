# Three-Condition Comparative Evaluation: `projectlombok__lombok-3422`

**Verified Target Commit:** `dbd6ad41df78e1c1491be60ec0166ceb3bd8bb05` (Merge pull request #3387 from jeff87218/master)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ❌ No | ❌ No | ❌ No |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 4 (4 Source, 0 SootUp MCP) | 6 (6 Source, 0 SootUp MCP) | 8 (6 Source, 2 SootUp MCP) |
| **Total Tokens** | 20858 | 52958 | 87366 |
| **Latency** | 22.6s | 42.4s | 83.4s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ❌ No | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | N/A | ✅ Yes |
| **Self-Test Valid (Base Fail)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Passed (Patch)** | ❌ No | N/A | ❌ No |
| **Self-Test Impl Retries** | 2 | 2 | 2 |
| **FAIL_TO_PASS** | 1/1 | 0/0 | 1/1 |
| **PASS_TO_PASS** | 1/1 | 0/0 (none in task) | 1/1 |
| **SWE-bench Resolved** | ✅ Yes | ❌ No | ✅ Yes |