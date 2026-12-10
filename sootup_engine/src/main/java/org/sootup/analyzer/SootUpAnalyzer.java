package org.sootup.analyzer;

import sootup.core.inputlocation.AnalysisInputLocation;
import sootup.java.bytecode.frontend.inputlocation.PathBasedAnalysisInputLocation;
import sootup.java.bytecode.frontend.inputlocation.DefaultRuntimeAnalysisInputLocation;
import sootup.core.model.SourceType;
import sootup.java.core.views.JavaView;
import sootup.core.typehierarchy.TypeHierarchy;
import sootup.core.typehierarchy.ViewTypeHierarchy;
import sootup.java.core.types.JavaClassType;
import sootup.core.types.ClassType;
import sootup.java.core.JavaIdentifierFactory;
import sootup.core.signatures.MethodSignature;
import sootup.callgraph.CallGraph;
import sootup.callgraph.ClassHierarchyAnalysisAlgorithm;
import sootup.callgraph.RapidTypeAnalysisAlgorithm;
import sootup.spark.Spark;
import sootup.spark.SparkOptions;
import sootup.core.jimple.common.stmt.Stmt;
import sootup.core.jimple.common.stmt.JAssignStmt;
import sootup.core.jimple.common.expr.JNewExpr;
import sootup.core.jimple.common.expr.AbstractInvokeExpr;
import sootup.java.core.JavaSootClass;
import sootup.core.model.SootMethod;
import sootup.core.frontend.SootClassSource;

import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.util.*;
import java.util.stream.Stream;

/**
 * Core static analysis fact extractor built on SootUp 3.x.
 * Exposes 5 deterministic bytecode primitives over Jimple IR.
 */
public class SootUpAnalyzer {

    private final JavaView view;
    private final JavaIdentifierFactory factory;

    public SootUpAnalyzer(String targetDir) {
        this(targetDir, System.getenv("SOOTUP_LIBRARY_PATHS"), System.getenv("SOOTUP_RUNTIME_PATHS"));
    }

    public SootUpAnalyzer(String targetDir, String libraryPaths, String runtimePaths) {
        List<AnalysisInputLocation> inputLocations = new ArrayList<>();

        // 1. Application class directories first so project classes always take precedence
        if (targetDir != null && !targetDir.trim().isEmpty()) {
            for (String rawPath : targetDir.split(",")) {
                String trimmed = rawPath.trim();
                if (!trimmed.isEmpty()) {
                    Path p = Paths.get(trimmed);
                    if (Files.exists(p)) {
                        inputLocations.add(PathBasedAnalysisInputLocation.create(p, SourceType.Application));
                    }
                }
            }
        }

        // 2. Project dependency JARs (SourceType.Library)
        if (libraryPaths != null && !libraryPaths.trim().isEmpty()) {
            for (String rawPath : libraryPaths.split(",")) {
                String trimmed = rawPath.trim();
                if (trimmed.isEmpty()) continue;
                Path p = Paths.get(trimmed);
                if (!Files.exists(p)) continue;
                if (Files.isDirectory(p)) {
                    try (Stream<Path> s = Files.list(p)) {
                        s.filter(f -> Files.isRegularFile(f) && f.toString().endsWith(".jar"))
                         .sorted()
                         .forEach(jar -> inputLocations.add(PathBasedAnalysisInputLocation.create(jar, SourceType.Library)));
                    } catch (Exception ignored) {
                    }
                } else if (Files.isRegularFile(p)) {
                    inputLocations.add(PathBasedAnalysisInputLocation.create(p, SourceType.Library));
                }
            }
        }

        // 3. Target container JDK runtime (rt.jar or extracted jimage modules), else fallback to JVM runtime
        boolean addedTargetRuntime = false;
        if (runtimePaths != null && !runtimePaths.trim().isEmpty()) {
            for (String rawPath : runtimePaths.split(",")) {
                String trimmed = rawPath.trim();
                if (trimmed.isEmpty()) continue;
                Path p = Paths.get(trimmed);
                if (!Files.exists(p)) continue;
                if (Files.isDirectory(p) && Files.isDirectory(p.resolve("modules"))) {
                    try (Stream<Path> s = Files.list(p.resolve("modules"))) {
                        s.filter(Files::isDirectory)
                         .sorted()
                         .forEach(modDir -> inputLocations.add(PathBasedAnalysisInputLocation.create(modDir, SourceType.Library)));
                        addedTargetRuntime = true;
                    } catch (Exception ignored) {
                    }
                } else {
                    inputLocations.add(PathBasedAnalysisInputLocation.create(p, SourceType.Library));
                    addedTargetRuntime = true;
                }
            }
        }
        if (!addedTargetRuntime) {
            inputLocations.add(new DefaultRuntimeAnalysisInputLocation());
        }

        this.view = new JavaView(inputLocations);
        this.factory = view.getIdentifierFactory();
    }

    public JavaView getView() {
        return view;
    }

    public JavaIdentifierFactory getFactory() {
        return factory;
    }

