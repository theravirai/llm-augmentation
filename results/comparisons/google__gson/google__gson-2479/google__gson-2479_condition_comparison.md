# Three-Condition Comparative Evaluation: `google__gson-2479`

**Verified Target Commit:** `4dfae77af3d543bea2782f85a154cc070290f086` (Bump com.github.siom79.japicmp:japicmp-maven-plugin (#2504))

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **Fault Window Localized (≤25 lines)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 6 (6 Source, 0 SootUp MCP) | 6 (6 Source, 0 SootUp MCP) | 16 (13 Source, 3 SootUp MCP) |
| **Total Tokens** | 43932 | 51998 | 161724 |
| **Latency** | 30.1s | 26.6s | 73.9s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **FAIL_TO_PASS** | 0/2 | 0/2 | 0/2 |
| **PASS_TO_PASS** | 0/1 | 0/1 | 0/1 |
| **SWE-bench Resolved** | ❌ No | ❌ No | ❌ No |