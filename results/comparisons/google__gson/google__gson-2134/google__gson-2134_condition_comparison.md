# Three-Condition Comparative Evaluation: `google__gson-2134`

**Verified Target Commit:** `96ab171eb48dcea94fd9b8f425f65c531e6c3aad` (Add explicit support for floats in JsonWriter. (#2130))

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 33% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 5.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 5 (5 Source, 0 SootUp MCP) | 3 (3 Source, 0 SootUp MCP) | 8 (6 Source, 2 SootUp MCP) |
| **Total Tokens** | 32219 | 23487 | 84544 |
| **Latency** | 37.6s | 13.0s | 36.8s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 2/2 | 2/2 | 2/2 |
| **PASS_TO_PASS** | 1/1 | 1/1 | 1/1 |
| **SWE-bench Resolved** | ✅ Yes | ✅ Yes | ✅ Yes |