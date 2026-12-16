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
                    "description": "Java class or interface name (FQCN or simple class name, e.g. 'com.example.BaseService' or 'BaseService')"
                },
                "target_method": {
                    "type": "string",
                    "description": "Optional method name to flag subclasses across declaring files that override or declare it"
                }
            },
            "required": ["target_class"]
        }
    },
    {
        "name": "sootup_inspect_method",
        "description": "Disassembles a Java method into Jimple 3-address IR with source line numbers, declaring class, and outer enclosing class. Set include_inner=true on an outer class to inspect all nested inner classes declaring target_method in one call.",
        "parameters": {
            "type": "object",
            "properties": {
                "target_class": {
                    "type": "string",
                    "description": "Java class name containing the method (FQCN or simple name, e.g. 'com.example.Outer$1' or 'Outer')"
                },
                "target_method": {
                    "type": "string",
                    "description": "Method name to disassemble"
                },
                "include_inner": {
                    "type": "boolean",
                    "description": "Optional: set true to also disassemble nested/anonymous ($*) inner classes declaring target_method in one batch"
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
                    "description": "Class name or base type being instantiated (FQCN or simple class name)"
                },
                "scope_class": {
                    "type": "string",
                    "description": "Optional enclosing outer class to restrict search (FQCN or simple name; includes inner classes)"
                }
            },
            "required": ["target_class"]
        }
    },
    {
        "name": "sootup_find_invocations",
        "description": "Scans Jimple method bodies for InvokableStmt to find caller sites of a target method (including subtype receivers) grouped by outer container across all production files. Set scope_class to expand detailed matches for a specific container.",
        "parameters": {
            "type": "object",
            "properties": {
                "target_class": {
                    "type": "string",
                    "description": "Declaring class/interface of target method (FQCN, simple class name, or '*' / omit to match any declaring class)"
                },
                "target_method": {
                    "type": "string",
                    "description": "Method name being called"
                },
                "scope_class": {
                    "type": "string",
                    "description": "Optional outer class to restrict search (FQCN or simple name; includes inner classes)"
                },
                "signature_filter": {
                    "type": "string",
                    "description": "Optional substring filter on method signature/parameter types to isolate specific overloads (e.g. 'java.lang.Number' or 'java.lang.String')"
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
                    "description": "Entry point class name (FQCN or simple class name)"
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
                }
            },
            "required": ["algorithm", "entry_class", "entry_method", "return_type"]
        }
    }
]
