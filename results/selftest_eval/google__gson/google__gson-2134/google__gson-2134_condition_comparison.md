# Three-Condition Comparative Evaluation: `google__gson-2134`

**Verified Target Commit:** `96ab171eb48dcea94fd9b8f425f65c531e6c3aad` (Add explicit support for floats in JsonWriter. (#2130))

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 3 (3 Source, 0 SootUp MCP) | 4 (4 Source, 0 SootUp MCP) | 7 (4 Source, 3 SootUp MCP) |
| **Total Tokens** | 15570 | 34051 | 74756 |
| **Latency** | 11.8s | 22.9s | 32.8s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Valid (Base Fail)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Passed (Patch)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Impl Retries** | 0 | 0 | 0 |
| **FAIL_TO_PASS** | 2/2 | 2/2 | 2/2 |
| **PASS_TO_PASS** | 1/1 | 1/1 | 1/1 |
| **SWE-bench Resolved** | ✅ Yes | ✅ Yes | ✅ Yes |