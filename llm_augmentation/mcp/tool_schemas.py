"""
Tool Schemas for the 5 Deterministic SootUp Static Analysis Primitives.
Formatted for function calling in LLMs (OpenAI / Anthropic / Gemini / MCP format).
"""

SOOTUP_TOOLS = [
    {
        "name": "sootup_hierarchy",
        "description": "PREFER OVER search_source_code for inheritance: finds all superclasses, subclasses, implementers, and anonymous inner classes (with factory method names) grouped by outer file in ONE call. Pass optional target_method to focus on subclasses that declare or override it. Example: sootup_hierarchy(target_class='BaseClass').",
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
        "description": "Shows a compiled method's exact resolved call targets, field accesses, and source line numbers (with outer enclosing class info, in Jimple IR). Set include_inner=true on an outer class to inspect all nested/anonymous inner-class declarations of target_method in ONE call instead of probing $1, $2 separately.",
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
                    "description": "Optional: set true to also inspect nested/anonymous ($*) inner classes declaring target_method in one batch"
                }
            },
            "required": ["target_class", "target_method"]
        }
    },
    {
        "name": "sootup_find_allocations",
        "description": "PREFER OVER search_source_code for 'new ...': finds every site across all modules where a class or any of its subclasses/anonymous subtypes is instantiated, grouped by outer file in ONE call. Example: sootup_find_allocations(target_class='BaseType').",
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
        "description": "PREFER OVER search_source_code for callers and overloads: finds every call site of a method across all modules (resolving subtype/interface receivers and anonymous inner classes) grouped by outer file with Containers summary and Container sites overview. Use signature_filter to isolate an overload (e.g. 'java.lang.Number'), target_class='*' for project-wide callers, or scope_class to expand one file.",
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
        "description": "Maps direct callers and callees of a method using static call-graph analysis (CHA, RTA, or SPARK) without needing to grep manually. return_type is optional (auto-resolved); use max_depth (1-3) for neighborhood size. Example: sootup_callgraph(algorithm='cha', entry_class='MyClass', entry_method='run').",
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
                    "description": "Optional method return type (omit or pass 'auto' to resolve automatically)"
                },
                "param_types": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Optional list of fully-qualified parameter types (e.g. ['java.lang.String'])"
                },
                "max_depth": {
                    "type": "integer",
                    "description": "Optional caller/callee traversal depth (1-3, default 1)"
                }
            },
            "required": ["algorithm", "entry_class", "entry_method"]
        }
    }
]
