# Three-Condition Comparative Evaluation: `apache__druid-13704`

**Verified Target Commit:** `51dfde02840017092486fb75be2b16566aff6a19` (Add maxInputBytesPerWorker as query context parameter (#13707))

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 6 (6 Source, 0 SootUp MCP) | 5 (5 Source, 0 SootUp MCP) | 9 (7 Source, 2 SootUp MCP) |
| **Total Tokens** | 33784 | 37020 | 70743 |
| **Latency** | 24.9s | 31.7s | 44.5s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 1/1 | 1/1 | 1/1 |
| **PASS_TO_PASS** | 2/2 | 2/2 | 2/2 |
| **SWE-bench Resolved** | ✅ Yes | ✅ Yes | ✅ Yes |