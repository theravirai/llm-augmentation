# Three-Condition Comparative Evaluation: `projectlombok__lombok-3371`

**Verified Target Commit:** `13642eb896ae6dbbaebab6df3c3758296102ead8` ([fixes #3332] Prepend jdt.core SCL to compiler SCL)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ❌ No | ❌ No | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 20 (20 Source, 0 SootUp MCP) | 12 (12 Source, 0 SootUp MCP) | 11 (10 Source, 1 SootUp MCP) |
| **Total Tokens** | 240028 | 121546 | 116797 |
| **Latency** | 89.2s | 88.8s | 47.8s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 1/1 | 0/1 | 1/1 |
| **PASS_TO_PASS** | 2/2 | 1/2 | 2/2 |
| **Initial Resolved (Pass@1)** | ❌ No | ❌ No | ✅ Yes |
| **Verification Attempts** | 2 | 3 | 1 |
| **SWE-bench Resolved** | ✅ Yes | ❌ No | ✅ Yes |