    /**
     * Resolves a JavaClassType, supporting both fully-qualified names and simple class names.
     */
    public JavaClassType resolveClassType(String targetClassName) {
        if (targetClassName == null || targetClassName.trim().isEmpty()) {
            return factory.getClassType("");
        }
        String trimmed = targetClassName.trim();
        JavaClassType classType = factory.getClassType(trimmed);
        if (view.getClass(classType).isPresent()) {
            return classType;
        }

        String simpleName = trimmed.contains(".")
                ? trimmed.substring(trimmed.lastIndexOf('.') + 1)
                : trimmed;

        Optional<JavaSootClass> matched = view.getClasses()
                .filter(c -> c instanceof JavaSootClass)
                .map(c -> (JavaSootClass) c)
                .filter(c -> c.getName().equals(simpleName) || c.getName().endsWith("." + simpleName))
                .findFirst();

        return matched.map(c -> factory.getClassType(c.getName())).orElse(classType);
    }

    private String findAllocatingMethod(String innerClassName, String outerClassName) {
        JavaClassType outerType = resolveClassType(outerClassName);
        Optional<JavaSootClass> outerOpt = view.getClass(outerType);
        if (!outerOpt.isPresent()) return null;
        for (SootMethod method : outerOpt.get().getMethods()) {
            try {
                if (!method.hasBody()) continue;
                for (Stmt stmt : method.getBody().getStmts()) {
                    if (stmt instanceof JAssignStmt) {
                        JAssignStmt assign = (JAssignStmt) stmt;
                        if (assign.getRightOp() instanceof JNewExpr) {
                            JNewExpr newExpr = (JNewExpr) assign.getRightOp();
                            String typeStr = newExpr.getType().toString();
                            if (typeStr.equals(innerClassName) || typeStr.endsWith("." + innerClassName)) {
                                return method.getName();
                            }
                        }
                    }
                }
            } catch (Throwable ignored) {
                // Skip malformed/unconvertible bytecode methods cleanly
            }
        }
        return null;
    }

    private static String outerClassName(String fqn) {
        if (fqn == null) return "";
        int idx = fqn.indexOf('$');
        return idx >= 0 ? fqn.substring(0, idx) : fqn;
    }

    private boolean classDeclaresMethod(String classFqn, String targetMethod) {
        if (targetMethod == null || targetMethod.trim().isEmpty()) {
            return false;
        }
        String wanted = targetMethod.trim();
        Optional<JavaSootClass> scOpt = view.getClass(factory.getClassType(classFqn));
        if (!scOpt.isPresent()) {
            return false;
        }
        for (SootMethod m : scOpt.get().getMethods()) {
            if (m.getName().equals(wanted)) {
                return true;
            }
        }
        return false;
    }

    private void appendGroupedSubclasses(StringBuilder sb, Collection<ClassType> subclasses, String targetMethod) {
        Map<String, List<String>> byOuter = new TreeMap<>();
        for (ClassType sc : subclasses) {
            String name = sc.getFullyQualifiedName();
            if (!isProductionClass(name)) continue;
            String outer = outerClassName(name);
            byOuter.computeIfAbsent(outer, k -> new ArrayList<>()).add(name);
        }
        sb.append(" (Found ").append(subclasses.size()).append(" subclasses across ").append(byOuter.size()).append(" declaring files/containers):\n");
        if (!byOuter.isEmpty()) {
            sb.append(" Declaring outer files/classes: ").append(String.join(", ", byOuter.keySet())).append("\n");
        }
        boolean hasMethodFilter = targetMethod != null && !targetMethod.trim().isEmpty();

        byOuter.forEach((outer, list) -> {
            Collections.sort(list);
            int methodMatchCount = 0;
            List<String> highlighted = new ArrayList<>();
            List<String> anonymous = new ArrayList<>();

            for (String sub : list) {
                boolean declaresMethod = hasMethodFilter && classDeclaresMethod(sub, targetMethod);
                if (declaresMethod) {
                    methodMatchCount++;
                }
                if (sub.contains("$")) {
                    String allocMethod = findAllocatingMethod(sub, outer);
                    StringBuilder entry = new StringBuilder("   - ").append(sub);
                    boolean isNotable = declaresMethod || (allocMethod != null && !allocMethod.equals("<init>") && !allocMethod.equals("<clinit>"));
                    if (declaresMethod) {
                        entry.append(" [declares ").append(targetMethod.trim()).append("]");
                    }
                    if (allocMethod != null && !allocMethod.equals("<init>") && !allocMethod.equals("<clinit>")) {
                        entry.append(" (instantiated in method: ").append(allocMethod).append(")");
                    }
                    if (isNotable) {
                        highlighted.add(entry.toString());
                    } else {
                        anonymous.add(sub);
                    }
                } else {
                    String suffix = declaresMethod ? " [declares " + targetMethod.trim() + "]" : "";
                    highlighted.add("   - " + sub + suffix);
                }
            }

            sb.append("\n [Declared in file/class: ").append(outer).append("] (").append(list.size()).append(" subclasses");
            if (hasMethodFilter) {
                sb.append(", ").append(methodMatchCount).append(" declaring ").append(targetMethod.trim());
            }
            sb.append("):\n");

            int printed = 0;
            for (String s : highlighted) {
                if (hasMethodFilter && printed >= 12 && list.size() > 15) {
                    sb.append("   - [").append(highlighted.size() - printed).append(" additional matching inner classes omitted in ")
                      .append(outer).append(": ").append(list.get(printed)).append(" .. ").append(list.get(list.size() - 1)).append("]\n");
                    break;
                }
                sb.append(s).append("\n");
                printed++;
            }

            if (anonymous.size() > 5) {
                sb.append("   - [").append(anonymous.size()).append(" anonymous inner subclasses collapsed: ")
                  .append(anonymous.get(0)).append(" .. ").append(anonymous.get(anonymous.size() - 1)).append("]\n");
            } else {
                for (String a : anonymous) {
                    sb.append("   - ").append(a).append("\n");
                }
            }
        });
    }

