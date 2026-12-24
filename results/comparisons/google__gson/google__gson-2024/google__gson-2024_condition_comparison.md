# Three-Condition Comparative Evaluation: `google__gson-2024`

**Verified Target Commit:** `16b42ff5805074126c2e5484450c182773e408a2` (Update Caliper dependency; disable automatic result upload (#2019))

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ❌ No | ❌ No | ❌ No |
| **Min Line Distance** | 2.0 lines | 0.0 lines | 3.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 3 (3 Source, 0 SootUp MCP) | 2 (2 Source, 0 SootUp MCP) | 6 (3 Source, 3 SootUp MCP) |
| **Total Tokens** | 10816 | 14323 | 49570 |
| **Latency** | 15.5s | 18.6s | 30.6s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 3/3 | 3/3 | 3/3 |
| **PASS_TO_PASS** | 0/0 (none in task) | 0/0 (none in task) | 0/0 (none in task) |
| **SWE-bench Resolved** | ✅ Yes | ✅ Yes | ✅ Yes |