# Three-Condition Comparative Evaluation: `reactivex__rxjava-7597`

**Verified Target Commit:** `13a8d83656940dce0c18e8e0a2a17ac157dd1ddb` (Hash-pin GitHub Actions (#7594))

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ❌ No | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 1.0 lines | 0.0 lines | 0.0 lines |
| **Fault Window Localized (≤25 lines)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 8 (8 Source, 0 SootUp MCP) | 5 (5 Source, 0 SootUp MCP) | 13 (10 Source, 3 SootUp MCP) |
| **Total Tokens** | 62513 | 116300 | 122895 |
| **Latency** | 34.7s | 44.8s | 70.9s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 1/1 | 1/1 | 1/1 |
| **PASS_TO_PASS** | 56/56 | 56/56 | 56/56 |
| **SWE-bench Resolved** | ✅ Yes | ✅ Yes | ✅ Yes |