    /**
     * Primitive 1: Class Hierarchy
     * Finds superclasses, direct/indirect subclasses, and implemented interfaces.
     */
    public String getHierarchy(String targetClassName) {
        return getHierarchy(targetClassName, null);
    }

    public String getHierarchy(String targetClassName, String targetMethod) {
        StringBuilder sb = new StringBuilder();
        JavaClassType classType = resolveClassType(targetClassName);
        String targetName = classType.getFullyQualifiedName();
        sb.append("=== CLASS HIERARCHY FACT ===\n");
        sb.append("Target: ").append(targetName).append("\n");
        if (targetMethod != null && !targetMethod.trim().isEmpty()) {
            sb.append("Method Override Filter: ").append(targetMethod.trim()).append("\n");
        }

        if (!view.getClass(classType).isPresent()) {
            sb.append("Status: Class not found in view.\n");
            return sb.toString();
        }

        TypeHierarchy th = new ViewTypeHierarchy(view);
        boolean isInterface = th.isInterface(classType);

        if (isInterface) {
            sb.append("\nType: Interface\n");
            sb.append("\nExtended Interfaces:\n");
            List<ClassType> extended = new ArrayList<>();
            th.directlyExtendedInterfacesOf(classType).forEach(extended::add);
            if (extended.isEmpty()) {
                sb.append(" (None)\n");
            } else {
                extended.forEach(ei -> sb.append(" - ").append(ei.getFullyQualifiedName()).append("\n"));
            }

            sb.append("\nSubinterfaces:\n");
            List<ClassType> subifaces = new ArrayList<>();
            th.subinterfacesOf(classType).forEach(subifaces::add);
            if (subifaces.isEmpty()) {
                sb.append(" (None)\n");
            } else {
                subifaces.forEach(si -> sb.append(" - ").append(si.getFullyQualifiedName()).append("\n"));
            }

            sb.append("\nImplementing Classes:\n");
            List<ClassType> implementers = new ArrayList<>();
            th.implementersOf(classType).forEach(implementers::add);
            if (implementers.isEmpty()) {
                sb.append(" (None)\n");
            } else {
                appendGroupedSubclasses(sb, implementers, targetMethod);
            }
            return sb.toString();
        }

        sb.append("\nSuperclasses:\n");
        th.superClassesOf(classType).forEach(sc -> sb.append(" - ").append(sc.getFullyQualifiedName()).append("\n"));

        List<ClassType> subclasses = new ArrayList<>();
        th.subclassesOf(classType).forEach(subclasses::add);

        sb.append("\nSubclasses:\n");
        if (subclasses.isEmpty()) {
            sb.append(" (None)\n");
            // If class name ends with 's' (plural container), check matching singular base class in same/all packages
            if (targetClassName.endsWith("s")) {
                String simpleName = targetClassName.substring(targetClassName.lastIndexOf('.') + 1);
                String nonPluralSimple = simpleName.substring(0, simpleName.length() - 1);
                Optional<JavaSootClass> appClassOpt = view.getClasses()
                    .filter(c -> c instanceof JavaSootClass)
                    .map(c -> (JavaSootClass) c)
                    .filter(c -> c.getName().endsWith("." + nonPluralSimple) || c.getName().equals(nonPluralSimple))
                    .findFirst();
                if (appClassOpt.isPresent()) {
                    JavaSootClass appClass = appClassOpt.get();
                    sb.append("\nNOTE: '").append(targetClassName).append("' is a container class with no direct subclasses.")
                      .append("\nSubclasses of base class '").append(appClass.getName()).append("':\n");
                    JavaClassType baseType = factory.getClassType(appClass.getName());
                    List<ClassType> baseSubclasses = new ArrayList<>();
                    th.subclassesOf(baseType).forEach(baseSubclasses::add);
                    appendGroupedSubclasses(sb, baseSubclasses, targetMethod);
                }
            }
        } else {
            appendGroupedSubclasses(sb, subclasses, targetMethod);
        }

        sb.append("\nImplemented Interfaces:\n");
        th.implementedInterfacesOf(classType).forEach(sc -> sb.append(" - ").append(sc.getFullyQualifiedName()).append("\n"));

        return sb.toString();
    }

