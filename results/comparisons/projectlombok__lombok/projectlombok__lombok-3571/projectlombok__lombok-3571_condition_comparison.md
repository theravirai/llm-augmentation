# Three-Condition Comparative Evaluation: `projectlombok__lombok-3571`

**Verified Target Commit:** `55f3a02909957f97c2496ef25135857bf27cdd36` ([review] Split off POJOs modelling XML tags into its own package)

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 0% | 25% | 0% |
| **File Precision** | 0% | 100% | 0% |
| **Exact Match** | ❌ No | ❌ No | ❌ No |
| **Method Hit** | ❌ No | ✅ Yes | ❌ No |
| **Min Line Distance** | N/A | 0.0 lines | N/A |
| **All Files + Fault Region (Method or ≤25L)** | ❌ No | ❌ No | ❌ No |
| **Tool Calls Breakdown** | 15 (15 Source, 0 SootUp MCP) | 12 (12 Source, 0 SootUp MCP) | 24 (22 Source, 2 SootUp MCP) |
| **Total Tokens** | 122008 | 120376 | 322484 |
| **Latency** | 56.3s | 38.5s | 92.5s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 0/2 | 2/2 | 0/2 |
| **PASS_TO_PASS** | 2/2 | 2/2 | 1/2 |
| **Initial Resolved (Pass@1)** | ❌ No | ✅ Yes | ❌ No |
| **Verification Attempts** | 3 | 1 | 3 |
| **SWE-bench Resolved** | ❌ No | ✅ Yes | ❌ No |