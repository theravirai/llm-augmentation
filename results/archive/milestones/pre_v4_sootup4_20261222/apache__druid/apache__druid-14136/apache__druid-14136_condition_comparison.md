# Three-Condition Comparative Evaluation: `apache__druid-14136`

**Verified Target Commit:** `a7d4162195a630c380d75516c24229cc23e25271` (Compaction: Block input specs not aligned with segmentGranularity. (#14127))

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 33% | 33% | 33% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ❌ No | ❌ No | ❌ No |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 12.0 lines | 29.0 lines | 29.0 lines |
| **Fault Window Localized (≤25 lines)** | ❌ No | ❌ No | ❌ No |
| **Tool Calls Breakdown** | 9 (9 Source, 0 SootUp MCP) | 11 (11 Source, 0 SootUp MCP) | 16 (14 Source, 2 SootUp MCP) |
| **Total Tokens** | 73324 | 121428 | 197745 |
| **Latency** | 24.3s | 62.4s | 68.0s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 1/3 | 3/3 | 3/3 |
| **PASS_TO_PASS** | 0/2 | 2/2 | 2/2 |
| **Initial Resolved (Pass@1)** | ❌ No | ❌ No | ✅ Yes |
| **Verification Attempts** | 3 | 2 | 1 |
| **SWE-bench Resolved** | ❌ No | ✅ Yes | ✅ Yes |