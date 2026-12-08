"""
Tool Schemas for the 5 Deterministic SootUp Static Analysis Primitives.
Formatted for function calling in LLMs (OpenAI / Anthropic / Gemini / MCP format).
"""

SOOTUP_TOOLS = [
    {
        "name": "sootup_hierarchy",
        "description": "Retrieves superclasses, subclasses (including compiler-generated anonymous inner classes grouped by declaring file), and implemented interfaces for a given Java class. Optionally highlights subclasses that declare or override target_method.",
        "parameters": {
            "type": "object",
            "properties": {
                "target_class": {
                    "type": "string",
                    "description": "Fully-qualified Java class or interface name (e.g. 'com.example.BaseService')"
                },
                "target_method": {
                    "type": "string",
                    "description": "Optional method name to flag subclasses across declaring files that override or declare it"
                },
                "target_dir": {
                    "type": "string",
                    "description": "Optional path to target/classes directory"
                }
            },
            "required": ["target_class"]
        }
    },
    {
        "name": "sootup_inspect_method",
        "description": "Disassembles a Java method into Jimple 3-address IR with source line numbers, declaring class, and outer enclosing class.",
        "parameters": {
            "type": "object",
            "properties": {
                "target_class": {
                    "type": "string",
                    "description": "Fully-qualified class name containing the method (e.g. 'com.example.Outer$1')"
                },
                "target_method": {
                    "type": "string",
                    "description": "Method name to disassemble"
                },
                "target_dir": {
                    "type": "string",
                    "description": "Optional path to target/classes directory"
                }
            },
            "required": ["target_class", "target_method"]
        }
    },
    {
        "name": "sootup_find_allocations",
        "description": "Scans Jimple method bodies for JNewExpr to locate object instantiation sites of a class and its subtypes, grouped by outer declaring container. Essential for finding factory instantiation sites across files.",
        "parameters": {
            "type": "object",
            "properties": {
                "target_class": {
                    "type": "string",
                    "description": "Fully-qualified class name or base type being instantiated"
                },
                "scope_class": {
                    "type": "string",
                    "description": "Optional enclosing outer class to restrict search (includes inner classes)"
                },
                "target_dir": {
                    "type": "string",
                    "description": "Optional path to target/classes directory"
                }
            },
            "required": ["target_class"]
        }
    },
    {
        "name": "sootup_find_invocations",
        "description": "Scans Jimple method bodies for InvokableStmt to find caller sites of a target method (including subtype receivers) grouped by outer container across all production files.",
        "parameters": {
            "type": "object",
            "properties": {
                "target_class": {
                    "type": "string",
                    "description": "Declaring class/interface of target method (or '*' / omit to match any declaring class)"
                },
                "target_method": {
                    "type": "string",
                    "description": "Method name being called"
                },
                "scope_class": {
                    "type": "string",
                    "description": "Optional outer class to restrict search (includes inner classes)"
                },
                "signature_filter": {
                    "type": "string",
                    "description": "Optional substring filter on method signature/parameter types to isolate specific overloads (e.g. 'java.lang.Number' or 'java.lang.String')"
                },
                "target_dir": {
                    "type": "string",
                    "description": "Optional path to target/classes directory"
                }
            },
            "required": ["target_method"]
        }
    },
    {
        "name": "sootup_callgraph",
        "description": "Constructs an interprocedural Call Graph using CHA, RTA, or SPARK starting from an entry point method.",
        "parameters": {
            "type": "object",
            "properties": {
                "algorithm": {
                    "type": "string",
                    "enum": ["cha", "rta", "spark"],
                    "description": "Call graph algorithm to use: 'cha' (fastest), 'rta', or 'spark' (points-to precision)"
                },
                "entry_class": {
                    "type": "string",
                    "description": "Entry point fully-qualified class name"
                },
                "entry_method": {
                    "type": "string",
                    "description": "Entry point method name"
                },
                "return_type": {
                    "type": "string",
                    "description": "Method return type (e.g. 'void' or 'java.lang.String')"
                },
                "param_types": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "List of fully-qualified parameter types (e.g. ['java.lang.String'])"
                },
                "target_dir": {
                    "type": "string",
                    "description": "Optional path to target/classes directory"
                }
            },
            "required": ["algorithm", "entry_class", "entry_method", "return_type"]
        }
    }
]