    /**
     * Primitive 2: Inspect Method
     * Disassembles method body into Jimple 3-address IR with source line mappings.
     */
    public String inspectMethod(String targetClass, String targetMethod) {
        StringBuilder sb = new StringBuilder();
        JavaClassType classType = resolveClassType(targetClass);
        Optional<JavaSootClass> scOpt = view.getClass(classType);

        if (!scOpt.isPresent()) {
            return "Error: Class " + targetClass + " not found.";
        }

        JavaSootClass sc = scOpt.get();
        Set<? extends SootMethod> methods = sc.getMethodsByName(targetMethod);
        if (methods.isEmpty()) {
            StringBuilder err = new StringBuilder();
            err.append("Error: Method '").append(targetMethod).append("' not found in ").append(targetClass).append(".\n");

            // 1. Check if targetMethod is actually a declared field
            Optional<sootup.java.core.JavaSootField> fieldOpt = sc.getField(targetMethod);
            if (fieldOpt.isPresent()) {
                sootup.java.core.JavaSootField f = fieldOpt.get();
                err.append("NOTE: '").append(targetMethod).append("' is a declared FIELD of type: ")
                   .append(f.getType()).append(".\n")
                   .append("To inspect this type, query the class hierarchy of its type: '")
                   .append(f.getType()).append("'.\n");
            }

            // 2. List available declared methods
            List<String> methodNames = sc.getMethods().stream()
                    .map(SootMethod::getName)
                    .filter(m -> !m.startsWith("<"))
                    .distinct()
                    .sorted()
                    .limit(25)
                    .collect(java.util.stream.Collectors.toList());
            if (!methodNames.isEmpty()) {
                err.append("Available methods in ").append(sc.getName()).append(": ").append(methodNames);
            }
            return err.toString();
        }

        for (SootMethod method : methods) {
            sb.append("=== METHOD INSPECTION FACT ===\n");
            sb.append("Signature: ").append(method.getSignature()).append("\n");
            sb.append("Declaring Class: ").append(sc.getName()).append("\n");

            if (sc.hasOuterClass()) {
                sb.append("Outer Class: ").append(sc.getOuterClass().get().getClassName()).append("\n");
            }

            SootClassSource source = sc.getClassSource();
            if (source != null) {
                sb.append("Source File: ").append(source.getSourcePath()).append("\n");
            }

            sb.append("\nJimple Body:\n");
            if (method.hasBody()) {
                for (Stmt stmt : method.getBody().getStmts()) {
                    int line = stmt.getPositionInfo().getStmtPosition().getFirstLine();
                    String linePrefix = line > 0 ? "[Line " + line + "] " : "[Line ?] ";
                    sb.append(linePrefix).append(stmt.toString()).append("\n");
                }
            } else {
                sb.append("<No body available>\n");
            }
            sb.append("\n");
        }
        return sb.toString();
    }

