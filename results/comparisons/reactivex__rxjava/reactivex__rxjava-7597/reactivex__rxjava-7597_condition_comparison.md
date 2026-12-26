# Three-Condition Comparative Evaluation: `reactivex__rxjava-7597`

**Verified Target Commit:** `13a8d83656940dce0c18e8e0a2a17ac157dd1ddb` (Hash-pin GitHub Actions (#7594))

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 13 (13 Source, 0 SootUp MCP) | 5 (5 Source, 0 SootUp MCP) | 17 (15 Source, 2 SootUp MCP) |
| **Total Tokens** | 124519 | 32628 | 238910 |
| **Latency** | 58.7s | 36.6s | 101.6s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 1/1 | 1/1 | 1/1 |
| **PASS_TO_PASS** | 56/56 | 56/56 | 56/56 |
| **SWE-bench Resolved** | ✅ Yes | ✅ Yes | ✅ Yes |