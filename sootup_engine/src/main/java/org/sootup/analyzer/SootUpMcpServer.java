package org.sootup.analyzer;

import com.google.gson.*;

import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.*;
import java.util.concurrent.ConcurrentHashMap;

/**
 * Model Context Protocol (MCP) Server implementing JSON-RPC 2.0 over standard I/O.
 * Exposes the 5 SootUp bytecode analysis primitives as standard tools to LLM agents.
 */
public class SootUpMcpServer {

    private static final Gson gson = new Gson();
    private static final Map<String, SootUpAnalyzer> analyzerCache = new ConcurrentHashMap<>();
    private static String defaultTargetDir = "";
    private static String defaultLibraryPaths = Optional.ofNullable(System.getenv("SOOTUP_LIBRARY_PATHS")).orElse("");
    private static String defaultRuntimePaths = Optional.ofNullable(System.getenv("SOOTUP_RUNTIME_PATHS")).orElse("");

    public static void main(String[] args) {
        if (args.length > 0) {
            defaultTargetDir = args[0];
            System.err.println("[SootUp-MCP] Default target directory set to: " + defaultTargetDir);
        }

        System.err.println("[SootUp-MCP] Server initialized and listening on STDIN...");

        try (BufferedReader reader = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8))) {
            String line;
            while ((line = reader.readLine()) != null) {
                line = line.trim();
                if (line.isEmpty()) continue;

                try {
                    JsonObject request = JsonParser.parseString(line).getAsJsonObject();
                    JsonObject response = handleRequest(request);
                    if (response != null) {
                        System.out.println(gson.toJson(response));
                        System.out.flush();
                    }
                } catch (Exception e) {
                    System.err.println("[SootUp-MCP] Error processing message: " + e.getMessage());
                    e.printStackTrace(System.err);
                    JsonObject errorResp = new JsonObject();
                    errorResp.addProperty("jsonrpc", "2.0");
                    JsonObject errObj = new JsonObject();
                    errObj.addProperty("code", -32603);
                    errObj.addProperty("message", "Internal error: " + e.getMessage());
                    errorResp.add("error", errObj);
                    System.out.println(gson.toJson(errorResp));
                    System.out.flush();
                }
            }
        } catch (Exception e) {
            System.err.println("[SootUp-MCP] Server loop error: " + e.getMessage());
        }
    }

    private static JsonObject handleRequest(JsonObject request) {
        String jsonrpc = request.has("jsonrpc") ? request.get("jsonrpc").getAsString() : "2.0";
        JsonElement idElement = request.get("id");
        String method = request.has("method") ? request.get("method").getAsString() : "";

        // Notifications have no id and need no response
        if (method.equals("notifications/initialized") || method.equals("initialized")) {
            return null;
        }

        JsonObject response = new JsonObject();
        response.addProperty("jsonrpc", jsonrpc);
        if (idElement != null) {
            response.add("id", idElement);
        }

        switch (method) {
            case "initialize":
                response.add("result", handleInitialize(request.getAsJsonObject("params")));
                return response;

            case "tools/list":
                response.add("result", handleToolsList());
                return response;

            case "tools/call":
                JsonObject params = request.has("params") ? request.getAsJsonObject("params") : new JsonObject();
                response.add("result", handleToolCall(params));
                return response;

            case "ping":
                response.add("result", new JsonObject());
                return response;

            default:
                JsonObject error = new JsonObject();
                error.addProperty("code", -32601);
                error.addProperty("message", "Method not found: " + method);
                response.add("error", error);
                return response;
        }
    }

    private static JsonObject handleInitialize(JsonObject params) {
        if (params != null && params.has("initializationOptions")) {
            JsonObject initOptions = params.getAsJsonObject("initializationOptions");
            if (initOptions.has("target_dir")) {
                defaultTargetDir = initOptions.get("target_dir").getAsString();
                System.err.println("[SootUp-MCP] Target directory set via init: " + defaultTargetDir);
            }
            if (initOptions.has("library_paths")) {
                defaultLibraryPaths = initOptions.get("library_paths").getAsString();
                System.err.println("[SootUp-MCP] Library paths set via init.");
            }
            if (initOptions.has("runtime_paths")) {
                defaultRuntimePaths = initOptions.get("runtime_paths").getAsString();
                System.err.println("[SootUp-MCP] Runtime paths set via init.");
            }
        }

        JsonObject result = new JsonObject();
        result.addProperty("protocolVersion", "2024-11-05");

        JsonObject capabilities = new JsonObject();
        capabilities.add("tools", new JsonObject());
        result.add("capabilities", capabilities);

        JsonObject serverInfo = new JsonObject();
        serverInfo.addProperty("name", "sootup-mcp-server");
        serverInfo.addProperty("version", "1.0.0");
        result.add("serverInfo", serverInfo);

        return result;
    }

    private static JsonObject handleToolsList() {
        JsonObject result = new JsonObject();
        JsonArray tools = new JsonArray();

        // 1. sootup_hierarchy
        tools.add(createTool(
                "sootup_hierarchy",
                "PREFER OVER search_source_code for inheritance: finds all superclasses, subclasses, implementers, and anonymous inner classes (with factory method names) grouped by outer file in ONE call. Pass optional target_method to focus on subclasses that declare or override it.",
                new String[]{"target_class"},
                new ParamDef("target_class", "string", "Java class name (FQCN or simple class name, e.g. com.example.BaseHandler or BaseHandler)"),
                new ParamDef("target_method", "string", "Optional method name to highlight which subclasses declare or override it (e.g. process)")
        ));

        // 2. sootup_inspect_method
        tools.add(createTool(
                "sootup_inspect_method",
                "Shows a compiled method's exact resolved call targets, field accesses, and source line numbers (with outer enclosing class info, in Jimple IR). Set include_inner=true on an outer class to inspect all nested/anonymous inner-class declarations of target_method in ONE call.",
                new String[]{"target_class", "target_method"},
                new ParamDef("target_class", "string", "Java class name (FQCN or simple class name, e.g. com.example.Outer$1 or Outer)"),
                new ParamDef("target_method", "string", "Method name to disassemble (e.g. execute)"),
                new ParamDef("include_inner", "boolean", "Optional: set true to also inspect nested/anonymous ($*) inner classes declaring target_method in one call")
        ));

        // 3. sootup_find_allocations
        tools.add(createTool(
                "sootup_find_allocations",
                "PREFER OVER search_source_code for 'new ...': finds every site across all modules where a class or any of its subclasses/anonymous subtypes is instantiated, grouped by outer file in ONE call.",
                new String[]{"target_class"},
                new ParamDef("target_class", "string", "Class name or base type being instantiated (FQCN or simple name, e.g. BaseHandler)"),
                new ParamDef("scope_class", "string", "Optional outer class to restrict scan (FQCN or simple name; includes inner classes)")
        ));

        // 4. sootup_find_invocations
        tools.add(createTool(
                "sootup_find_invocations",
                "PREFER OVER search_source_code for callers and overloads: finds every call site of a method across all modules (resolving subtype/interface receivers and anonymous inner classes) grouped by outer file with Containers summary and Container sites overview.",
                new String[]{"target_method"},
                new ParamDef("target_class", "string", "Declaring class/interface of invoked method (FQCN, simple name, or '*' / omit for any class)"),
                new ParamDef("target_method", "string", "Method name invoked"),
                new ParamDef("scope_class", "string", "Optional outer class to restrict search (FQCN or simple name; includes inner classes)"),
                new ParamDef("signature_filter", "string", "Optional substring filter on invoked method signature/parameter types (e.g. 'java.lang.Number' or 'int')")
        ));

        // 5. sootup_callgraph
        tools.add(createTool(
                "sootup_callgraph",
                "Maps direct callers and callees of a method using static call-graph analysis (CHA, RTA, or SPARK) without needing to grep manually. return_type is optional (auto-resolves matching method if omitted).",
                new String[]{"algorithm", "entry_class", "entry_method"},
                new ParamDef("algorithm", "string", "Call graph algorithm: cha, rta, or spark"),
                new ParamDef("entry_class", "string", "Entry point class name (FQCN or simple name)"),
                new ParamDef("entry_method", "string", "Entry point method name"),
                new ParamDef("return_type", "string", "Optional method return type (omit or pass 'auto' to resolve automatically)"),
                new ParamDef("param_types", "array", "Optional list of parameter types"),
                new ParamDef("max_depth", "integer", "Optional caller/callee traversal depth (1-3, default 1)")
        ));

        result.add("tools", tools);
        return result;
    }

    private static String getArg(JsonObject obj, String key, String defaultVal) {
        if (obj != null && obj.has(key) && !obj.get(key).isJsonNull()) {
            return obj.get(key).getAsString().trim();
        }
        return defaultVal;
    }

    private static JsonObject handleToolCall(JsonObject params) {
        String toolName = getArg(params, "name", "").trim();
        if (toolName.startsWith("soothup_")) {
            toolName = toolName.replace("soothup_", "sootup_");
        }
        JsonObject args = params.has("arguments") && params.get("arguments").isJsonObject()
                ? params.getAsJsonObject("arguments")
                : new JsonObject();

        // Prefer defaultTargetDir if set by host, else fallback to tool argument
        String targetDir = defaultTargetDir;
        if (targetDir.isEmpty() || targetDir.isBlank()) {
            targetDir = getArg(args, "target_dir", "");
        }

        String libraryPaths = defaultLibraryPaths;
        if (libraryPaths.isEmpty() || libraryPaths.isBlank()) {
            libraryPaths = getArg(args, "library_paths", "");
        }
        String runtimePaths = defaultRuntimePaths;
        if (runtimePaths.isEmpty() || runtimePaths.isBlank()) {
            runtimePaths = getArg(args, "runtime_paths", "");
        }

        if (targetDir.isEmpty()) {
            return makeToolError("No target directory specified. Set target_dir in tool arguments or initialization options.");
        }

        String cacheKey = targetDir + "|" + libraryPaths + "|" + runtimePaths;
        final String fTargetDir = targetDir;
        final String fLibraryPaths = libraryPaths;
        final String fRuntimePaths = runtimePaths;
        SootUpAnalyzer analyzer = analyzerCache.computeIfAbsent(
                cacheKey, k -> new SootUpAnalyzer(fTargetDir, fLibraryPaths, fRuntimePaths)
        );

        try {
            String outputText;
            switch (toolName) {
                case "sootup_hierarchy": {
                    String targetClass = getArg(args, "target_class", "");
                    if (targetClass.isEmpty()) return makeToolError("target_class parameter is required");
                    String targetMethod = getArg(args, "target_method", null);
                    outputText = analyzer.getHierarchy(targetClass, targetMethod);
                    break;
                }
                case "sootup_inspect_method": {
                    String targetClass = getArg(args, "target_class", "");
                    String targetMethod = getArg(args, "target_method", "");
                    if (targetClass.isEmpty()) return makeToolError("target_class parameter is required");
                    if (targetMethod.isEmpty()) return makeToolError("target_method parameter is required");
                    boolean includeInner = args.has("include_inner") && !args.get("include_inner").isJsonNull() && args.get("include_inner").getAsBoolean();
                    outputText = analyzer.inspectMethod(targetClass, targetMethod, includeInner);
                    break;
                }
                case "sootup_find_allocations": {
                    String targetClass = getArg(args, "target_class", "");
                    if (targetClass.isEmpty()) return makeToolError("target_class parameter is required");
                    String scopeClass = getArg(args, "scope_class", null);
                    outputText = analyzer.findAllocations(targetClass, scopeClass);
                    break;
                }
                case "sootup_find_invocations": {
                    String targetClass = getArg(args, "target_class", "*");
                    if (targetClass.isEmpty()) targetClass = "*";
                    String targetMethod = getArg(args, "target_method", "");
                    if (targetMethod.isEmpty()) return makeToolError("target_method parameter is required");
                    String scopeClass = getArg(args, "scope_class", null);
                    String signatureFilter = getArg(args, "signature_filter", null);
                    outputText = analyzer.findInvocations(targetClass, targetMethod, scopeClass, signatureFilter);
                    break;
                }
                case "sootup_callgraph": {
                    String algorithm = getArg(args, "algorithm", "cha");
                    String entryClass = getArg(args, "entry_class", "");
                    String entryMethod = getArg(args, "entry_method", "");
                    String returnType = getArg(args, "return_type", "auto");
                    if (entryClass.isEmpty() || entryMethod.isEmpty()) {
                        return makeToolError("entry_class and entry_method parameters are required");
                    }
                    List<String> paramTypes = new ArrayList<>();
                    if (args.has("param_types") && args.get("param_types").isJsonArray()) {
                        for (JsonElement el : args.getAsJsonArray("param_types")) {
                            paramTypes.add(el.getAsString());
                        }
                    }
                    int maxDepth = 1;
                    if (args.has("max_depth") && !args.get("max_depth").isJsonNull()) {
                        try {
                            maxDepth = args.get("max_depth").getAsInt();
                        } catch (Exception ignored) {
                            maxDepth = 1;
                        }
                    }
                    outputText = analyzer.getCallGraph(algorithm, entryClass, entryMethod, returnType, paramTypes, maxDepth);
                    break;
                }
                default:
                    return makeToolError("Unknown tool: " + toolName);
            }

            JsonObject result = new JsonObject();
            JsonArray content = new JsonArray();
            JsonObject textItem = new JsonObject();
            textItem.addProperty("type", "text");
            textItem.addProperty("text", outputText);
            content.add(textItem);
            result.add("content", content);
            result.addProperty("isError", false);
            return result;

        } catch (Exception e) {
            return makeToolError("Exception executing " + toolName + ": " + e.getMessage());
        }
    }

    private static JsonObject makeToolError(String message) {
        JsonObject result = new JsonObject();
        JsonArray content = new JsonArray();
        JsonObject textItem = new JsonObject();
        textItem.addProperty("type", "text");
        textItem.addProperty("text", message);
        content.add(textItem);
        result.add("content", content);
        result.addProperty("isError", true);
        return result;
    }

    private static JsonObject createTool(String name, String description, String[] required, ParamDef... params) {
        JsonObject tool = new JsonObject();
        tool.addProperty("name", name);
        tool.addProperty("description", description);

        JsonObject schema = new JsonObject();
        schema.addProperty("type", "object");

        JsonObject props = new JsonObject();
        for (ParamDef p : params) {
            JsonObject prop = new JsonObject();
            prop.addProperty("type", p.type);
            prop.addProperty("description", p.description);
            props.add(p.name, prop);
        }
        schema.add("properties", props);

        JsonArray req = new JsonArray();
        for (String r : required) req.add(r);
        schema.add("required", req);

        tool.add("inputSchema", schema);
        return tool;
    }

    private static class ParamDef {
        final String name;
        final String type;
        final String description;

        ParamDef(String name, String type, String description) {
            this.name = name;
            this.type = type;
            this.description = description;
        }
    }
}
