package org.sootup.analyzer;

import sootup.core.inputlocation.AnalysisInputLocation;
import sootup.java.bytecode.frontend.inputlocation.PathBasedAnalysisInputLocation;
import sootup.java.bytecode.frontend.inputlocation.DefaultRuntimeAnalysisInputLocation;
import sootup.core.model.SourceType;
import sootup.java.core.views.JavaView;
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
    private final List<String> applicationClassNames;
    private SafeTypeHierarchy safeHierarchyCache;

    public SootUpAnalyzer(String targetDir) {
        this(targetDir, System.getenv("SOOTUP_LIBRARY_PATHS"), System.getenv("SOOTUP_RUNTIME_PATHS"));
    }

    public SootUpAnalyzer(String targetDir, String libraryPaths, String runtimePaths) {
        List<AnalysisInputLocation> inputLocations = new ArrayList<>();
        Set<String> appNames = new LinkedHashSet<>();

        // 1. Application class directories first so project classes always take precedence
        if (targetDir != null && !targetDir.trim().isEmpty()) {
            for (String rawPath : targetDir.split(",")) {
                String trimmed = rawPath.trim();
                if (!trimmed.isEmpty()) {
                    Path p = Paths.get(trimmed);
                    if (Files.exists(p)) {
                        inputLocations.add(PathBasedAnalysisInputLocation.create(p, SourceType.Application));
                        if (Files.isDirectory(p)) {
                            collectClassNamesFromDir(p, appNames);
                        }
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
        List<String> sortedNames = new ArrayList<>(appNames);
        sortedNames.sort(SootUpAnalyzer::compareInnerClassNames);
        this.applicationClassNames = Collections.unmodifiableList(sortedNames);
    }

    private static void collectClassNamesFromDir(Path root, Set<String> out) {
        try (Stream<Path> walk = Files.walk(root)) {
            walk.filter(Files::isRegularFile)
                .forEach(file -> {
                    String rel = root.relativize(file).toString().replace('\\', '/');
                    if (!rel.endsWith(".class")) return;
                    if (rel.startsWith("META-INF/") || rel.endsWith("module-info.class") || rel.endsWith("package-info.class")) {
                        return;
                    }
                    String fqcn = rel.substring(0, rel.length() - 6).replace('/', '.');
                    if (!fqcn.isEmpty()) {
                        out.add(fqcn);
                    }
                });
        } catch (Exception ignored) {
        }
    }

    private Optional<JavaSootClass> safeGetClass(ClassType classType) {
        if (classType == null) {
            return Optional.empty();
        }
        try {
            return view.getClass(classType);
        } catch (Throwable ignored) {
            return Optional.empty();
        }
    }

    private Optional<JavaSootClass> safeGetClass(String fqcn) {
        if (fqcn == null || fqcn.isEmpty()) {
            return Optional.empty();
        }
        try {
            return view.getClass(factory.getClassType(fqcn));
        } catch (Throwable ignored) {
            return Optional.empty();
        }
    }

    public JavaView getView() {
        return view;
    }

    public JavaIdentifierFactory getFactory() {
        return factory;
    }

    /**
     * Resolves a JavaClassType, supporting FQCN, nested dot notation (Outer.Inner), and simple class names.
     * Prefers production application classes and shallower package names over arbitrary hash iteration order.
     */
    public JavaClassType resolveClassType(String targetClassName) {
        if (targetClassName == null || targetClassName.trim().isEmpty()) {
            return factory.getClassType("");
        }
        String trimmed = targetClassName.trim();
        JavaClassType classType = factory.getClassType(trimmed);
        if (safeGetClass(classType).isPresent()) {
            return classType;
        }

        // Handle Outer.Inner or pkg.Outer.Inner dot-notation -> Outer$Inner
        String dotCandidate = trimmed;
        for (int hop = 0; hop < 3 && dotCandidate.contains("."); hop++) {
            int lastDot = dotCandidate.lastIndexOf('.');
            dotCandidate = dotCandidate.substring(0, lastDot) + "$" + dotCandidate.substring(lastDot + 1);
            JavaClassType innerType = factory.getClassType(dotCandidate);
            if (safeGetClass(innerType).isPresent()) {
                return innerType;
            }
        }

        String suffix = "." + trimmed;
        List<String> nameMatches = applicationClassNames.stream()
                .filter(n -> n.equals(trimmed)
                        || n.endsWith(suffix)
                        || n.endsWith("$" + trimmed))
                .sorted(Comparator
                        .comparing((String n) -> !isProductionClass(n))
                        .thenComparing(n -> n.contains(".internal."))
                        .thenComparingInt(String::length)
                        .thenComparing(n -> n))
                .collect(java.util.stream.Collectors.toList());

        for (String cand : nameMatches) {
            if (safeGetClass(cand).isPresent()) {
                return factory.getClassType(cand);
            }
        }

        // Fallback for common JDK simple names when not present in application dirs
        for (String stdPrefix : new String[]{"java.lang.", "java.util.", "java.io.", "java.math.", "java.text."}) {
            if (safeGetClass(stdPrefix + trimmed).isPresent()) {
                return factory.getClassType(stdPrefix + trimmed);
            }
        }
        return classType;
    }

    /**
     * When a simple class name (no package dot) resolves to multiple production classes
     * (e.g., parallel compiler/backend packages like eclipse vs javac), returns all matching
     * FQCNs so callers are explicitly warned instead of silently seeing only one twin.
     */
    private List<String> findAmbiguousSimpleNameMatches(String targetClassName) {
        if (targetClassName == null) {
            return Collections.emptyList();
        }
        String trimmed = targetClassName.trim();
        if (trimmed.isEmpty() || trimmed.equals("*") || trimmed.contains(".") || trimmed.contains("$")) {
            return Collections.emptyList();
        }
        if (safeGetClass(factory.getClassType(trimmed)).isPresent()) {
            return Collections.emptyList();
        }
        String suffix = "." + trimmed;
        List<String> matches = applicationClassNames.stream()
                .filter(n -> n.endsWith(suffix) && isProductionClass(n))
                .distinct()
                .sorted()
                .collect(java.util.stream.Collectors.toList());
        return matches.size() > 1 ? matches : Collections.emptyList();
    }

    private void appendAmbiguousSimpleNameNote(StringBuilder sb, String targetClassName, String resolvedFqn) {
        List<String> matches = findAmbiguousSimpleNameMatches(targetClassName);
        if (matches.size() <= 1) {
            return;
        }
        int limit = Math.min(matches.size(), 8);
        sb.append("[Note: Simple class name '").append(targetClassName.trim())
          .append("' matches ").append(matches.size()).append(" classes: ")
          .append(String.join(", ", matches.subList(0, limit)));
        if (matches.size() > limit) {
            sb.append(", ... (+").append(matches.size() - limit).append(" more)");
        }
        sb.append(". Showing ").append(resolvedFqn)
          .append("; query by FQCN to inspect the other(s).]\n");
    }

    private String findAllocatingMethod(String innerClassName, String outerClassName) {
        JavaClassType outerType = resolveClassType(outerClassName);
        Optional<JavaSootClass> outerOpt = safeGetClass(outerType);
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
        Optional<JavaSootClass> scOpt = safeGetClass(classFqn);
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

    private static int compareInnerClassNames(String a, String b) {
        if (a.equals(b)) return 0;
        String[] pa = a.split("\\$");
        String[] pb = b.split("\\$");
        int baseCmp = pa[0].compareTo(pb[0]);
        if (baseCmp != 0) return baseCmp;
        int minLen = Math.min(pa.length, pb.length);
        for (int i = 1; i < minLen; i++) {
            boolean aNum = pa[i].chars().allMatch(Character::isDigit);
            boolean bNum = pb[i].chars().allMatch(Character::isDigit);
            if (aNum && bNum) {
                int cmp = Integer.compare(Integer.parseInt(pa[i]), Integer.parseInt(pb[i]));
                if (cmp != 0) return cmp;
            } else if (aNum != bNum) {
                return aNum ? -1 : 1;
            } else {
                int cmp = pa[i].compareTo(pb[i]);
                if (cmp != 0) return cmp;
            }
        }
        return Integer.compare(pa.length, pb.length);
    }

    private static final int MAX_DECLARING_OUTERS_INLINE = 15;
    private static final int MAX_CONTAINERS_SUMMARY = 20;
    private static final int MAX_CONTAINER_OVERVIEW = 18;
    private static final int MAX_CALLGRAPH_EDGES = 25;
    private static final int MAX_INSPECT_BATCH_CHARS = 8000;

    private static boolean isJdkOrInternalRuntimeClass(String className) {
        return className.startsWith("java.")
                || className.startsWith("javax.")
                || className.startsWith("jdk.")
                || className.startsWith("sun.")
                || className.startsWith("com.sun.");
    }

    private void appendGroupedSubclasses(StringBuilder sb, Collection<ClassType> subclasses, String targetMethod) {
        Map<String, List<String>> byOuter = new TreeMap<>();
        for (ClassType sc : subclasses) {
            String name = sc.getFullyQualifiedName();
            if (!isProductionClass(name)) continue;
            String outer = outerClassName(name);
            byOuter.computeIfAbsent(outer, k -> new ArrayList<>()).add(name);
        }
        boolean hasMethodFilter = targetMethod != null && !targetMethod.trim().isEmpty();
        String trimmedMethod = hasMethodFilter ? targetMethod.trim() : "";

        // Precompute method-match counts so large hierarchies filtered by target_method
        // only emit containers that actually declare/override the requested method.
        Map<String, List<String>> matchingByOuter = new TreeMap<>();
        Map<String, List<String>> anonymousByOuter = new HashMap<>();
        Map<String, Integer> matchCounts = new HashMap<>();
        int totalContainersWithMethod = 0;

        for (Map.Entry<String, List<String>> e : byOuter.entrySet()) {
            String outer = e.getKey();
            List<String> list = e.getValue();
            list.sort(SootUpAnalyzer::compareInnerClassNames);
            int methodMatchCount = 0;
            List<String> highlighted = new ArrayList<>();
            List<String> anonymous = new ArrayList<>();

            for (String sub : list) {
                boolean declaresMethod = hasMethodFilter && classDeclaresMethod(sub, trimmedMethod);
                if (declaresMethod) {
                    methodMatchCount++;
                }
                if (sub.contains("$")) {
                    String allocMethod = findAllocatingMethod(sub, outer);
                    StringBuilder entry = new StringBuilder("   - ").append(sub);
                    boolean isNotable = declaresMethod || (allocMethod != null && !allocMethod.equals("<init>") && !allocMethod.equals("<clinit>"));
                    if (declaresMethod) {
                        entry.append(" [declares ").append(trimmedMethod).append("]");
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
                    String suffix = declaresMethod ? " [declares " + trimmedMethod + "]" : "";
                    highlighted.add("   - " + sub + suffix);
                }
            }

            matchCounts.put(outer, methodMatchCount);
            if (methodMatchCount > 0) {
                totalContainersWithMethod++;
            }
            matchingByOuter.put(outer, highlighted);
            anonymousByOuter.put(outer, anonymous);
        }

        boolean filterToMethodMatches = hasMethodFilter && byOuter.size() > 12;
        Map<String, List<String>> displayMap = new TreeMap<>();
        if (filterToMethodMatches) {
            for (Map.Entry<String, List<String>> e : byOuter.entrySet()) {
                if (matchCounts.getOrDefault(e.getKey(), 0) > 0) {
                    displayMap.put(e.getKey(), e.getValue());
                }
            }
        } else {
            displayMap.putAll(byOuter);
        }

        sb.append(" (Found ").append(subclasses.size()).append(" subclasses across ").append(byOuter.size()).append(" declaring files/containers");
        if (filterToMethodMatches) {
            sb.append("; ").append(totalContainersWithMethod).append(" declaring ").append(trimmedMethod);
        }
        sb.append("):\n");

        if (filterToMethodMatches && displayMap.isEmpty()) {
            List<String> keys = new ArrayList<>(byOuter.keySet());
            int inlineCount = Math.min(keys.size(), MAX_DECLARING_OUTERS_INLINE);
            sb.append(" Declaring outer files/classes: ")
              .append(String.join(", ", keys.subList(0, inlineCount)));
            if (keys.size() > inlineCount) {
                sb.append(", ... (+").append(keys.size() - inlineCount).append(" more)");
            }
            sb.append("\n");
            // When 0 subclasses declare the filter method (e.g. caller passed an entry/wrapper method),
            // keep compact factory-site highlights for modest hierarchies (<=30 containers) instead of
            // dropping all anonymous inner classes.
            if (byOuter.size() <= 30) {
                int shown = 0;
                for (Map.Entry<String, List<String>> e : byOuter.entrySet()) {
                    if (shown >= 8) {
                        sb.append(" (").append(byOuter.size() - shown)
                          .append(" additional declaring container(s) omitted)\n");
                        break;
                    }
                    String outer = e.getKey();
                    List<String> list = e.getValue();
                    List<String> highlighted = matchingByOuter.get(outer);
                    if (highlighted == null || highlighted.isEmpty()) continue;
                    shown++;
                    sb.append("\n [Declared in file/class: ").append(outer).append("] (").append(list.size()).append(" subclasses):\n");
                    int printed = 0;
                    for (String s : highlighted) {
                        if (printed >= 6) {
                            sb.append("   - [").append(highlighted.size() - printed).append(" more in ").append(outer).append("]\n");
                            break;
                        }
                        sb.append(s).append("\n");
                        printed++;
                    }
                }
            } else {
                sb.append(" (No subclasses directly declare '").append(trimmedMethod)
                  .append("'; omitted ").append(byOuter.size()).append(" detailed entries)\n");
            }
            return;
        }

        if (!displayMap.isEmpty()) {
            List<String> keys = new ArrayList<>(displayMap.keySet());
            int inlineCount = Math.min(keys.size(), MAX_DECLARING_OUTERS_INLINE);
            sb.append(" Declaring outer files/classes: ")
              .append(String.join(", ", keys.subList(0, inlineCount)));
            if (keys.size() > inlineCount) {
                sb.append(", ... (+").append(keys.size() - inlineCount).append(" more)");
            }
            sb.append("\n");
        }

        int containersPrinted = 0;
        int maxContainersDetailed = MAX_CONTAINER_OVERVIEW;
        for (Map.Entry<String, List<String>> e : displayMap.entrySet()) {
            if (containersPrinted >= maxContainersDetailed) {
                sb.append("\n (").append(displayMap.size() - containersPrinted)
                  .append(" additional declaring container(s) omitted)\n");
                break;
            }
            containersPrinted++;
            String outer = e.getKey();
            List<String> list = e.getValue();
            int methodMatchCount = matchCounts.getOrDefault(outer, 0);
            List<String> highlighted = matchingByOuter.get(outer);
            List<String> anonymous = anonymousByOuter.get(outer);

            sb.append("\n [Declared in file/class: ").append(outer).append("] (").append(list.size()).append(" subclasses");
            if (hasMethodFilter) {
                sb.append(", ").append(methodMatchCount).append(" declaring ").append(trimmedMethod);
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
        }
        if (filterToMethodMatches && byOuter.size() > displayMap.size()) {
            sb.append("\n (Omitted ").append(byOuter.size() - displayMap.size())
              .append(" container(s) that do not declare '").append(trimmedMethod).append("')\n");
        }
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
        appendAmbiguousSimpleNameNote(sb, targetClassName, targetName);
        if (targetMethod != null && !targetMethod.trim().isEmpty()) {
            sb.append("Method Override Filter: ").append(targetMethod.trim()).append("\n");
        }

        if (!safeGetClass(classType).isPresent()) {
            sb.append("Status: Class not found in view.\n");
            return sb.toString();
        }

        SafeTypeHierarchy th = getSafeHierarchy();
        boolean isInterface = th.isInterface(classType);

        if (isInterface) {
            sb.append("\nType: Interface\n");
            sb.append("\nExtended Interfaces:\n");
            List<ClassType> extended = th.directlyExtendedInterfacesOf(classType);
            if (extended.isEmpty()) {
                sb.append(" (None)\n");
            } else {
                extended.forEach(ei -> sb.append(" - ").append(ei.getFullyQualifiedName()).append("\n"));
            }

            sb.append("\nSubinterfaces:\n");
            List<ClassType> subifaces = th.subinterfacesOf(classType);
            if (subifaces.isEmpty()) {
                sb.append(" (None)\n");
            } else {
                subifaces.forEach(si -> sb.append(" - ").append(si.getFullyQualifiedName()).append("\n"));
            }

            sb.append("\nImplementing Classes:\n");
            List<ClassType> implementers = th.implementersOf(classType);
            if (implementers.isEmpty()) {
                sb.append(" (None)\n");
            } else {
                appendGroupedSubclasses(sb, implementers, targetMethod);
            }
            return sb.toString();
        }

        sb.append("\nSuperclasses:\n");
        String trimmedMethod = (targetMethod != null && !targetMethod.trim().isEmpty()) ? targetMethod.trim() : null;
        th.superClassesOf(classType).forEach(sc -> {
            String fqn = sc.getFullyQualifiedName();
            String suffix = (trimmedMethod != null && classDeclaresMethod(fqn, trimmedMethod))
                    ? " [declares " + trimmedMethod + "]"
                    : "";
            sb.append(" - ").append(fqn).append(suffix).append("\n");
        });

        List<ClassType> subclasses = th.subclassesOf(classType);

        sb.append("\nSubclasses:\n");
        if (subclasses.isEmpty()) {
            sb.append(" (None)\n");
            // If class name ends with 's' (plural container), check matching singular base class in same/all packages
            if (targetClassName.endsWith("s")) {
                String simpleName = targetClassName.substring(targetClassName.lastIndexOf('.') + 1);
                String nonPluralSimple = simpleName.substring(0, simpleName.length() - 1);
                Optional<JavaSootClass> appClassOpt = applicationClassNames.stream()
                    .filter(n -> n.endsWith("." + nonPluralSimple) || n.equals(nonPluralSimple))
                    .map(this::safeGetClass)
                    .filter(Optional::isPresent)
                    .map(Optional::get)
                    .findFirst();
                if (appClassOpt.isPresent()) {
                    JavaSootClass appClass = appClassOpt.get();
                    sb.append("\nNOTE: '").append(targetClassName).append("' is a container class with no direct subclasses.")
                      .append("\nSubclasses of base class '").append(appClass.getName()).append("':\n");
                    JavaClassType baseType = factory.getClassType(appClass.getName());
                    List<ClassType> baseSubclasses = th.subclassesOf(baseType);
                    appendGroupedSubclasses(sb, baseSubclasses, targetMethod);
                }
            }
        } else {
            appendGroupedSubclasses(sb, subclasses, targetMethod);
        }

        sb.append("\nImplemented Interfaces:\n");
        th.implementedInterfacesOf(classType).forEach(sc -> {
            String fqn = sc.getFullyQualifiedName();
            String suffix = (trimmedMethod != null && classDeclaresMethod(fqn, trimmedMethod))
                    ? " [declares " + trimmedMethod + "]"
                    : "";
            sb.append(" - ").append(fqn).append(suffix).append("\n");
        });

        return sb.toString();
    }

    /**
     * Primitive 2: Inspect Method
     * Disassembles method body into Jimple 3-address IR with source line mappings.
     * Supports inspecting nested inner classes via includeInner=true (or automatically
     * when the outer class does not declare targetMethod directly).
     */
    public String inspectMethod(String targetClass, String targetMethod) {
        return inspectMethod(targetClass, targetMethod, false);
    }

    public String inspectMethod(String targetClass, String targetMethod, boolean includeInner) {
        StringBuilder sb = new StringBuilder();
        JavaClassType classType = resolveClassType(targetClass);
        Optional<JavaSootClass> scOpt = safeGetClass(classType);

        if (!scOpt.isPresent()) {
            return "Error: Class " + targetClass + " not found.";
        }

        JavaSootClass sc = scOpt.get();
        appendAmbiguousSimpleNameNote(sb, targetClass, sc.getName());
        Set<? extends SootMethod> directMethods = sc.getMethodsByName(targetMethod);

        List<JavaSootClass> innerMatches = Collections.emptyList();
        if (includeInner || directMethods.isEmpty()) {
            String innerPrefix = sc.getName() + "$";
            innerMatches = applicationClassNames.stream()
                    .filter(n -> n.startsWith(innerPrefix))
                    .map(this::safeGetClass)
                    .filter(Optional::isPresent)
                    .map(Optional::get)
                    .filter(c -> !c.getMethodsByName(targetMethod).isEmpty())
                    .sorted((a, b) -> compareInnerClassNames(a.getName(), b.getName()))
                    .collect(java.util.stream.Collectors.toList());
        }

        if (directMethods.isEmpty() && innerMatches.isEmpty()) {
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

        int batchCount = directMethods.size() + (includeInner || directMethods.isEmpty() ? innerMatches.size() : 0);
        int maxStmtsPerMethod = batchCount > 4 ? 15 : Integer.MAX_VALUE;
        boolean compactBatch = batchCount > 4;

        for (SootMethod method : directMethods) {
            appendMethodBodyFact(sb, sc, method, maxStmtsPerMethod, compactBatch);
        }

        if (!innerMatches.isEmpty() && (includeInner || directMethods.isEmpty())) {
            if (directMethods.isEmpty()) {
                sb.append("[Note: '").append(targetMethod).append("' is not declared directly on ")
                  .append(sc.getName()).append("; showing ").append(innerMatches.size())
                  .append(" nested inner class(es) declaring '").append(targetMethod).append("']\n\n");
            }
            int maxInnerClasses = 12;
            int shown = 0;
            for (JavaSootClass innerSc : innerMatches) {
                if (shown >= maxInnerClasses || sb.length() >= MAX_INSPECT_BATCH_CHARS) {
                    List<String> remaining = innerMatches.subList(shown, innerMatches.size()).stream()
                            .map(JavaSootClass::getName)
                            .collect(java.util.stream.Collectors.toList());
                    sb.append("(").append(remaining.size()).append(" additional nested inner classes omitted: ")
                      .append(remaining).append("; query specific inner class directly if needed)\n");
                    break;
                }
                for (SootMethod method : innerSc.getMethodsByName(targetMethod)) {
                    // Skip compiler-generated synthetic bridge overloads when concrete overrides exist
                    if (innerSc.getMethodsByName(targetMethod).size() > 1 && isSyntheticBridge(innerSc, method)) {
                        continue;
                    }
                    appendMethodBodyFact(sb, innerSc, method, maxStmtsPerMethod, compactBatch);
                }
                shown++;
            }
        }
        return sb.toString();
    }

    private static boolean isSyntheticBridge(JavaSootClass sc, SootMethod method) {
        if (!method.hasBody()) {
            return false;
        }
        List<Stmt> stmts = method.getBody().getStmts();
        if (stmts.size() > 8) {
            return false;
        }
        String className = sc.getName();
        String methodName = method.getName();
        for (Stmt stmt : stmts) {
            AbstractInvokeExpr invoke = null;
            if (stmt.isInvokableStmt() && stmt.asInvokableStmt().getInvokeExpr().isPresent()) {
                invoke = stmt.asInvokableStmt().getInvokeExpr().get();
            } else if (stmt.isJAssignStmt() && stmt.asJAssignStmt().getRightOp() instanceof AbstractInvokeExpr) {
                invoke = (AbstractInvokeExpr) stmt.asJAssignStmt().getRightOp();
            }
            if (invoke != null) {
                MethodSignature sig = invoke.getMethodSignature();
                if (sig.getDeclClassType().getFullyQualifiedName().equals(className)
                        && sig.getName().equals(methodName)) {
                    return true;
                }
            }
        }
        return false;
    }

    private void appendMethodBodyFact(StringBuilder sb, JavaSootClass sc, SootMethod method, int maxStmts) {
        appendMethodBodyFact(sb, sc, method, maxStmts, false);
    }

    private void appendMethodBodyFact(StringBuilder sb, JavaSootClass sc, SootMethod method, int maxStmts, boolean compactBatch) {
        sb.append("=== METHOD INSPECTION FACT ===\n");
        sb.append("Signature: ").append(method.getSignature()).append("\n");
        sb.append("Declaring Class: ").append(sc.getName()).append("\n");

        if (sc.hasOuterClass()) {
            sb.append("Outer Class: ").append(sc.getOuterClass().get().getClassName()).append("\n");
        }

        if (!compactBatch) {
            SootClassSource source = sc.getClassSource();
            if (source != null) {
                sb.append("Source File: ").append(source.getSourcePath()).append("\n");
            }
        }

        sb.append("\nJimple Body:\n");
        if (method.hasBody()) {
            List<Stmt> stmts = method.getBody().getStmts();
            int limit = Math.min(stmts.size(), maxStmts);
            for (int i = 0; i < limit; i++) {
                Stmt stmt = stmts.get(i);
                int line = stmt.getPositionInfo().getStmtPosition().getFirstLine();
                String linePrefix = line > 0 ? "[Line " + line + "] " : "[Line ?] ";
                sb.append(linePrefix).append(stmt.toString()).append("\n");
            }
            if (stmts.size() > limit) {
                sb.append("... (").append(stmts.size() - limit).append(" additional Jimple statements omitted)\n");
            }
        } else {
            sb.append("<No body available>\n");
        }
        sb.append("\n");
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
        SafeTypeHierarchy th = getSafeHierarchy();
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
            addSubtypeNames(th, baseType, matchTypes);
        }

        // If targetClass is a base class or interface with subclasses, include all its subtypes
        if (safeGetClass(resolvedType).isPresent()) {
            addSubtypeNames(th, resolvedType, matchTypes);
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
            appendAmbiguousSimpleNameNote(sb, trimmedTarget, resolvedTarget.getFullyQualifiedName());
            targetTypeNames.add(resolvedTarget.getFullyQualifiedName());
            targetTypeNames.add(resolvedTarget.getClassName());
            if (trimmedTarget.contains(".")) {
                targetTypeNames.add(trimmedTarget.substring(trimmedTarget.lastIndexOf('.') + 1));
            }
            try {
                if (safeGetClass(resolvedTarget).isPresent()) {
                    SafeTypeHierarchy th = getSafeHierarchy();
                    if (th.isInterface(resolvedTarget)) {
                        th.implementersOf(resolvedTarget).forEach(c -> targetTypeNames.add(c.getFullyQualifiedName()));
                        th.subinterfacesOf(resolvedTarget).forEach(c -> targetTypeNames.add(c.getFullyQualifiedName()));
                        th.directlyExtendedInterfacesOf(resolvedTarget).forEach(c -> {
                            String anc = c.getFullyQualifiedName();
                            if (!"java.lang.Object".equals(anc) && classDeclaresMethod(anc, targetMethod)) {
                                targetTypeNames.add(anc);
                            }
                        });
                    } else {
                        th.subclassesOf(resolvedTarget).forEach(c -> targetTypeNames.add(c.getFullyQualifiedName()));
                        // Include superclasses & implemented interfaces that declare targetMethod so
                        // querying an overriding subclass discovers polymorphic interface/superclass callers.
                        th.superClassesOf(resolvedTarget).forEach(c -> {
                            String anc = c.getFullyQualifiedName();
                            if (!"java.lang.Object".equals(anc) && classDeclaresMethod(anc, targetMethod)) {
                                targetTypeNames.add(anc);
                            }
                        });
                        th.implementedInterfacesOf(resolvedTarget).forEach(c -> {
                            String anc = c.getFullyQualifiedName();
                            if (!"java.lang.Object".equals(anc) && classDeclaresMethod(anc, targetMethod)) {
                                targetTypeNames.add(anc);
                            }
                        });
                    }
                }
            } catch (Throwable ignored) {
                // Fall back to direct target class name matching if class resolution fails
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
            boolean hasScope = scopeClass != null && !scopeClass.trim().isEmpty();
            int maxPerContainer = hasScope ? 15 : (totalMatches <= 24 ? 12 : 3);
            int maxDetailedTotal = hasScope ? 45 : 36;
            appendGroupedMatches(sb, matchesByOuter, totalMatches, maxPerContainer, maxDetailedTotal);
        }
        return sb.toString();
    }

    /**
     * Primitive 5: Call Graph
     * Computes interprocedural call graph using CHA, RTA, or SPARK.
     */
    public String getCallGraph(String algorithm, String entryClass, String entryMethod, String returnType, List<String> paramTypes) {
        return getCallGraph(algorithm, entryClass, entryMethod, returnType, paramTypes, 1);
    }

    public String getCallGraph(
            String algorithm,
            String entryClass,
            String entryMethod,
            String returnType,
            List<String> paramTypes,
            int maxDepth) {
        StringBuilder sb = new StringBuilder();
        if (paramTypes == null) paramTypes = Collections.emptyList();
        int depth = Math.max(1, Math.min(3, maxDepth));

        JavaClassType classType = resolveClassType(entryClass);
        MethodSignature entrySignature = resolveCallGraphEntry(classType, entryMethod, returnType, paramTypes, sb);
        if (entrySignature == null) {
            return sb.toString();
        }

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
        appendAmbiguousSimpleNameNote(sb, entryClass, classType.getFullyQualifiedName());
        sb.append("Algorithm: ").append(algoUpper).append(" | Max Depth: ").append(depth).append("\n");
        sb.append("Total Reachable Methods: ").append(cg.getMethodSignatures().size()).append("\n");

        appendCallGraphNeighbors(sb, cg, entrySignature, true, depth);
        appendCallGraphNeighbors(sb, cg, entrySignature, false, depth);

        return sb.toString();
    }

    private MethodSignature resolveCallGraphEntry(
            JavaClassType classType,
            String entryMethod,
            String returnType,
            List<String> paramTypes,
            StringBuilder errOut) {
        String normRet = returnType == null ? "" : returnType.trim();
        boolean autoResolve = normRet.isEmpty() || normRet.equals("*") || normRet.equalsIgnoreCase("auto");
        if (!autoResolve) {
            return factory.getMethodSignature(classType, entryMethod, normRet, paramTypes);
        }

        Optional<JavaSootClass> scOpt = safeGetClass(classType);
        if (!scOpt.isPresent()) {
            errOut.append("Error: Class ").append(classType.getFullyQualifiedName()).append(" not found in view.\n");
            return null;
        }
        JavaSootClass sc = scOpt.get();
        List<SootMethod> matches = new ArrayList<>(sc.getMethodsByName(entryMethod));
        if (matches.isEmpty()) {
            List<String> available = sc.getMethods().stream()
                    .map(SootMethod::getName)
                    .filter(m -> !m.startsWith("<"))
                    .distinct()
                    .sorted()
                    .limit(20)
                    .collect(java.util.stream.Collectors.toList());
            errOut.append("Error: Method '").append(entryMethod).append("' not found in ").append(sc.getName()).append(".\n");
            if (!available.isEmpty()) {
                errOut.append("Available methods: ").append(available).append("\n");
            }
            return null;
        }

        final List<String> wantedParams = paramTypes;
        matches.sort(Comparator
                .comparing((SootMethod m) -> !wantedParams.isEmpty() && m.getParameterCount() != wantedParams.size())
                .thenComparingInt(SootMethod::getParameterCount)
                .thenComparing(m -> m.getSignature().toString()));

        if (!wantedParams.isEmpty()) {
            for (SootMethod m : matches) {
                if (m.getParameterCount() == wantedParams.size()) {
                    boolean allMatch = true;
                    for (int i = 0; i < wantedParams.size(); i++) {
                        String actual = m.getParameterType(i).toString();
                        String expected = wantedParams.get(i).trim();
                        if (!actual.equals(expected) && !actual.endsWith("." + expected)) {
                            allMatch = false;
                            break;
                        }
                    }
                    if (allMatch) {
                        return m.getSignature();
                    }
                }
            }
        }
        return matches.get(0).getSignature();
    }

    private void appendCallGraphNeighbors(
            StringBuilder sb,
            CallGraph cg,
            MethodSignature root,
            boolean outgoing,
            int maxDepth) {
        sb.append(outgoing ? "\nCalls FROM target:\n" : "\nCalls TO target:\n");
        String arrow = outgoing ? " -> " : " <- ";
        LinkedHashMap<MethodSignature, Integer> visited = new LinkedHashMap<>();
        ArrayDeque<MethodSignature> queue = new ArrayDeque<>();
        visited.put(root, 0);
        queue.add(root);

        int emitted = 0;
        int omitted = 0;
        int omittedJdk = 0;
        int maxJdkFallback = 5;
        int emittedJdk = 0;
        while (!queue.isEmpty()) {
            MethodSignature cur = queue.poll();
            int curDepth = visited.get(cur);
            if (curDepth >= maxDepth) continue;

            Iterable<MethodSignature> neighbors = outgoing ? cg.callTargetsFrom(cur) : cg.callSourcesTo(cur);
            List<MethodSignature> prodEdges = new ArrayList<>();
            List<MethodSignature> otherEdges = new ArrayList<>();
            List<MethodSignature> jdkEdges = new ArrayList<>();
            for (MethodSignature nb : neighbors) {
                if (visited.containsKey(nb)) continue;
                String clsName = nb.getDeclClassType().getFullyQualifiedName();
                if (isJdkOrInternalRuntimeClass(clsName)) {
                    jdkEdges.add(nb);
                } else if (isProductionClass(clsName)) {
                    prodEdges.add(nb);
                } else {
                    otherEdges.add(nb);
                }
            }
            prodEdges.sort(Comparator.comparing(MethodSignature::toString));
            otherEdges.sort(Comparator.comparing(MethodSignature::toString));
            jdkEdges.sort(Comparator.comparing(MethodSignature::toString));

            List<MethodSignature> ordered = new ArrayList<>(prodEdges.size() + otherEdges.size() + jdkEdges.size());
            ordered.addAll(prodEdges);
            ordered.addAll(otherEdges);
            ordered.addAll(jdkEdges);

            for (MethodSignature nb : ordered) {
                if (visited.containsKey(nb)) continue;
                visited.put(nb, curDepth + 1);
                boolean isJdk = isJdkOrInternalRuntimeClass(nb.getDeclClassType().getFullyQualifiedName());
                if (isJdk && (emitted >= MAX_CALLGRAPH_EDGES || emittedJdk >= maxJdkFallback || !prodEdges.isEmpty())) {
                    omittedJdk++;
                    continue;
                }
                if (emitted < MAX_CALLGRAPH_EDGES) {
                    String indent = " ".repeat(curDepth + 1);
                    sb.append(indent).append(arrow).append(nb).append("\n");
                    emitted++;
                    if (isJdk) emittedJdk++;
                } else {
                    omitted++;
                }
                if (!isJdk && curDepth + 1 < maxDepth && queue.size() < MAX_CALLGRAPH_EDGES * 2) {
                    queue.add(nb);
                }
            }
        }
        if (emitted == 0) {
            sb.append(" (None)\n");
        }
        if (omitted > 0) {
            sb.append(" ... (+").append(omitted).append(" more application/library edges omitted)\n");
        }
        if (omittedJdk > 0) {
            sb.append(" ... (+").append(omittedJdk).append(" JDK/runtime edges omitted)\n");
        }
    }

    private static boolean isProductionClass(String className) {
        if (className == null || className.isEmpty()) {
            return false;
        }
        if (isJdkOrInternalRuntimeClass(className)) {
            return false;
        }
        String outer = outerClassName(className);
        String[] parts = outer.split("\\.");
        int pkgEnd = Math.max(0, parts.length - 1);
        for (int i = 0; i < pkgEnd; i++) {
            String seg = parts[i].toLowerCase(Locale.ROOT);
            if (seg.equals("test")
                    || seg.equals("tests")
                    || seg.equals("testing")
                    || seg.equals("metrics")
                    || seg.equals("example")
                    || seg.equals("examples")
                    || seg.equals("benchmark")
                    || seg.equals("benchmarks")
                    || seg.equals("jmh")) {
                return false;
            }
        }
        String simple = parts[parts.length - 1];
        if (simple.matches("^Test[A-Z0-9_].*")
                || simple.matches(".*Tests?$")
                || simple.endsWith("TestCase")
                || simple.contains("Benchmark")
                || simple.matches("^Mock[A-Z0-9_].*")) {
            return false;
        }
        return true;
    }

    private List<JavaSootClass> getClassesToScan(String scopeClass) {
        List<JavaSootClass> classes = new ArrayList<>();
        if (scopeClass != null && !scopeClass.trim().isEmpty()) {
            JavaClassType resolved = resolveClassType(scopeClass.trim());
            String fq = resolved.getFullyQualifiedName();
            String innerPrefix = fq + "$";
            if (!applicationClassNames.isEmpty()) {
                for (String n : applicationClassNames) {
                    if (n.equals(fq) || n.startsWith(innerPrefix)) {
                        safeGetClass(n).ifPresent(classes::add);
                    }
                }
            } else {
                view.getClasses()
                    .filter(c -> c.isApplicationClass() && c instanceof JavaSootClass)
                    .map(c -> (JavaSootClass) c)
                    .filter(c -> c.getName().equals(fq) || c.getName().startsWith(innerPrefix))
                    .forEach(classes::add);
            }
        } else if (!applicationClassNames.isEmpty()) {
            for (String n : applicationClassNames) {
                if (isProductionClass(n)) {
                    safeGetClass(n).ifPresent(classes::add);
                }
            }
        } else {
            // Fallback only if targetDir had no walked directories (e.g., JAR target)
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
            if (summaryCount >= MAX_CONTAINERS_SUMMARY) {
                sb.append(", ... (+").append(matchesByOuter.size() - summaryCount).append(" more containers)");
                break;
            }
        }
        sb.append("\n");

        sb.append("Container sites overview:\n");
        int overviewCount = 0;
        for (Map.Entry<String, List<MatchRecord>> entry : matchesByOuter.entrySet()) {
            if (overviewCount >= MAX_CONTAINER_OVERVIEW) {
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

    private void addSubtypeNames(SafeTypeHierarchy th, ClassType type, Set<String> out) {
        List<ClassType> subs = th.isInterface(type) ? th.implementersOf(type) : th.subclassesOf(type);
        for (ClassType sc : subs) {
            out.add(sc.getFullyQualifiedName());
            out.add(sc.getClassName());
        }
    }

    private synchronized SafeTypeHierarchy getSafeHierarchy() {
        if (safeHierarchyCache == null) {
            safeHierarchyCache = new SafeTypeHierarchy();
        }
        return safeHierarchyCache;
    }

    /**
     * Lightweight type hierarchy built from application bytecode plus transitive ancestor
     * resolution via {@link #safeGetClass}, avoiding SootUp {@code ViewTypeHierarchy}'s
     * repeated full-view dependency scans that can throw on malformed dependency JAR classes.
     */
    private final class SafeTypeHierarchy {
        private final Set<String> indexed = new HashSet<>();
        private final Map<String, Boolean> isInterfaceMap = new HashMap<>();
        private final Map<String, String> superClassMap = new HashMap<>();
        private final Map<String, LinkedHashSet<String>> directInterfacesMap = new HashMap<>();
        private final Map<String, LinkedHashSet<String>> directClassSubtypesMap = new HashMap<>();
        private final Map<String, LinkedHashSet<String>> directInterfaceSubtypesMap = new HashMap<>();
        private final Map<String, LinkedHashSet<String>> directImplementersMap = new HashMap<>();

        SafeTypeHierarchy() {
            if (!applicationClassNames.isEmpty()) {
                indexFromQueue(applicationClassNames);
            } else {
                List<String> viewNames = new ArrayList<>();
                try {
                    view.getClasses().forEach(c -> viewNames.add(c.getName()));
                } catch (Throwable ignored) {
                }
                indexFromQueue(viewNames);
            }
        }

        private void ensureIndexed(String fqcn) {
            if (fqcn != null && !fqcn.isEmpty() && !indexed.contains(fqcn)) {
                indexFromQueue(Collections.singletonList(fqcn));
            }
        }

        private void indexFromQueue(Collection<String> seeds) {
            ArrayDeque<String> queue = new ArrayDeque<>(seeds);
            while (!queue.isEmpty()) {
                String cur = queue.poll();
                if (cur == null || cur.isEmpty() || !indexed.add(cur)) {
                    continue;
                }
                Optional<JavaSootClass> opt = safeGetClass(cur);
                if (!opt.isPresent()) {
                    continue;
                }
                JavaSootClass sc = opt.get();
                boolean isIface = sc.isInterface();
                isInterfaceMap.put(cur, isIface);

                if (isIface) {
                    for (ClassType ext : sc.getInterfaces()) {
                        String extName = ext.getFullyQualifiedName();
                        if (!extName.equals(cur)) {
                            directInterfacesMap.computeIfAbsent(cur, k -> new LinkedHashSet<>()).add(extName);
                            directInterfaceSubtypesMap.computeIfAbsent(extName, k -> new LinkedHashSet<>()).add(cur);
                            queue.add(extName);
                        }
                    }
                } else {
                    if (sc.hasSuperclass() && sc.getSuperclass().isPresent()) {
                        String supName = sc.getSuperclass().get().getFullyQualifiedName();
                        if (!supName.equals(cur)) {
                            superClassMap.put(cur, supName);
                            directClassSubtypesMap.computeIfAbsent(supName, k -> new LinkedHashSet<>()).add(cur);
                            queue.add(supName);
                        }
                    }
                    for (ClassType impl : sc.getInterfaces()) {
                        String implName = impl.getFullyQualifiedName();
                        directInterfacesMap.computeIfAbsent(cur, k -> new LinkedHashSet<>()).add(implName);
                        directImplementersMap.computeIfAbsent(implName, k -> new LinkedHashSet<>()).add(cur);
                        queue.add(implName);
                    }
                }
            }
        }

        boolean isInterface(ClassType classType) {
            if (classType == null) return false;
            String fqn = classType.getFullyQualifiedName();
            ensureIndexed(fqn);
            return Boolean.TRUE.equals(isInterfaceMap.get(fqn));
        }

        List<ClassType> directlyExtendedInterfacesOf(ClassType iface) {
            if (iface == null) return Collections.emptyList();
            String fqn = iface.getFullyQualifiedName();
            ensureIndexed(fqn);
            LinkedHashSet<String> exts = directInterfacesMap.getOrDefault(fqn, new LinkedHashSet<>());
            List<ClassType> out = new ArrayList<>(exts.size());
            for (String e : exts) {
                out.add(factory.getClassType(e));
            }
            return out;
        }

        List<ClassType> superClassesOf(ClassType classType) {
            if (classType == null) return Collections.emptyList();
            String fqn = classType.getFullyQualifiedName();
            ensureIndexed(fqn);
            List<ClassType> out = new ArrayList<>();
            Set<String> seen = new HashSet<>();
            seen.add(fqn);
            String cur = superClassMap.get(fqn);
            while (cur != null && seen.add(cur)) {
                out.add(factory.getClassType(cur));
                cur = superClassMap.get(cur);
            }
            return out;
        }

        List<ClassType> subclassesOf(ClassType classType) {
            if (classType == null) return Collections.emptyList();
            String fqn = classType.getFullyQualifiedName();
            ensureIndexed(fqn);
            TreeSet<String> collected = collectBfs(fqn, directClassSubtypesMap);
            List<ClassType> out = new ArrayList<>(collected.size());
            for (String s : collected) {
                out.add(factory.getClassType(s));
            }
            return out;
        }

        List<ClassType> subinterfacesOf(ClassType iface) {
            if (iface == null) return Collections.emptyList();
            String fqn = iface.getFullyQualifiedName();
            ensureIndexed(fqn);
            TreeSet<String> collected = collectBfs(fqn, directInterfaceSubtypesMap);
            List<ClassType> out = new ArrayList<>(collected.size());
            for (String s : collected) {
                out.add(factory.getClassType(s));
            }
            return out;
        }

        List<ClassType> implementersOf(ClassType iface) {
            if (iface == null) return Collections.emptyList();
            String fqn = iface.getFullyQualifiedName();
            ensureIndexed(fqn);
            Set<String> allIfaces = new LinkedHashSet<>();
            allIfaces.add(fqn);
            allIfaces.addAll(collectBfs(fqn, directInterfaceSubtypesMap));

            TreeSet<String> classes = new TreeSet<>();
            ArrayDeque<String> queue = new ArrayDeque<>();
            for (String ifc : allIfaces) {
                LinkedHashSet<String> direct = directImplementersMap.get(ifc);
                if (direct != null) {
                    for (String cls : direct) {
                        if (classes.add(cls)) {
                            queue.add(cls);
                        }
                    }
                }
            }
            while (!queue.isEmpty()) {
                String cls = queue.poll();
                LinkedHashSet<String> subs = directClassSubtypesMap.get(cls);
                if (subs != null) {
                    for (String sub : subs) {
                        if (classes.add(sub)) {
                            queue.add(sub);
                        }
                    }
                }
            }
            List<ClassType> out = new ArrayList<>(classes.size());
            for (String cls : classes) {
                out.add(factory.getClassType(cls));
            }
            return out;
        }

        List<ClassType> implementedInterfacesOf(ClassType classType) {
            if (classType == null) return Collections.emptyList();
            String fqn = classType.getFullyQualifiedName();
            ensureIndexed(fqn);
            Set<String> visited = new LinkedHashSet<>();
            ArrayDeque<String> ifaceQueue = new ArrayDeque<>();

            Set<String> classChain = new LinkedHashSet<>();
            classChain.add(fqn);
            for (ClassType sup : superClassesOf(classType)) {
                classChain.add(sup.getFullyQualifiedName());
            }
            for (String cls : classChain) {
                LinkedHashSet<String> ifs = directInterfacesMap.get(cls);
                if (ifs != null) {
                    for (String ifc : ifs) {
                        if (visited.add(ifc)) {
                            ifaceQueue.add(ifc);
                        }
                    }
                }
            }
            while (!ifaceQueue.isEmpty()) {
                String ifc = ifaceQueue.poll();
                LinkedHashSet<String> exts = directInterfacesMap.get(ifc);
                if (exts != null) {
                    for (String ext : exts) {
                        if (visited.add(ext)) {
                            ifaceQueue.add(ext);
                        }
                    }
                }
            }
            List<ClassType> out = new ArrayList<>(visited.size());
            for (String ifc : visited) {
                out.add(factory.getClassType(ifc));
            }
            return out;
        }

        private TreeSet<String> collectBfs(String root, Map<String, LinkedHashSet<String>> adj) {
            TreeSet<String> result = new TreeSet<>();
            ArrayDeque<String> queue = new ArrayDeque<>();
            LinkedHashSet<String> first = adj.get(root);
            if (first != null) {
                for (String n : first) {
                    if (result.add(n)) {
                        queue.add(n);
                    }
                }
            }
            while (!queue.isEmpty()) {
                String cur = queue.poll();
                LinkedHashSet<String> next = adj.get(cur);
                if (next != null) {
                    for (String n : next) {
                        if (result.add(n)) {
                            queue.add(n);
                        }
                    }
                }
            }
            return result;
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
                if (cmdArgs.size() < 2) throw new IllegalArgumentException("Usage: inspect-method <class-name> <method-name> [include-inner]");
                boolean incInner = cmdArgs.size() > 2 && "true".equalsIgnoreCase(cmdArgs.get(2).trim());
                return inspectMethod(cmdArgs.get(0), cmdArgs.get(1), incInner);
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
                if (cmdArgs.size() < 3) {
                    throw new IllegalArgumentException("Usage: callgraph <cha|rta|spark> <entry-class> <entry-method> [return-type|auto] [param-types...]");
                }
                String retType = cmdArgs.size() > 3 ? cmdArgs.get(3) : "auto";
                List<String> params = cmdArgs.size() > 4 ? cmdArgs.subList(4, cmdArgs.size()) : Collections.emptyList();
                return getCallGraph(cmdArgs.get(0), cmdArgs.get(1), cmdArgs.get(2), retType, params, 1);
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