    /**
     * Primitive 3: Find Allocations
     * Scans Jimple bodies for JNewExpr to locate instantiation sites of targetClass.
     */
    public String findAllocations(String targetClass, String scopeClass) {
        StringBuilder sb = new StringBuilder();
        sb.append("=== ALLOCATION SITE FACT ===\n");
        sb.append("Target Class: ").append(targetClass).append("\n");
        if (scopeClass != null && !scopeClass.isEmpty()) {
            sb.append("Scope Class: ").append(scopeClass).append("\n");
        }

        JavaClassType resolvedType = resolveClassType(targetClass);
        TypeHierarchy th = new ViewTypeHierarchy(view);
        Set<String> matchTypes = new HashSet<>();
        matchTypes.add(targetClass);
        matchTypes.add(resolvedType.getFullyQualifiedName());
        matchTypes.add(resolvedType.getClassName());
        if (targetClass.contains(".")) {
            matchTypes.add(targetClass.substring(targetClass.lastIndexOf('.') + 1));
        }

        // If targetClass ends with 's' (e.g. TypeAdapters), also resolve to matching base class
        if (targetClass.endsWith("s")) {
            String simpleName = targetClass.substring(targetClass.lastIndexOf('.') + 1);
            String nonPlural = simpleName.substring(0, simpleName.length() - 1);
            JavaClassType baseType = resolveClassType(nonPlural);
            matchTypes.add(nonPlural);
            matchTypes.add(baseType.getFullyQualifiedName());
            matchTypes.add(baseType.getClassName());
            th.subclassesOf(baseType).forEach(sc -> {
                matchTypes.add(sc.getFullyQualifiedName());
                matchTypes.add(sc.getClassName());
            });
        }

        // If targetClass is a base class or interface with subclasses, include all its subtypes
        if (view.getClass(resolvedType).isPresent()) {
            th.subclassesOf(resolvedType).forEach(sc -> {
                matchTypes.add(sc.getFullyQualifiedName());
                matchTypes.add(sc.getClassName());
            });
        }

        List<JavaSootClass> classesToScan = getClassesToScan(scopeClass);
        Map<String, List<MatchRecord>> matchesByOuter = new TreeMap<>();
        Map<String, String> allocCache = new HashMap<>();
        int totalMatches = 0;

        for (JavaSootClass sc : classesToScan) {
            String scName = sc.getName();
            String outer = outerClassName(scName);
            String allocMethod = null;
            if (scName.contains("$")) {
                allocMethod = allocCache.computeIfAbsent(scName, k -> findAllocatingMethod(k, outer));
            }
            for (SootMethod method : sc.getMethods()) {
                try {
                    if (!method.hasBody()) continue;
                    for (Stmt stmt : method.getBody().getStmts()) {
                        if (stmt instanceof JAssignStmt) {
                            JAssignStmt assign = (JAssignStmt) stmt;
                            if (assign.getRightOp() instanceof JNewExpr) {
                                JNewExpr newExpr = (JNewExpr) assign.getRightOp();
                                String typeStr = newExpr.getType().toString();
                                String fqName = "";
                                String simpleName = "";
                                if (newExpr.getType() instanceof ClassType) {
                                    ClassType ct = (ClassType) newExpr.getType();
                                    fqName = ct.getFullyQualifiedName();
                                    simpleName = ct.getClassName();
                                }
                                boolean match = matchTypes.contains(typeStr)
                                             || matchTypes.contains(fqName)
                                             || matchTypes.contains(simpleName);
                                if (match) {
                                    totalMatches++;
                                    String targetLabel = !simpleName.isEmpty() ? simpleName : typeStr;
                                    matchesByOuter
                                        .computeIfAbsent(outer, k -> new ArrayList<>())
                                        .add(makeMatchRecord(method, stmt, "new " + targetLabel, "Allocates: " + typeStr));
                                }
                            }
                        }
                    }
                } catch (Throwable ignored) {
                    // Skip malformed/unconvertible bytecode methods cleanly
                }
            }
        }
        if (totalMatches == 0) {
            sb.append("No allocation sites found for ").append(targetClass).append("\n");
        } else {
            appendGroupedMatches(sb, matchesByOuter, totalMatches, 3, 24);
        }
        return sb.toString();
    }

    /**
     * Primitive 4: Find Invocations
     * Traces caller sites for a target method across classes, including subtypes of targetClass
     * and optional signature/parameter substring filtering, grouped across outer declaring containers.
     */
    public String findInvocations(String targetClass, String targetMethod, String scopeClass) {
        return findInvocations(targetClass, targetMethod, scopeClass, null);
    }

