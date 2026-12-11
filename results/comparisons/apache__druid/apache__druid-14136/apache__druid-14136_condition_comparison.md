# Three-Condition Comparative Evaluation: `apache__druid-14136`

**Verified Target Commit:** `a7d4162195a630c380d75516c24229cc23e25271` (Compaction: Block input specs not aligned with segmentGranularity. (#14127))

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 33% | 33% | 33% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ❌ No | ❌ No | ❌ No |
| **Method Hit** | ✅ Yes | ❌ No | ✅ Yes |
| **Min Line Distance** | 29.0 lines | 12.0 lines | 12.0 lines |
| **Fault Window Localized (≤25 lines)** | ❌ No | ❌ No | ❌ No |
| **Tool Calls Breakdown** | 6 (6 Source, 0 SootUp MCP) | 8 (8 Source, 0 SootUp MCP) | 13 (11 Source, 2 SootUp MCP) |
| **Total Tokens** | 42718 | 96559 | 183263 |
| **Latency** | 41.0s | 82.3s | 110.0s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ❌ No |
| **FAIL_TO_PASS** | 1/3 | 0/3 | 0/3 |
| **PASS_TO_PASS** | 0/2 | 0/2 | 0/2 |
| **SWE-bench Resolved** | ❌ No | ❌ No | ❌ No |