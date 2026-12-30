# Three-Condition Comparative Evaluation: `google__gson-2479`

**Verified Target Commit:** `4dfae77af3d543bea2782f85a154cc070290f086` (Bump com.github.siom79.japicmp:japicmp-maven-plugin (#2504))

| Dimension | Condition A (Source Only) | Condition B (Precomputed Facts) | Condition C (On-Demand MCP) |
| :--- | :--- | :--- | :--- |
| **File Recall** | 100% | 100% | 100% |
| **File Precision** | 100% | 100% | 100% |
| **Exact Match** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Method Hit** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Min Line Distance** | 0.0 lines | 0.0 lines | 0.0 lines |
| **All Files + Fault Region (Method or ≤25L)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Tool Calls Breakdown** | 5 (5 Source, 0 SootUp MCP) | 3 (3 Source, 0 SootUp MCP) | 11 (8 Source, 3 SootUp MCP) |
| **Total Tokens** | 30365 | 16549 | 104689 |
| **Latency** | 17.1s | 17.0s | 27.2s |
| **Patch Generated** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Container Compile Pass** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Baseline Smoke Test** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Valid (Base Fail)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Passed (Patch)** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Self-Test Impl Retries** | 0 | 0 | 0 |
| **FAIL_TO_PASS** | 0/2 | 0/2 | 0/2 |
| **PASS_TO_PASS** | 0/1 | 0/1 | 0/1 |
| **SWE-bench Resolved** | ❌ No | ❌ No | ❌ No |