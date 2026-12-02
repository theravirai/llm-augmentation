# Three-Condition Comparative Evaluation: `apache__druid-14136`

**Verified Target Commit:** `a7d4162195a630c380d75516c24229cc23e25271` (Compaction: Block input specs not aligned with segmentGranularity. (#14127))

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 33% | 33% | 33% |
| **File Precision** | 100% | 100% | 50% |
| **Exact Match** | ❌ No | ❌ No | ❌ No |
| **Method Hit** | ✅ Yes | ✅ Yes | ❌ No |
| **Min Line Distance** | 12.0 lines | 12.0 lines | 29.0 lines |
| **Fault Window Localized (≤25 lines)** | ❌ No | ❌ No | ❌ No |
| **Tool Calls Breakdown** | 6 (6 Source, 0 SootUp MCP) | 7 (7 Source, 0 SootUp MCP) | 15 (10 Source, 5 SootUp MCP) |
| **Total Tokens** | 41693 | 70923 | 175101 |
| **Latency** | 40.8s | 75.3s | 72.7s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 3/3 | 1/3 | 0/3 |
| **PASS_TO_PASS** | 2/2 | 0/2 | 0/2 |
| **SWE-bench Resolved** | ✅ Yes | ❌ No | ❌ No |