    public String findInvocations(String targetClass, String targetMethod, String scopeClass, String signatureFilter) {
        StringBuilder sb = new StringBuilder();
        sb.append("=== INVOCATION SITE FACT ===\n");
        sb.append("Target Method: ").append(targetClass).append(".").append(targetMethod).append("\n");
        if (scopeClass != null && !scopeClass.isEmpty()) {
            sb.append("Scope Class: ").append(scopeClass).append("\n");
        }
        String normFilter = (signatureFilter != null && !signatureFilter.trim().isEmpty())
                ? signatureFilter.trim().toLowerCase()
                : null;
        if (normFilter != null) {
            sb.append("Signature Filter: ").append(signatureFilter.trim()).append("\n");
        }

        boolean anyClass = targetClass == null || targetClass.trim().isEmpty() || targetClass.equals("*");
        Set<String> targetTypeNames = new HashSet<>();
        if (!anyClass) {
            String trimmedTarget = targetClass.trim();
            targetTypeNames.add(trimmedTarget);
            JavaClassType resolvedTarget = resolveClassType(trimmedTarget);
            targetTypeNames.add(resolvedTarget.getFullyQualifiedName());
            targetTypeNames.add(resolvedTarget.getClassName());
            if (trimmedTarget.contains(".")) {
                targetTypeNames.add(trimmedTarget.substring(trimmedTarget.lastIndexOf('.') + 1));
            }
            try {
                if (view.getClass(resolvedTarget).isPresent()) {
                    TypeHierarchy th = new ViewTypeHierarchy(view);
                    if (th.isInterface(resolvedTarget)) {
                        th.implementersOf(resolvedTarget).forEach(c -> targetTypeNames.add(c.getFullyQualifiedName()));
                        th.subinterfacesOf(resolvedTarget).forEach(c -> targetTypeNames.add(c.getFullyQualifiedName()));
                    } else {
                        th.subclassesOf(resolvedTarget).forEach(c -> targetTypeNames.add(c.getFullyQualifiedName()));
                    }
                }
            } catch (Throwable ignored) {
                // Fall back to direct target class name matching if ViewTypeHierarchy hits malformed dependency bytecode
            }
        }

        List<JavaSootClass> classesToScan = getClassesToScan(scopeClass);
        Map<String, List<MatchRecord>> matchesByOuter = new TreeMap<>();
        Map<String, String> allocCache = new HashMap<>();
        int totalMatches = 0;

        for (JavaSootClass sc : classesToScan) {
            String scName = sc.getName();
            String outer = outerClassName(scName);
            String allocMethod = null;
            if (scName.contains("$")) {
                allocMethod = allocCache.computeIfAbsent(scName, k -> findAllocatingMethod(k, outer));
            }
            for (SootMethod method : sc.getMethods()) {
                try {
                    if (!method.hasBody()) continue;
                    for (Stmt stmt : method.getBody().getStmts()) {
                        AbstractInvokeExpr invokeExpr = null;
                        if (stmt.isInvokableStmt()) {
                            Optional<AbstractInvokeExpr> opt = stmt.asInvokableStmt().getInvokeExpr();
                            if (opt.isPresent()) invokeExpr = opt.get();
                        } else if (stmt.isJAssignStmt()) {
                            JAssignStmt assign = stmt.asJAssignStmt();
                            if (assign.getRightOp() instanceof AbstractInvokeExpr) {
                                invokeExpr = (AbstractInvokeExpr) assign.getRightOp();
                            }
                        }
                        if (invokeExpr != null) {
                            MethodSignature sig = invokeExpr.getMethodSignature();
                            String fqName = sig.getDeclClassType().getFullyQualifiedName();
                            String simpleName = sig.getDeclClassType().getClassName();
                            boolean classMatch = anyClass
                                    || targetTypeNames.contains(fqName)
                                    || targetTypeNames.contains(simpleName);
                            if (classMatch && sig.getName().equals(targetMethod)) {
                                if (normFilter != null) {
                                    String sigLower = sig.toString().toLowerCase();
                                    if (!sigLower.contains(normFilter)) {
                                        continue;
                                    }
                                }
                                totalMatches++;
                                matchesByOuter
                                    .computeIfAbsent(outer, k -> new ArrayList<>())
                                    .add(makeMatchRecord(method, stmt, simpleName + "." + sig.getName(), "Invokes: " + sig, allocMethod));
                            }
                        }
                    }
                } catch (Throwable ignored) {
                    // Skip malformed/unconvertible bytecode methods cleanly
                }
            }
        }
        if (totalMatches == 0) {
            sb.append("No invocation sites found for ").append(targetClass).append(".").append(targetMethod);
            if (normFilter != null) {
                sb.append(" matching '").append(signatureFilter.trim()).append("'");
            }
            sb.append("\n");
        } else {
            appendGroupedMatches(sb, matchesByOuter, totalMatches, 3, 36);
        }
        return sb.toString();
    }

    /**
     * Primitive 5: Call Graph
     * Computes interprocedural call graph using CHA, RTA, or SPARK.
     */
    public String getCallGraph(String algorithm, String entryClass, String entryMethod, String returnType, List<String> paramTypes) {
        StringBuilder sb = new StringBuilder();
        if (paramTypes == null) paramTypes = Collections.emptyList();

        JavaClassType classType = factory.getClassType(entryClass);
        MethodSignature entrySignature = factory.getMethodSignature(classType, entryMethod, returnType, paramTypes);

        CallGraph cg;
        String algoUpper = algorithm.toUpperCase();
        if (algoUpper.equals("CHA")) {
            cg = new ClassHierarchyAnalysisAlgorithm(view).initialize(Collections.singletonList(entrySignature));
        } else if (algoUpper.equals("RTA")) {
            cg = new RapidTypeAnalysisAlgorithm(view).initialize(Collections.singletonList(entrySignature));
        } else if (algoUpper.equals("SPARK")) {
            SparkOptions options = SparkOptions.builder().onFlyCallGraph(true).build();
            Spark spark = Spark.builder().view(view).entryPoints(Collections.singletonList(entrySignature)).sparkOptions(options).build();
            spark.solve();
            cg = spark.getCallGraph();
        } else {
            return "Error: Unknown algorithm: " + algorithm + ". Choose CHA, RTA, or SPARK.";
        }

        sb.append("=== CALL GRAPH FACT ===\n");
        sb.append("Target: ").append(entrySignature).append("\n");
        sb.append("Algorithm: ").append(algoUpper).append("\n");
        sb.append("Total Reachable Methods: ").append(cg.getMethodSignatures().size()).append("\n");

        sb.append("\nCalls FROM target:\n");
        cg.callTargetsFrom(entrySignature).forEach(callee -> sb.append(" -> ").append(callee).append("\n"));

        sb.append("\nCalls TO target:\n");
        cg.callSourcesTo(entrySignature).forEach(caller -> sb.append(" <- ").append(caller).append("\n"));

        return sb.toString();
    }

    private static boolean isProductionClass(String className) {
        String lower = className.toLowerCase();
        return !lower.contains(".metrics.") &&
               !lower.contains(".examples.") &&
               !lower.contains("benchmark") &&
               !lower.contains("test");
    }

