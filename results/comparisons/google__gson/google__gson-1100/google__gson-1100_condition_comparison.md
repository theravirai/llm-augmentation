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
| **Tool Calls Breakdown** | 2 (2 Source, 0 SootUp MCP) | 2 (2 Source, 0 SootUp MCP) | 12 (9 Source, 3 SootUp MCP) |
| **Total Tokens** | 6078 | 15672 | 123386 |
| **Latency** | 8.9s | 35.8s | 62.9s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ❌ No | ❌ No | ❌ No |
| **FAIL_TO_PASS** | 0/1 | 0/1 | 0/1 |
| **PASS_TO_PASS** | 0/2 | 0/2 | 0/2 |
| **SWE-bench Resolved** | ❌ No | ❌ No | ❌ No |