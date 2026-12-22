# Three-Condition Comparative Evaluation: `google__gson-1100`

**Verified Target Commit:** `f0aa1118e9ef66ed324f9a63cdfb551cb4e9eca5` (Java protobuf uses lower camel for all field names. When using reflection to find the generic type of repeated fields, can't use the user specified formats for field name conversion. (#1119))

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ❌ No | ❌ No | ❌ No |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **Fault Window Localized (≤25 lines)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 7 (7 Source, 0 SootUp MCP) | 2 (2 Source, 0 SootUp MCP) | 13 (9 Source, 4 SootUp MCP) |
| **Total Tokens** | 30468 | 23869 | 130174 |
| **Latency** | 14.4s | 23.1s | 38.0s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 1/1 | 1/1 | 1/1 |
| **PASS_TO_PASS** | 2/2 | 2/2 | 2/2 |
| **Initial Resolved (Pass@1)** | ❌ No | ❌ No | ❌ No |
| **Verification Attempts** | 3 | 2 | 2 |
| **SWE-bench Resolved** | ✅ Yes | ✅ Yes | ✅ Yes |