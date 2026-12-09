# Three-Condition Comparative Evaluation: `apache__druid-13704`

**Verified Target Commit:** `51dfde02840017092486fb75be2b16566aff6a19` (Add maxInputBytesPerWorker as query context parameter (#13707))

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ❌ No | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **Fault Window Localized (≤25 lines)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 2 (2 Source, 0 SootUp MCP) | 13 (13 Source, 0 SootUp MCP) | 11 (10 Source, 1 SootUp MCP) |
| **Total Tokens** | 8602 | 76501 | 118914 |
| **Latency** | 13.8s | 31.6s | 64.4s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 1/1 | 1/1 | 1/1 |
| **PASS_TO_PASS** | 2/2 | 2/2 | 2/2 |
| **SWE-bench Resolved** | ✅ Yes | ✅ Yes | ✅ Yes |