    private List<JavaSootClass> getClassesToScan(String scopeClass) {
        List<JavaSootClass> classes = new ArrayList<>();
        if (scopeClass != null && !scopeClass.trim().isEmpty()) {
            JavaClassType resolved = resolveClassType(scopeClass.trim());
            String fq = resolved.getFullyQualifiedName();
            String innerPrefix = fq + "$";
            view.getClasses()
                .filter(c -> c.isApplicationClass() && c instanceof JavaSootClass)
                .map(c -> (JavaSootClass) c)
                .filter(c -> c.getName().equals(fq) || c.getName().startsWith(innerPrefix))
                .forEach(classes::add);
        } else {
            // Only scan production application classes, skipping benchmarks, examples, and tests
            view.getClasses()
                .filter(c -> c.isApplicationClass() && c instanceof JavaSootClass)
                .map(c -> (JavaSootClass) c)
                .filter(c -> isProductionClass(c.getName()))
                .forEach(classes::add);
        }
        classes.sort(Comparator.comparing(JavaSootClass::getName));
        return classes;
    }

    private static final class MatchRecord {
        final String siteLabel;
        final String targetLabel;
        final String detailBlock;

        MatchRecord(String siteLabel, String targetLabel, String detailBlock) {
            this.siteLabel = siteLabel;
            this.targetLabel = targetLabel;
            this.detailBlock = detailBlock;
        }
    }

    private MatchRecord makeMatchRecord(SootMethod enclosingMethod, Stmt stmt, String targetLabel, String detail) {
        return makeMatchRecord(enclosingMethod, stmt, targetLabel, detail, null);
    }

    private MatchRecord makeMatchRecord(SootMethod enclosingMethod, Stmt stmt, String targetLabel, String detail, String allocMethod) {
        int line = stmt.getPositionInfo().getStmtPosition().getFirstLine();
        String baseLabel = enclosingMethod.getName();
        if (allocMethod != null && !allocMethod.isEmpty() && !allocMethod.equals(baseLabel)) {
            baseLabel = baseLabel + " (via " + allocMethod + ")";
        }
        String siteLabel = line > 0 ? baseLabel + ":" + line : baseLabel;
        return new MatchRecord(siteLabel, targetLabel, formatMatch(enclosingMethod, stmt, detail));
    }

    private String formatMatch(SootMethod enclosingMethod, Stmt stmt, String detail) {
        StringBuilder sb = new StringBuilder();
        sb.append("\nMatch Found:\n");
        sb.append(" - ").append(detail).append("\n");
        sb.append(" - Enclosing Method: ").append(enclosingMethod.getSignature()).append("\n");

        int line = stmt.getPositionInfo().getStmtPosition().getFirstLine();
        if (line > 0) {
            sb.append(" - Source Line: ").append(line).append("\n");
        }
        sb.append(" - Jimple Stmt: ").append(stmt.toString()).append("\n");
        return sb.toString();
    }

    private void appendGroupedMatches(
            StringBuilder sb,
            Map<String, List<MatchRecord>> matchesByOuter,
            int totalMatches,
            int maxPerContainer,
            int maxDetailedTotal) {
        sb.append("Total Matches: ").append(totalMatches)
          .append(" across ").append(matchesByOuter.size()).append(" declaring files/containers\n");
        sb.append("Containers summary:");
        int summaryCount = 0;
        for (Map.Entry<String, List<MatchRecord>> entry : matchesByOuter.entrySet()) {
            if (summaryCount > 0) sb.append(",");
            sb.append(" ").append(entry.getKey()).append(" (").append(entry.getValue().size()).append(")");
            summaryCount++;
            if (summaryCount >= 40) {
                sb.append(", ... (+").append(matchesByOuter.size() - summaryCount).append(" more containers)");
                break;
            }
        }
        sb.append("\n");

        sb.append("Container sites overview:\n");
        int overviewCount = 0;
        for (Map.Entry<String, List<MatchRecord>> entry : matchesByOuter.entrySet()) {
            if (overviewCount >= 24) {
                sb.append(" - ... (+").append(matchesByOuter.size() - overviewCount).append(" more containers)\n");
                break;
            }
            overviewCount++;
            LinkedHashSet<String> sites = new LinkedHashSet<>();
            LinkedHashSet<String> targets = new LinkedHashSet<>();
            for (MatchRecord rec : entry.getValue()) {
                if (sites.size() < 6) sites.add(rec.siteLabel);
                if (targets.size() < 2) targets.add(rec.targetLabel);
            }
            sb.append(" - ").append(entry.getKey())
              .append(": ").append(String.join(", ", sites));
            if (entry.getValue().size() > 6) {
                sb.append(", ...");
            }
            sb.append(" [").append(String.join(", ", targets)).append("]\n");
        }

        int emittedTotal = 0;
        int containersShown = 0;
        for (Map.Entry<String, List<MatchRecord>> entry : matchesByOuter.entrySet()) {
            if (emittedTotal >= maxDetailedTotal) {
                sb.append("\n(").append(matchesByOuter.size() - containersShown)
                  .append(" additional containers omitted from detailed output; refine with scope_class or signature_filter)\n");
                break;
            }
            containersShown++;
            String outer = entry.getKey();
            List<MatchRecord> containerMatches = entry.getValue();
            sb.append("\n--- Container: ").append(outer)
              .append(" (").append(containerMatches.size()).append(" matches) ---");
            int limit = Math.min(containerMatches.size(), maxPerContainer);
            for (int i = 0; i < limit && emittedTotal < maxDetailedTotal; i++) {
                sb.append(containerMatches.get(i).detailBlock);
                emittedTotal++;
            }
            if (containerMatches.size() > limit) {
                sb.append("  (").append(containerMatches.size() - limit)
                  .append(" additional matches in ").append(outer).append(" omitted)\n");
            }
        }
    }

