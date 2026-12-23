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
| **Tool Calls Breakdown** | 19 (19 Source, 0 SootUp MCP) | 16 (16 Source, 0 SootUp MCP) | 23 (20 Source, 3 SootUp MCP) |
| **Total Tokens** | 206434 | 213437 | 283971 |
| **Latency** | 47.5s | 55.0s | 58.8s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 0/2 | 2/2 | 0/2 |
| **PASS_TO_PASS** | 1/2 | 2/2 | 2/2 |
| **Initial Resolved (Pass@1)** | ❌ No | ✅ Yes | ❌ No |
| **Verification Attempts** | 3 | 1 | 3 |
| **SWE-bench Resolved** | ❌ No | ✅ Yes | ❌ No |