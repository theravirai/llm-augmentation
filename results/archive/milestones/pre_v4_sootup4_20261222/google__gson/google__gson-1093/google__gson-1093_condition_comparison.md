# Three-Condition Comparative Evaluation: `google__gson-1093`

**Verified Target Commit:** `0aaef0fd1bb1b9729543dc40168adfb829eb75a4` ([maven-release-plugin] prepare for next development iteration)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ❌ No | ❌ No |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **Fault Window Localized (≤25 lines)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 3 (3 Source, 0 SootUp MCP) | 5 (5 Source, 0 SootUp MCP) | 11 (7 Source, 4 SootUp MCP) |
| **Total Tokens** | 16156 | 44784 | 141525 |
| **Latency** | 11.6s | 49.3s | 56.0s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 1/1 | 1/1 | 1/1 |
| **PASS_TO_PASS** | 4/4 | 4/4 | 4/4 |
| **SWE-bench Resolved** | ✅ Yes | ✅ Yes | ✅ Yes |