    private String emptyToNull(String val) {
        return (val == null || val.trim().isEmpty()) ? null : val.trim();
    }

    private String executeCommand(String mode, List<String> cmdArgs) {
        switch (mode.toLowerCase()) {
            case "hierarchy":
                if (cmdArgs.isEmpty()) throw new IllegalArgumentException("Usage: hierarchy <class-name> [target-method]");
                return getHierarchy(cmdArgs.get(0), cmdArgs.size() > 1 ? emptyToNull(cmdArgs.get(1)) : null);
            case "inspect-method":
                if (cmdArgs.size() < 2) throw new IllegalArgumentException("Usage: inspect-method <class-name> <method-name>");
                return inspectMethod(cmdArgs.get(0), cmdArgs.get(1));
            case "find-allocations":
                if (cmdArgs.isEmpty()) throw new IllegalArgumentException("Usage: find-allocations <class-name> [scope-class]");
                return findAllocations(cmdArgs.get(0), cmdArgs.size() > 1 ? emptyToNull(cmdArgs.get(1)) : null);
            case "find-invocations":
                if (cmdArgs.size() < 2) throw new IllegalArgumentException("Usage: find-invocations <class-name> <method-name> [scope-class] [signature-filter]");
                return findInvocations(
                        cmdArgs.get(0),
                        cmdArgs.get(1),
                        cmdArgs.size() > 2 ? emptyToNull(cmdArgs.get(2)) : null,
                        cmdArgs.size() > 3 ? emptyToNull(cmdArgs.get(3)) : null
                );
            case "callgraph":
                if (cmdArgs.size() < 4) {
                    throw new IllegalArgumentException("Usage: callgraph <cha|rta|spark> <entry-class> <entry-method> <return-type> [param-types...]");
                }
                List<String> params = cmdArgs.size() > 4 ? cmdArgs.subList(4, cmdArgs.size()) : Collections.emptyList();
                return getCallGraph(cmdArgs.get(0), cmdArgs.get(1), cmdArgs.get(2), cmdArgs.get(3), params);
            default:
                throw new IllegalArgumentException("Unknown mode '" + mode + "'");
        }
    }

    public static void main(String[] args) throws Exception {
        List<String> pos = new ArrayList<>();
        String libs = System.getenv("SOOTUP_LIBRARY_PATHS");
        String runtime = System.getenv("SOOTUP_RUNTIME_PATHS");
        for (int i = 0; i < args.length; i++) {
            if ("--libs".equals(args[i]) && i + 1 < args.length) {
                libs = args[++i];
            } else if ("--runtime".equals(args[i]) && i + 1 < args.length) {
                runtime = args[++i];
            } else {
                pos.add(args[i]);
            }
        }

        if (pos.size() < 2) {
            System.err.println("Usage: java org.sootup.analyzer.SootUpAnalyzer [--libs <jars>] [--runtime <paths>] <target-dir> <mode|--batch> [args...]");
            System.exit(1);
        }
        String targetDir = pos.get(0);
        String mode = pos.get(1).toLowerCase();
        SootUpAnalyzer analyzer = new SootUpAnalyzer(targetDir, libs, runtime);

        if ("--batch".equals(mode)) {
            try (BufferedReader reader = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8))) {
                String line;
                while ((line = reader.readLine()) != null) {
                    if (line.trim().isEmpty()) continue;
                    String[] parts = line.split("\t", -1);
                    String cmdMode = parts[0].trim();
                    List<String> cmdArgs = new ArrayList<>();
                    for (int i = 1; i < parts.length; i++) {
                        cmdArgs.add(parts[i]);
                    }
                    try {
                        System.out.println(analyzer.executeCommand(cmdMode, cmdArgs));
                    } catch (Exception e) {
                        System.out.println("Error: " + e.getMessage());
                    }
                    System.out.println("__SOOTUP_END__");
                    System.out.flush();
                }
            }
            return;
        }

        try {
            List<String> cmdArgs = pos.size() > 2 ? pos.subList(2, pos.size()) : Collections.emptyList();
            System.out.println(analyzer.executeCommand(mode, cmdArgs));
        } catch (IllegalArgumentException e) {
            System.err.println("Error: " + e.getMessage());
            System.exit(1);
        }
    }
}
