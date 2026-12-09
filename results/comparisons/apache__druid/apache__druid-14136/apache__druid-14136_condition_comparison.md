# Three-Condition Comparative Evaluation: `apache__druid-14136`

**Verified Target Commit:** `a7d4162195a630c380d75516c24229cc23e25271` (Compaction: Block input specs not aligned with segmentGranularity. (#14127))

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 33% | 33% | 33% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ❌ No | ❌ No | ❌ No |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 12.0 lines | 12.0 lines | 12.0 lines |
| **Fault Window Localized (≤25 lines)** | ❌ No | ❌ No | ❌ No |
| **Tool Calls Breakdown** | 8 (8 Source, 0 SootUp MCP) | 4 (4 Source, 0 SootUp MCP) | 13 (11 Source, 2 SootUp MCP) |
| **Total Tokens** | 64425 | 34905 | 183263 |
| **Latency** | 40.9s | 55.0s | 110.0s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ❌ No | ❌ No | ❌ No |
| **FAIL_TO_PASS** | 3/3 | 0/3 | 0/3 |
| **PASS_TO_PASS** | 2/2 | 0/2 | 0/2 |
| **SWE-bench Resolved** | ✅ Yes | ❌ No | ❌ No |