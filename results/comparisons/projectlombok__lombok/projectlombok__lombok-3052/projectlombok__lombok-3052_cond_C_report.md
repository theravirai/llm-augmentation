# Fault Localization Report: `projectlombok__lombok-3052`

**Condition:** C  
**Model:** gpt-oss-120b  
**Target Commit:** `ff7b1fbb438dbb378f9e0f725ed5f80fa7b82f55` (Patch getMethodDeclarationNode method instead of individual calls) [Verified Faulty Base Commit]  
**Compilation Status:** OK  
**Exact File Match:** ✅ Yes  
**All Files + Fault Region (Method or ≤25L):** ✅ Yes  

## RQ1: Localization Accuracy
| Metric | Value |
| :--- | :--- |
| File Recall | 100.0% |
| File Precision | 100.0% |
| File F1-Score | 100.0% |
| Method Hit | ✅ Yes (generateDefaultProvider, handle, handle) |
| Min Line Proximity | 0.0 lines |
| All Files + Fault Region (Method or ≤25L) | ✅ Yes |

### File Identification Details
- **Gold Files (2):** `src/core/lombok/javac/handlers/HandleBuilder.java, src/core/lombok/javac/handlers/HandleSuperBuilder.java`
- **Predicted Files (2):** `src/core/lombok/javac/handlers/HandleBuilder.java, src/core/lombok/javac/handlers/HandleSuperBuilder.java`
- **Matched Files (2):** `src/core/lombok/javac/handlers/HandleBuilder.java, src/core/lombok/javac/handlers/HandleSuperBuilder.java`

## RQ2: Efficiency & Cost
| Metric | Value |
| :--- | :--- |
| Tool Calls Count | 17 (13 Source, 4 SootUp MCP) |
| Prompt Tokens | 167045 |
| Completion Tokens | 2703 |
| Total Tokens | 169748 |
| Execution Latency | 60.64s |

## RQ1b: Downstream Patch Synthesis & SWE-bench Verification
| Metric | Value |
| :--- | :--- |
| Patch Generated | ✅ Yes (6 attempt(s)) |
| Container Compile / Style Check | ✅ Passed |
| Verification Attempts | 3 (feedback: `sanitized`) |
| Initial SWE-bench Resolved (Pass@1) | ❌ No (0/2 F2P) |
| Patch Applied cleanly | ✅ Yes |
| FAIL_TO_PASS | 0/2 |
| PASS_TO_PASS | 299/302 |
| SWE-bench Resolved | ❌ No |
| Resolution Notes | Failed 2/2 FAIL_TO_PASS test(s) |
| Repair Tokens | 90946 |
| Repair Latency | 229.10s |
| Verification Latency | 214.43s |

## Step-by-Step Tool Execution Trace
| Step | Tool Type | Tool Name | Arguments | Output Preview |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Source Tool | `search_source_code` | `{"query": "Builder.Default", "path": "", "file_pattern": "*.java", "max_resul...` | === Search Results for 'Builder.Default' (20 matches) === src/core/lombok/javac/handlers/HandleCo... |
| 2 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleBuilder.java", "start_lin...` | === File: src/core/lombok/javac/handlers/HandleBuilder.java (Lines 250-340 of 1023) ===  250 \| 	... |
| 3 | Source Tool | `search_source_code` | `{"query": "generateDefaultProvider", "path": "", "file_pattern": "*.java", "m...` | === Search Results for 'generateDefaultProvider' (6 matches) === src/core/lombok/javac/handlers/H... |
| 4 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleBuilder.java", "start_lin...` | === File: src/core/lombok/javac/handlers/HandleBuilder.java (Lines 800-860 of 1023) ===  800 \| 	... |
| 5 | Source Tool | `search_source_code` | `{"query": "cloneType(", "path": "src/core/lombok/javac/handlers", "max_result...` | BLOCKED: 'search_source_code' is disabled on this turn because you have not called a cross-file S... |
| 6 | SootUp MCP | `sootup_hierarchy` | `{"target_class": "HandleBuilder"}` | === CLASS HIERARCHY FACT === Target: lombok.javac.handlers.HandleBuilder  Superclasses:  - lombok... |
| 7 | SootUp MCP | `sootup_find_invocations` | `{"target_class": "HandleBuilder", "target_method": "generateDefaultProvider"}` | === INVOCATION SITE FACT === Target Method: HandleBuilder.generateDefaultProvider Total Matches: ... |
| 8 | SootUp MCP | `sootup_find_invocations` | `{"target_class": "HandleBuilder", "target_method": "cloneType"}` | === INVOCATION SITE FACT === Target Method: HandleBuilder.cloneType No invocation sites found for... |
| 9 | SootUp MCP | `sootup_inspect_method` | `{"target_class": "HandleBuilder", "target_method": "cloneType", "include_inne...` | Error: Method 'cloneType' not found in HandleBuilder. Available methods in lombok.javac.handlers.... |
| 10 | Source Tool | `search_source_code` | `{"query": "cloneType(", "path": "src/core/lombok/javac", "file_pattern": "*.j...` | === Search Results for 'cloneType(' (20 matches) === src/core/lombok/javac/handlers/HandleWithBy.... |
| 11 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/JavacHandlerUtil.java", "start_...` | === File: src/core/lombok/javac/handlers/JavacHandlerUtil.java (Lines 2020-2060 of 2311) === 2020... |
| 12 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/JavacHandlerUtil.java", "start_...` | === File: src/core/lombok/javac/handlers/JavacHandlerUtil.java (Lines 2060-2100 of 2311) === 2060... |
| 13 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/JavacHandlerUtil.java", "start_...` | === File: src/core/lombok/javac/handlers/JavacHandlerUtil.java (Lines 2100-2130 of 2311) === 2100... |
| 14 | Source Tool | `search_source_code` | `{"query": "nameOfDefaultProvider", "path": "src/core/lombok/javac/handlers", ...` | === Search Results for 'nameOfDefaultProvider' (9 matches) === src/core/lombok/javac/handlers/Han... |
| 15 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleBuilder.java", "start_lin...` | === File: src/core/lombok/javac/handlers/HandleBuilder.java (Lines 730-780 of 1023) ===  730 \| 	... |
| 16 | Source Tool | `search_source_code` | `{"query": "copyTypeParams", "path": "src/core/lombok/javac/handlers", "file_p...` | === Search Results for 'copyTypeParams' (10 matches) === src/core/lombok/javac/handlers/JavacHand... |
| 17 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/JavacHandlerUtil.java", "start_...` | === File: src/core/lombok/javac/handlers/JavacHandlerUtil.java (Lines 1850-1880 of 2311) === 1850... |

## LLM Model Final Diagnosis
```json
The bug likely due to cloneType not handling type annotations? Not.

Given time, likely root cause: generateDefaultProvider returns method with type parameters copied, causing generic method signature that interferes with type inference on Java 11. The fix would be to not copy type parameters for default provider (i.e., pass empty list). So root cause is copyTypeParams being used incorrectly.

Thus affected files: HandleBuilder.java (generateDefaultProvider) and HandleSuperBuilder.java similar. Also maybe Eclipse version but focus on javac.

Provide lines: generateDefaultProvider method lines 814-817. Also call site lines 289 and 211. Provide those.

Let's capture line numbers for generateDefaultProvider method definition lines 807-817.
Now produce JSON.
{
  "localized_files": [
    "src/core/lombok/javac/handlers/HandleBuilder.java",
    "src/core/lombok/javac/handlers/HandleSuperBuilder.java"
  ],
  "localized_classes": [
    "lombok.javac.handlers.HandleBuilder",
    "lombok.javac.handlers.HandleSuperBuilder"
  ],
  "localized_methods": [
    "lombok.javac.handlers.HandleBuilder.generateDefaultProvider",
    "lombok.javac.handlers.HandleBuilder.handle",
    "lombok.javac.handlers.HandleSuperBuilder.handle"
  ],
  "localized_lines": {
    "src/core/lombok/javac/handlers/HandleBuilder.java": [807, 808, 809, 810, 811, 812, 813, 814, 815, 816, 817, 289],
    "src/core/lombok/javac/handlers/HandleSuperBuilder.java": [211, 208, 209, 210]
  },
  "root_cause_explanation": "The bug originates in the `generateDefaultProvider` method used by both `HandleBuilder` and `HandleSuperBuilder`. This method creates a static private method that returns the field's type and copies the enclosing class's type parameters via `copyTypeParams`. When the field's type involves generics (e.g., `MyClass<Integer>`), copying the class's type parameters makes the generated default provider method itself generic. Under Java 11 the compiler infers the generic parameters of this synthetic method incorrectly, causing a mismatch between the expected generic type (`MyClass<Integer>`) and the inferred one (`MyClass<Character>`). The result is the compilation error reported at the `@Builder` annotation line. The fix is to generate the default provider without copying the enclosing class's type parameters (i.e., pass an empty type‑parameter list), ensuring the method is non‑generic and the field's generic type is preserved correctly."
}
```

## Stage-2 Repair Attempts
| Attempt | Verification Round | Status | Compile Check | Tokens | Latency |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 1 | `compile_passed` | ✅ Passed | 11694 | 17.59s |
| 2 | 2 | `partial_search_match` | Not run | 14106 | 37.33s |
| 3 | 2 | `compile_passed` | ✅ Passed | 13906 | 35.05s |
| 4 | 3 | `partial_search_match` | Not run | 17191 | 61.28s |
| 5 | 3 | `partial_search_match` | Not run | 16795 | 38.19s |
| 6 | 3 | `compile_passed` | ✅ Passed | 17254 | 39.52s |

<details>
<summary><b>View Stage-2 System Prompt</b></summary>

```text
You are an expert Java developer generating a minimal, clean, compilable bug-fix patch.
You MUST ONLY edit the localized Java files provided below. Do NOT assume or invent other files.
Review EVERY localized file, method, and line hint provided: if multiple localized files share the same root-cause pattern (e.g., companion subclasses or parallel helper/factory implementations), apply the fix consistently across ALL affected localized files rather than patching only one file.
Preserve null checks (e.g., guard null inputs before unboxing/dereferencing when replacing a null-safe callee), numeric/type precision, and existing exception contracts.
When converting a value for a specific typed handler, field, or adapter (e.g., byte, short, int, long, float, double), narrow/convert to THAT handler's exact target type (e.g., `byteValue()`, `shortValue()`, `floatValue()`) rather than widening to a broader callee overload parameter type (e.g., `longValue()`, `doubleValue()`). Do NOT alter sibling methods that already use a different call/formatting pattern than the reported defect.
Before emitting JSON, verify every localized file and line anchor listed above: patch every anchor that actually exhibits the defect, and leave clean or unrelated files/methods untouched.
Carefully verify the expected behavior in the Issue Description (e.g. whether boundary/empty/zero-length inputs should return empty / be filtered out / throw vs. match) so the edit implements the exact intended semantics.
Use exact APIs, types, imports, and code style/formatting conventions already used in the repository.
In each `search` field, copy existing lines VERBATIM with exact whitespace and indentation (do NOT include `// --- Lines ... ---` headers).
Return STRICT JSON in this exact format:
```json
{
  "edits": [
    {
      "file": "exact/relative/path.java",
      "search": "exact verbatim existing code snippet from the file",
      "replace": "exact replacement code snippet"
    }
  ]
}
```
```
</details>

### Repair Attempt 1 (`compile_passed`)
<details>
<summary><b>Attempt 1: User Prompt</b></summary>

```text
### Target Repository: projectlombok/lombok
### Issue Description:
[BUG] Using @Builder.Default with Java 11 may lead to wrong generic type
**Describe the bug**
When trying to compile a class annotated with `@Builder` and a `@Builder.Default` value, its types cannot be determined correctly which causes an error for the compiler.

This issue occurs within Java 11 but not Java 8.

**To Reproduce**
The following code cannot be compiled.
```MyTest.java
import lombok.Builder;
import lombok.Value;

@Builder
public class MyTest {

    @Builder.Default
    String foo = doSth(MyClass.myInt(), MyClass.myChar());

    @Value
    static class MyClass<T> {
        T value;
        static MyClass<Integer> myInt() {
            return new MyClass<>(42);
        }
        static MyClass<Character> myChar() {
            return new MyClass<>('A');
        }
    }

    static String doSth(MyClass<Integer> i, MyClass<Character> c) {
        return i.value.toString() + c.value.toString();
    }

    public static void main(String... args) {
        MyTest test = MyTest.builder().build();
        System.out.println(test.foo);
    }

}
```

Trying to do so using `javac -cp lombok-1.18.22.jar MyTest.java` will fail with
```
MyTest.java:4: error: incompatible types: MyClass<Integer> cannot be converted to MyClass<Character>
@Builder
^
```

**Expected behavior**
I would expect that the above code compiles

**Version info**
 - Lombok version 1.18.22
 - javac 11.0.13


### Stage-1 Fault Localization (Condition C):
- Localized files: ['src/core/lombok/javac/handlers/HandleBuilder.java', 'src/core/lombok/javac/handlers/HandleSuperBuilder.java']
- Localized methods: ['lombok.javac.handlers.HandleBuilder.generateDefaultProvider', 'lombok.javac.handlers.HandleBuilder.handle', 'lombok.javac.handlers.HandleSuperBuilder.handle']
- Diagnosis summary: The bug originates in the `generateDefaultProvider` method used by both `HandleBuilder` and `HandleSuperBuilder`. This method creates a static private method that returns the field's type and copies the enclosing class's type parameters via `copyTypeParams`. When the field's type involves generics (e.g., `MyClass<Integer>`), copying the class's type parameters makes the generated default provider method itself generic. Under Java 11 the compiler infers the generic parameters of this synthetic method incorrectly, causing a mismatch between the expected generic type (`MyClass<Integer>`) and the inferred one (`MyClass<Character>`). The result is the compilation error reported at the `@Builder` annotation line. The fix is to generate the default provider without copying the enclosing class's type parameters (i.e., pass an empty type‑parameter list), ensuring the method is non‑generic and the field's generic type is preserved correctly.

### Source Code (strictly scoped to localized files):
### File: `src/core/lombok/javac/handlers/HandleBuilder.java` (localized lines: [807, 808, 809, 810, 811, 812, 813, 814, 815, 816, 817, 289])
Localized line anchors:
- Line 289: `JCMethodDecl md = generateDefaultProvider(bfd.nameOfDefaultProvider, fieldNode, td.typarams);`
- Line 807: `public static JCMethodDecl generateDefaultProvider(Name methodName, JavacNode fieldNode, List<JCTypeParameter> params) {`
- Line 808: `JavacTreeMaker maker = fieldNode.getTreeMaker();` [in `public static JCMethodDecl generateDefaultProvider(Name methodName, JavacNode fieldNode, L`]
- Line 809: `JCVariableDecl field = (JCVariableDecl) fieldNode.get();` [in `public static JCMethodDecl generateDefaultProvider(Name methodName, JavacNode fieldNode, L`]
- Line 810: `` [in `public static JCMethodDecl generateDefaultProvider(Name methodName, JavacNode fieldNode, L`]
- Line 811: `JCStatement statement = maker.Return(field.init);` [in `public static JCMethodDecl generateDefaultProvider(Name methodName, JavacNode fieldNode, L`]
- Line 812: `field.init = null;` [in `public static JCMethodDecl generateDefaultProvider(Name methodName, JavacNode fieldNode, L`]
- Line 813: `` [in `public static JCMethodDecl generateDefaultProvider(Name methodName, JavacNode fieldNode, L`]
- Line 814: `JCBlock body = maker.Block(0, List.<JCStatement>of(statement));` [in `public static JCMethodDecl generateDefaultProvider(Name methodName, JavacNode fieldNode, L`]
- Line 815: `int modifiers = Flags.PRIVATE | Flags.STATIC;` [in `public static JCMethodDecl generateDefaultProvider(Name methodName, JavacNode fieldNode, L`]
- Line 816: `return maker.MethodDef(maker.Modifiers(modifiers), methodName, cloneType(maker, field.vartype, fieldNode), copyTypeParams(fieldNode, params), List.<JCVariableDecl>nil(), List.<JCExpression>nil(), body, null);` [in `public static JCMethodDecl generateDefaultProvider(Name methodName, JavacNode fieldNode, L`]
- Line 817: `}` [in `public static JCMethodDecl generateDefaultProvider(Name methodName, JavacNode fieldNode, L`]
```java
// --- Lines 1-45 ---
/*
 * Copyright (C) 2013-2021 The Project Lombok Authors.
 * 
 * Permission is hereby granted, free of charge, to any person obtaining a copy
 * of this software and associated documentation files (the "Software"), to deal
 * in the Software without restriction, including without limitation the rights
 * to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
 * copies of the Software, and to permit persons to whom the Software is
 * furnished to do so, subject to the following conditions:
 * 
 * The above copyright notice and this permission notice shall be included in
 * all copies or substantial portions of the Software.
 * 
 * THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
 * IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
 * FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
 * AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
 * LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
 * OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
 * THE SOFTWARE.
 */
package lombok.javac.handlers;

import static lombok.core.handlers.HandlerUtil.*;
import static lombok.javac.Javac.*;
import static lombok.javac.JavacTreeMaker.TypeTag.typeTag;
import static lombok.javac.handlers.JavacHandlerUtil.*;

import java.util.ArrayList;

import javax.lang.model.element.Modifier;

import com.sun.tools.javac.code.Flags;
import com.sun.tools.javac.tree.JCTree;
import com.sun.tools.javac.tree.JCTree.JCAnnotation;
import com.sun.tools.javac.tree.JCTree.JCArrayTypeTree;
import com.sun.tools.javac.tree.JCTree.JCBlock;
import com.sun.tools.javac.tree.JCTree.JCClassDecl;
import com.sun.tools.javac.tree.JCTree.JCCompilationUnit;
import com.sun.tools.javac.tree.JCTree.JCExpression;
import com.sun.tools.javac.tree.JCTree.JCFieldAccess;
import com.sun.tools.javac.tree.JCTree.JCIdent;
import com.sun.tools.javac.tree.JCTree.JCIf;
import com.sun.tools.javac.tree.JCTree.JCLiteral;
import com.sun.tools.javac.tree.JCTree.JCMethodDecl;

// --- Lines 179-399 ---
		}
	}
	
	static class BuilderFieldData {
		List<JCAnnotation> annotations;
		JCExpression type;
		Name rawName;
		Name name;
		Name builderFieldName;
		Name nameOfDefaultProvider;
		Name nameOfSetFlag;
		SingularData singularData;
		ObtainVia obtainVia;
		JavacNode obtainViaNode;
		JavacNode originalFieldNode;
		
		java.util.List<JavacNode> createdFields = new ArrayList<JavacNode>();
	}
	
	@Override public void handle(AnnotationValues<Builder> annotation, JCAnnotation ast, JavacNode annotationNode) {
		final String BUILDER_NODE_NOT_SUPPORTED_ERR = "@Builder is only supported on classes, records, constructors, and methods.";
		
		handleFlagUsage(annotationNode, ConfigurationKeys.BUILDER_FLAG_USAGE, "@Builder");
		BuilderJob job = new BuilderJob();
		job.sourceNode = annotationNode;
		job.checkerFramework = getCheckerFrameworkVersion(annotationNode);
		job.isStatic = true;
		
		Builder annInstance = annotation.getInstance();
		job.init(annotation, annInstance, annotationNode);
		java.util.List<Name> typeArgsForToBuilder = null;
		
		boolean generateBuilderMethod;
		if (job.builderMethodName.isEmpty()) {
			generateBuilderMethod = false;
		} else if (!checkName("builderMethodName", job.builderMethodName, annotationNode)) {
			return;
		} else {
			generateBuilderMethod = true;
		}
		
		if (!checkName("buildMethodName", job.buildMethodName, annotationNode)) return;
		
		// Do not delete the Builder annotation yet, we need it for @Jacksonized.
		
		JavacNode parent = annotationNode.up();
		
		job.builderFields = new ArrayList<BuilderFieldData>();
		JCExpression buildMethodReturnType;
		job.typeParams = List.nil();
		List<JCExpression> buildMethodThrownExceptions;
		Name nameOfBuilderMethod;
		
		JavacNode fillParametersFrom = parent.get() instanceof JCMethodDecl ? parent : null;
		boolean addCleaning = false;
		
		ArrayList<JavacNode> nonFinalNonDefaultedFields = null;
		
		if (!isStaticAllowed(upToTypeNode(parent))) {
			annotationNode.addError("@Builder is not supported on non-static nested classes.");
			return;
		}
		
		if (parent.get() instanceof JCClassDecl) {
			if (!isClass(parent) && !isRecord(parent)) {
				annotationNode.addError(BUILDER_NODE_NOT_SUPPORTED_ERR);
				return;
			}
			
			job.parentType = parent;
			JCClassDecl td = (JCClassDecl) parent.get();
			
			ListBuffer<JavacNode> allFields = new ListBuffer<JavacNode>();
			boolean valuePresent = (hasAnnotation(lombok.Value.class, parent) || hasAnnotation("lombok.experimental.Value", parent));
			for (JavacNode fieldNode : HandleConstructor.findAllFields(parent, true)) {
				JCVariableDecl fd = (JCVariableDecl) fieldNode.get();
				JavacNode isDefault = findAnnotation(Builder.Default.class, fieldNode, false);
				boolean isFinal = (fd.mods.flags & Flags.FINAL) != 0 || (valuePresent && !hasAnnotation(NonFinal.class, fieldNode));
				
				BuilderFieldData bfd = new BuilderFieldData();
				bfd.rawName = fd.name;
				bfd.name = removePrefixFromField(fieldNode);
				bfd.builderFieldName = bfd.name;
				bfd.annotations = findCopyableAnnotations(fieldNode);
				bfd.type = fd.vartype;
				bfd.singularData = getSingularData(fieldNode, annInstance.setterPrefix());
				bfd.originalFieldNode = fieldNode;
				
				if (bfd.singularData != null && isDefault != null) {
					isDefault.addError("@Builder.Default and @Singular cannot be mixed.");
					findAnnotation(Builder.Default.class, fieldNode, true);
					isDefault = null;
				}
				
				if (fd.init == null && isDefault != null) {
					isDefault.addWarning("@Builder.Default requires an initializing expression (' = something;').");
					findAnnotation(Builder.Default.class, fieldNode, true);
					isDefault = null;
				}
				
				if (fd.init != null && isDefault == null) {
					if (isFinal) continue;
					if (nonFinalNonDefaultedFields == null) nonFinalNonDefaultedFields = new ArrayList<JavacNode>();
					nonFinalNonDefaultedFields.add(fieldNode);
				}
				
				if (isDefault != null) {
					bfd.nameOfDefaultProvider = parent.toName(DEFAULT_PREFIX + bfd.name);
					bfd.nameOfSetFlag = parent.toName(bfd.name + SET_PREFIX);
					bfd.builderFieldName = parent.toName(bfd.name + VALUE_PREFIX);
					JCMethodDecl md = generateDefaultProvider(bfd.nameOfDefaultProvider, fieldNode, td.typarams);
					recursiveSetGeneratedBy(md, annotationNode);
					if (md != null) injectMethod(parent, md);
				}
				addObtainVia(bfd, fieldNode);
				job.builderFields.add(bfd);
				allFields.append(fieldNode);
			}
			
			if (!isRecord(parent)) {
				// Records ship with a canonical constructor that acts as @AllArgsConstructor - just use that one.
				
				handleConstructor.generateConstructor(parent, AccessLevel.PACKAGE, List.<JCAnnotation>nil(), allFields.toList(), false, null, SkipIfConstructorExists.I_AM_BUILDER, annotationNode);
			}
			
			buildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, td.typarams);
			job.typeParams = job.builderTypeParams = td.typarams;
			buildMethodThrownExceptions = List.nil();
			nameOfBuilderMethod = null;
			job.builderClassName = job.replaceBuilderClassName(td.name);
			if (!checkName("builderClassName", job.builderClassName, annotationNode)) return;
		} else if (fillParametersFrom != null && fillParametersFrom.getName().toString().equals("<init>")) {
			JCMethodDecl jmd = (JCMethodDecl) fillParametersFrom.get();
			if (!jmd.typarams.isEmpty()) {
				annotationNode.addError("@Builder is not supported on constructors with constructor type parameters.");
				return;
			}
			
			job.parentType = parent.up();
			JCClassDecl td = (JCClassDecl) job.parentType.get();
			job.typeParams = job.builderTypeParams = td.typarams;
			buildMethodReturnType = job.createBuilderParentTypeReference();
			buildMethodThrownExceptions = jmd.thrown;
			nameOfBuilderMethod = null;
			job.builderClassName = job.replaceBuilderClassName(td.name);
			if (!checkName("builderClassName", job.builderClassName, annotationNode)) return;
		} else if (fillParametersFrom != null) {
			job.parentType = parent.up();
			JCClassDecl td = (JCClassDecl) job.parentType.get();
			JCMethodDecl jmd = (JCMethodDecl) fillParametersFrom.get();
			job.isStatic = (jmd.mods.flags & Flags.STATIC) != 0;
			
			JCExpression fullReturnType = jmd.restype;
			buildMethodReturnType = fullReturnType;
			job.typeParams = job.builderTypeParams = jmd.typarams;
			buildMethodThrownExceptions = jmd.thrown;
			nameOfBuilderMethod = jmd.name;
			if (buildMethodReturnType instanceof JCTypeApply) {
				buildMethodReturnType = cloneType(job.getTreeMaker(), buildMethodReturnType, annotationNode);
			}
			if (job.builderClassName.indexOf('*') > -1) {
				String replStr = returnTypeToBuilderClassName(annotationNode, td, buildMethodReturnType, job.typeParams);
				if (replStr == null) return; // shuold not happen
				job.builderClassName = job.builderClassName.replace("*", replStr);
			}
			if (job.toBuilder) {
				if (fullReturnType instanceof JCArrayTypeTree) {
					annotationNode.addError(TO_BUILDER_NOT_SUPPORTED);
					return;
				}
				
				Name simpleName;
				String pkg;
				List<JCExpression> tpOnRet = List.nil();
				
				if (fullReturnType instanceof JCTypeApply) {
					tpOnRet = ((JCTypeApply) fullReturnType).arguments;
				}
				
				JCExpression namingType = fullReturnType;
				if (buildMethodReturnType instanceof JCTypeApply) namingType = ((JCTypeApply) buildMethodReturnType).clazz;
				
				if (namingType instanceof JCIdent) {
					simpleName = ((JCIdent) namingType).name;
					pkg = null;
				} else if (namingType instanceof JCFieldAccess) {
					JCFieldAccess jcfa = (JCFieldAccess) namingType;
					simpleName = jcfa.name;
					pkg = unpack(jcfa.selected);
					if (pkg.startsWith("ERR:")) {
						String err = pkg.substring(4, pkg.indexOf("__ERR__"));
						annotationNode.addError(err);
						return;
					}
				} else {
					annotationNode.addError("Expected a (parameterized) type here instead of a " + namingType.getClass().getName());
					return;
				}
				
				if (pkg != null && !parent.getPackageDeclaration().equals(pkg)) {
					annotationNode.addError(TO_BUILDER_NOT_SUPPORTED);
					return;
				}
				
				if (!job.parentType.getName().contentEquals(simpleName)) {
					annotationNode.addError(TO_BUILDER_NOT_SUPPORTED);
					return;
				}
				
				List<JCTypeParameter> tpOnMethod = jmd.typarams;
				List<JCTypeParameter> tpOnType = ((JCClassDecl) job.parentType.get()).typarams;
				typeArgsForToBuilder = new ArrayList<Name>();
				
				for (JCTypeParameter tp : tpOnMethod) {
					int pos = -1;
					int idx = -1;
					for (JCExpression tOnRet : tpOnRet) {
						idx++;
						if (!(tOnRet instanceof JCIdent)) continue;
						if (((JCIdent) tOnRet).name != tp.name) continue;
						pos = idx;

// --- Lines 697-927 ---
	private JCMethodDecl generateCleanMethod(BuilderJob job) {
		JavacTreeMaker maker = job.getTreeMaker();
		ListBuffer<JCStatement> statements = new ListBuffer<JCStatement>();
		
		for (BuilderFieldData bfd : job.builderFields) {
			if (bfd.singularData != null && bfd.singularData.getSingularizer() != null) {
				bfd.singularData.getSingularizer().appendCleaningCode(bfd.singularData, job.builderType, job.sourceNode, statements);
			}
		}
		
		statements.append(maker.Exec(maker.Assign(maker.Select(maker.Ident(job.toName("this")), job.toName(CLEAN_FIELD_NAME)), maker.Literal(CTC_BOOLEAN, 0))));
		JCBlock body = maker.Block(0, statements.toList());
		JCMethodDecl method = maker.MethodDef(maker.Modifiers(toJavacModifier(AccessLevel.PRIVATE)), job.toName(CLEAN_METHOD_NAME), maker.Type(Javac.createVoidType(job.builderType.getSymbolTable(), CTC_VOID)), List.<JCTypeParameter>nil(), List.<JCVariableDecl>nil(), List.<JCExpression>nil(), body, null);
		recursiveSetGeneratedBy(method, job.sourceNode);
		return method;
	}
	
	static JCVariableDecl generateReceiver(BuilderJob job) {
		if (!job.checkerFramework.generateCalledMethods()) return null;
		
		ArrayList<String> mandatories = new ArrayList<String>();
		for (BuilderFieldData bfd : job.builderFields) {
			if (bfd.singularData == null && bfd.nameOfSetFlag == null) mandatories.add(bfd.name.toString());
		}
		
		JCExpression arg;
		JavacTreeMaker maker = job.getTreeMaker();
		if (mandatories.size() == 0) return null;
		if (mandatories.size() == 1) arg = maker.Literal(mandatories.get(0));
		else {
			List<JCExpression> elems = List.nil();
			for (int i = mandatories.size() - 1; i >= 0; i--) elems = elems.prepend(maker.Literal(mandatories.get(i)));
			arg = maker.NewArray(null, List.<JCExpression>nil(), elems);
		}
		JCAnnotation recvAnno = maker.Annotation(genTypeRef(job.builderType, CheckerFrameworkVersion.NAME__CALLED), List.of(arg));
		JCClassDecl builderTypeNode = (JCClassDecl) job.builderType.get();
		JCVariableDecl recv = maker.VarDef(maker.Modifiers(Flags.PARAMETER, List.<JCAnnotation>nil()), job.toName("this"), namePlusTypeParamsToTypeReference(maker, job.builderType, builderTypeNode.typarams, List.<JCAnnotation>of(recvAnno)), null);
		return recv;
	}
	
	private JCMethodDecl generateBuildMethod(BuilderJob job, Name staticName, JCExpression returnType, List<JCExpression> thrownExceptions, boolean addCleaning) {
		JavacTreeMaker maker = job.getTreeMaker();
		
		JCExpression call;
		ListBuffer<JCStatement> statements = new ListBuffer<JCStatement>();
		
		if (addCleaning) {
			JCExpression notClean = maker.Unary(CTC_NOT, maker.Select(maker.Ident(job.toName("this")), job.toName(CLEAN_FIELD_NAME)));
			JCStatement invokeClean = maker.Exec(maker.Apply(List.<JCExpression>nil(), maker.Ident(job.toName(CLEAN_METHOD_NAME)), List.<JCExpression>nil()));
			JCIf ifUnclean = maker.If(notClean, invokeClean, null);
			statements.append(ifUnclean);
		}
		
		for (BuilderFieldData bfd : job.builderFields) {
			if (bfd.singularData != null && bfd.singularData.getSingularizer() != null) {
				bfd.singularData.getSingularizer().appendBuildCode(bfd.singularData, job.builderType, job.sourceNode, statements, bfd.builderFieldName, "this");
			}
		}
		
		ListBuffer<JCExpression> args = new ListBuffer<JCExpression>();
		Name thisName = job.toName("this");
		for (BuilderFieldData bfd : job.builderFields) {
			if (bfd.nameOfSetFlag != null) {
				statements.append(maker.VarDef(maker.Modifiers(0L), bfd.builderFieldName, cloneType(maker, bfd.type, job.sourceNode), maker.Select(maker.Ident(thisName), bfd.builderFieldName)));
				statements.append(maker.If(maker.Unary(CTC_NOT, maker.Select(maker.Ident(thisName), bfd.nameOfSetFlag)), maker.Exec(maker.Assign(maker.Ident(bfd.builderFieldName), maker.Apply(typeParameterNames(maker, ((JCClassDecl) job.parentType.get()).typarams), maker.Select(maker.Ident(((JCClassDecl) job.parentType.get()).name), bfd.nameOfDefaultProvider), List.<JCExpression>nil()))), null));
			}
			if (bfd.nameOfSetFlag != null || (bfd.singularData != null && bfd.singularData.getSingularizer().shadowedDuringBuild())) {
				args.append(maker.Ident(bfd.builderFieldName));
			} else {
				args.append(maker.Select(maker.Ident(thisName), bfd.builderFieldName));
			}
		}
		
		if (addCleaning) {
			statements.append(maker.Exec(maker.Assign(maker.Select(maker.Ident(job.toName("this")), job.toName(CLEAN_FIELD_NAME)), maker.Literal(CTC_BOOLEAN, 1))));
		}
		
		if (staticName == null) {
			call = maker.NewClass(null, List.<JCExpression>nil(), returnType, args.toList(), null);
			statements.append(maker.Return(call));
		} else {
			ListBuffer<JCExpression> typeParams = new ListBuffer<JCExpression>();
			for (JCTypeParameter tp : ((JCClassDecl) job.builderType.get()).typarams) {
				typeParams.append(maker.Ident(tp.name));
			}
			JCExpression callee = maker.Ident(((JCClassDecl) job.parentType.get()).name);
			if (!job.isStatic) callee = maker.Select(callee, job.toName("this"));
			JCExpression fn = maker.Select(callee, staticName);
			call = maker.Apply(typeParams.toList(), fn, args.toList());
			if (returnType instanceof JCPrimitiveTypeTree && CTC_VOID.equals(typeTag(returnType))) {
				statements.append(maker.Exec(call));
			} else {
				statements.append(maker.Return(call));
			}
		}
		
		JCBlock body = maker.Block(0, statements.toList());
		
		List<JCAnnotation> annsOnMethod = job.checkerFramework.generateSideEffectFree() ? List.of(maker.Annotation(genTypeRef(job.builderType, CheckerFrameworkVersion.NAME__SIDE_EFFECT_FREE), List.<JCExpression>nil())) : List.<JCAnnotation>nil();
		JCVariableDecl recv = generateReceiver(job);
		JCMethodDecl methodDef;
		if (recv != null && maker.hasMethodDefWithRecvParam()) {
			methodDef = maker.MethodDefWithRecvParam(maker.Modifiers(toJavacModifier(job.accessInners), annsOnMethod), job.toName(job.buildMethodName), returnType, List.<JCTypeParameter>nil(), recv, List.<JCVariableDecl>nil(), thrownExceptions, body, null);
		} else {
			methodDef = maker.MethodDef(maker.Modifiers(toJavacModifier(job.accessInners), annsOnMethod), job.toName(job.buildMethodName), returnType, List.<JCTypeParameter>nil(), List.<JCVariableDecl>nil(), thrownExceptions, body, null);
		}
		if (staticName == null) createRelevantNonNullAnnotation(job.builderType, methodDef);
		return methodDef;
	}
	
	public static JCMethodDecl generateDefaultProvider(Name methodName, JavacNode fieldNode, List<JCTypeParameter> params) {
		JavacTreeMaker maker = fieldNode.getTreeMaker();
		JCVariableDecl field = (JCVariableDecl) fieldNode.get();
		
		JCStatement statement = maker.Return(field.init);
		field.init = null;
		
		JCBlock body = maker.Block(0, List.<JCStatement>of(statement));
		int modifiers = Flags.PRIVATE | Flags.STATIC;
		return maker.MethodDef(maker.Modifiers(modifiers), methodName, cloneType(maker, field.vartype, fieldNode), copyTypeParams(fieldNode, params), List.<JCVariableDecl>nil(), List.<JCExpression>nil(), body, null);
	}
	
	public JCMethodDecl generateBuilderMethod(BuilderJob job) {
		//String builderClassName, JavacNode source, JavacNode type, List<JCTypeParameter> typeParams, AccessLevel access) {
		//builderClassName, annotationNode, tdParent, typeParams, accessForOuters);
		
		JavacTreeMaker maker = job.getTreeMaker();
		
		JCExpression call;
		if (job.isStatic) {
			call = maker.NewClass(null, List.<JCExpression>nil(), namePlusTypeParamsToTypeReference(maker, job.parentType, job.toName(job.builderClassName), false, job.typeParams), List.<JCExpression>nil(), null);
		} else {
			call = maker.NewClass(null, List.<JCExpression>nil(), namePlusTypeParamsToTypeReference(maker, null, job.toName(job.builderClassName), false, job.typeParams), List.<JCExpression>nil(), null);
			((JCNewClass) call).encl = maker.Ident(job.toName("this"));
			
		}
		JCStatement statement = maker.Return(call);
		
		JCBlock body = maker.Block(0, List.<JCStatement>of(statement));
		int modifiers = toJavacModifier(job.accessOuters);
		if (job.isStatic) modifiers |= Flags.STATIC;
		List<JCAnnotation> annsOnMethod = List.nil();
		if (job.checkerFramework.generateSideEffectFree()) annsOnMethod = List.of(maker.Annotation(genTypeRef(job.parentType, CheckerFrameworkVersion.NAME__SIDE_EFFECT_FREE), List.<JCExpression>nil()));
		List<JCAnnotation> annsOnParamType = List.nil();
		if (job.checkerFramework.generateUnique()) annsOnParamType = List.of(maker.Annotation(genTypeRef(job.parentType, CheckerFrameworkVersion.NAME__UNIQUE), List.<JCExpression>nil()));
		
		JCExpression returnType = namePlusTypeParamsToTypeReference(maker, job.parentType, job.getBuilderClassName(), !job.isStatic, job.builderTypeParams, annsOnParamType);
		JCMethodDecl methodDef = maker.MethodDef(maker.Modifiers(modifiers, annsOnMethod), job.toName(job.builderMethodName), returnType, job.copyTypeParams(), List.<JCVariableDecl>nil(), List.<JCExpression>nil(), body, null);
		createRelevantNonNullAnnotation(job.parentType, methodDef);
		return methodDef;
	}
	
	public void generateBuilderFields(BuilderJob job) {
		int len = job.builderFields.size();
		java.util.List<JavacNode> existing = new ArrayList<JavacNode>();
		for (JavacNode child : job.builderType.down()) {
			if (child.getKind() == Kind.FIELD) existing.add(child);
		}
		
		java.util.List<JCVariableDecl> generated = new ArrayList<JCVariableDecl>();
		
		for (int i = len - 1; i >= 0; i--) {
			BuilderFieldData bfd = job.builderFields.get(i);
			if (bfd.singularData != null && bfd.singularData.getSingularizer() != null) {
				java.util.List<JavacNode> generateSingularFields = bfd.singularData.getSingularizer().generateFields(bfd.singularData, job.builderType, job.sourceNode);
				for (JavacNode field : generateSingularFields) {
					generated.add((JCVariableDecl) field.get());
				}
				bfd.createdFields.addAll(generateSingularFields);
			} else {
				JavacNode field = null, setFlag = null;
				for (JavacNode exists : existing) {
					Name n = ((JCVariableDecl) exists.get()).name;
					if (n.equals(bfd.builderFieldName)) field = exists;
					if (n.equals(bfd.nameOfSetFlag)) setFlag = exists;
				}
				JavacTreeMaker maker = job.getTreeMaker();
				if (field == null) {
					JCModifiers mods = maker.Modifiers(Flags.PRIVATE);
					JCVariableDecl newField = maker.VarDef(mods, bfd.builderFieldName, cloneType(maker, bfd.type, job.sourceNode), null);
					field = injectFieldAndMarkGenerated(job.builderType, newField);
					generated.add(newField);
				}
				if (setFlag == null && bfd.nameOfSetFlag != null) {
					JCModifiers mods = maker.Modifiers(Flags.PRIVATE);
					JCVariableDecl newField = maker.VarDef(mods, bfd.nameOfSetFlag, maker.TypeIdent(CTC_BOOLEAN), null);
					injectFieldAndMarkGenerated(job.builderType, newField);
					generated.add(newField);
				}
				bfd.createdFields.add(field);
			}
		}
		for (JCVariableDecl gen : generated) recursiveSetGeneratedBy(gen, job.sourceNode);
	}
	
	public void makePrefixedSetterMethodsForBuilder(BuilderJob job, BuilderFieldData bfd, String prefix) {
		boolean deprecate = isFieldDeprecated(bfd.originalFieldNode);
		if (bfd.singularData == null || bfd.singularData.getSingularizer() == null) {
			makePrefixedSetterMethodForBuilder(job, bfd, deprecate, prefix);
		} else {
			bfd.singularData.getSingularizer().generateMethods(job, bfd.singularData, deprecate);
		}
	}
	
	private void makePrefixedSetterMethodForBuilder(BuilderJob job, BuilderFieldData bfd, boolean deprecate, String prefix) {
		JavacNode fieldNode = bfd.createdFields.get(0);
		String setterPrefix = !prefix.isEmpty() ? prefix : job.oldFluent ? "" : "set";
		String setterName = HandlerUtil.buildAccessorName(job.sourceNode, setterPrefix, bfd.name.toString());
		Name setterName_ = job.builderType.toName(setterName);
		
		for (JavacNode child : job.builderType.down()) {
			if (child.getKind() != Kind.METHOD) continue;
			JCMethodDecl methodDecl = (JCMethodDecl) child.get();
			Name existingName = methodDecl.name;
			if (existingName.equals(setterName_) && !isTolerate(fieldNode, methodDecl)) return;
		}
		
		JavacTreeMaker maker = fieldNode.getTreeMaker();
		
		List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);
		JCMethodDecl newMethod = null;
		if (job.checkerFramework.generateCalledMethods() && maker.hasMethodDefWithRecvParam()) {
			JCAnnotation ncAnno = maker.Annotation(genTypeRef(job.sourceNode, CheckerFrameworkVersion.NAME__NOT_CALLED), List.<JCExpression>of(maker.Literal(setterName.toString())));
			JCClassDecl builderTypeNode = (JCClassDecl) job.builderType.get();
			JCExpression selfType = namePlusTypeParamsToTypeReference(maker, job.builderType, builderTypeNode.typarams, List.<JCAnnotation>of(ncAnno));
			JCVariableDecl recv = maker.VarDef(maker.Modifiers(Flags.PARAMETER, List.<JCAnnotation>nil()), job.builderType.toName("this"), selfType, null);
			newMethod = HandleSetter.createSetterWithRecv(toJavacModifier(job.accessInners), deprecate, fieldNode, maker, setterName, bfd.name, bfd.nameOfSetFlag, job.oldChain, job.sourceNode, methodAnns, bfd.annotations, recv);
		}
		if (newMethod == null) newMethod = HandleSetter.createSetter(toJavacModifier(job.accessInners), deprecate, fieldNode, maker, setterName, bfd.name, bfd.nameOfSetFlag, job.oldChain, job.sourceNode, methodAnns, bfd.annotations);
		recursiveSetGeneratedBy(newMethod, job.sourceNode);
		if (job.sourceNode.up().getKind() == Kind.METHOD) {
```

### File: `src/core/lombok/javac/handlers/HandleSuperBuilder.java` (localized lines: [211, 208, 209, 210])
Localized line anchors:
- Line 208: `bfd.nameOfDefaultProvider = parent.toName(DEFAULT_PREFIX + bfd.name);`
- Line 209: `bfd.nameOfSetFlag = parent.toName(bfd.name + SET_PREFIX);`
- Line 210: `bfd.builderFieldName = parent.toName(bfd.name + VALUE_PREFIX);`
- Line 211: `JCMethodDecl md = HandleBuilder.generateDefaultProvider(bfd.nameOfDefaultProvider, fieldNode, td.typarams);`
```java
// --- Lines 1-45 ---
/*
 * Copyright (C) 2013-2021 The Project Lombok Authors.
 *
 * Permission is hereby granted, free of charge, to any person obtaining a copy
 * of this software and associated documentation files (the "Software"), to deal
 * in the Software without restriction, including without limitation the rights
 * to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
 * copies of the Software, and to permit persons to whom the Software is
 * furnished to do so, subject to the following conditions:
 *
 * The above copyright notice and this permission notice shall be included in
 * all copies or substantial portions of the Software.
 *
 * THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
 * IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
 * FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
 * AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
 * LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
 * OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
 * THE SOFTWARE.
 */
package lombok.javac.handlers;

import static lombok.javac.handlers.HandleBuilder.*;
import static lombok.core.handlers.HandlerUtil.*;
import static lombok.javac.Javac.*;
import static lombok.javac.handlers.JavacHandlerUtil.*;

import java.util.ArrayList;
import java.util.Collections;
import java.util.HashSet;

import javax.lang.model.element.Modifier;

import com.sun.tools.javac.code.BoundKind;
import com.sun.tools.javac.code.Flags;
import com.sun.tools.javac.tree.JCTree;
import com.sun.tools.javac.tree.JCTree.JCAnnotation;
import com.sun.tools.javac.tree.JCTree.JCAssign;
import com.sun.tools.javac.tree.JCTree.JCBlock;
import com.sun.tools.javac.tree.JCTree.JCClassDecl;
import com.sun.tools.javac.tree.JCTree.JCExpression;
import com.sun.tools.javac.tree.JCTree.JCExpressionStatement;
import com.sun.tools.javac.tree.JCTree.JCFieldAccess;
import com.sun.tools.javac.tree.JCTree.JCIdent;

// --- Lines 98-321 ---
		String builderAbstractClassName;
		JavacNode builderImplType;
		String builderImplClassName;
		List<JCTypeParameter> builderTypeParams_;
		
		void init(AnnotationValues<SuperBuilder> annValues, SuperBuilder ann, JavacNode node) {
			accessOuters = accessInners = AccessLevel.PUBLIC;
			oldFluent = true;
			oldChain = true;
			
			builderMethodName = ann.builderMethodName();
			buildMethodName = ann.buildMethodName();
			toBuilder = ann.toBuilder();
			
			if (builderMethodName == null) builderMethodName = "builder";
			if (buildMethodName == null) buildMethodName = "build";
			builderClassName = getBuilderClassNameTemplate(node, null);
		}
		
		void setBuilderToImpl() {
			builderType = builderImplType;
			builderClassName = builderImplClassName;
			builderTypeParams = typeParams;
		}
		
		void setBuilderToAbstract() {
			builderType = builderAbstractType;
			builderClassName = builderAbstractClassName;
			builderTypeParams = builderTypeParams_;
		}
	}
	
	@Override
	public void handle(AnnotationValues<SuperBuilder> annotation, JCAnnotation ast, JavacNode annotationNode) {
		handleExperimentalFlagUsage(annotationNode, ConfigurationKeys.SUPERBUILDER_FLAG_USAGE, "@SuperBuilder");
		SuperBuilderJob job = new SuperBuilderJob();
		job.sourceNode = annotationNode;
		job.checkerFramework = getCheckerFrameworkVersion(annotationNode);
		job.isStatic = true;
		
		SuperBuilder annInstance = annotation.getInstance();
		
		job.init(annotation, annInstance, annotationNode);
		
		boolean generateBuilderMethod;
		if (job.builderMethodName.isEmpty()) {
			generateBuilderMethod = false;
		} else if (!checkName("builderMethodName", job.builderMethodName, annotationNode)) {
			return;
		} else {
			generateBuilderMethod = true;
		}
		if (!checkName("buildMethodName", job.buildMethodName, annotationNode)) return;
		
		// Do not delete the SuperBuilder annotation here, we need it for @Jacksonized.
		
		JavacNode parent = annotationNode.up();
		
		job.builderFields = new ArrayList<BuilderFieldData>();
		job.typeParams = List.nil();
		List<JCExpression> buildMethodThrownExceptions = List.nil();
		List<JCExpression> superclassTypeParams = List.nil();
		boolean addCleaning = false;
		
		if (!isClass(parent)) {
			annotationNode.addError("@SuperBuilder is only supported on classes.");
			return;
		}
		if (!isStaticAllowed(parent)) {
			annotationNode.addError("@SuperBuilder is not supported on non-static nested classes.");
			return;
		}
		
		job.parentType = parent;
		JCClassDecl td = (JCClassDecl) parent.get();
		
		// Gather all fields of the class that should be set by the builder.
		ArrayList<JavacNode> nonFinalNonDefaultedFields = null;
		
		boolean valuePresent = (hasAnnotation(lombok.Value.class, parent) || hasAnnotation("lombok.experimental.Value", parent));
		for (JavacNode fieldNode : HandleConstructor.findAllFields(parent, true)) {
			JCVariableDecl fd = (JCVariableDecl) fieldNode.get();
			JavacNode isDefault = findAnnotation(Builder.Default.class, fieldNode, true);
			boolean isFinal = (fd.mods.flags & Flags.FINAL) != 0 || (valuePresent && !hasAnnotation(NonFinal.class, fieldNode));
			BuilderFieldData bfd = new BuilderFieldData();
			bfd.rawName = fd.name;
			bfd.name = removePrefixFromField(fieldNode);
			bfd.builderFieldName = bfd.name;
			bfd.annotations = findCopyableAnnotations(fieldNode);
			bfd.type = fd.vartype;
			bfd.singularData = getSingularData(fieldNode, annInstance.setterPrefix());
			bfd.originalFieldNode = fieldNode;
			
			if (bfd.singularData != null && isDefault != null) {
				isDefault.addError("@Builder.Default and @Singular cannot be mixed.");
				isDefault = null;
			}
			
			if (fd.init == null && isDefault != null) {
				isDefault.addWarning("@Builder.Default requires an initializing expression (' = something;').");
				isDefault = null;
			}
			
			if (fd.init != null && isDefault == null) {
				if (isFinal) continue;
				if (nonFinalNonDefaultedFields == null) nonFinalNonDefaultedFields = new ArrayList<JavacNode>();
				nonFinalNonDefaultedFields.add(fieldNode);
			}
			
			if (isDefault != null) {
				bfd.nameOfDefaultProvider = parent.toName(DEFAULT_PREFIX + bfd.name);
				bfd.nameOfSetFlag = parent.toName(bfd.name + SET_PREFIX);
				bfd.builderFieldName = parent.toName(bfd.name + VALUE_PREFIX);
				JCMethodDecl md = HandleBuilder.generateDefaultProvider(bfd.nameOfDefaultProvider, fieldNode, td.typarams);
				recursiveSetGeneratedBy(md, annotationNode);
				if (md != null) injectMethod(parent, md);
			}
			addObtainVia(bfd, fieldNode);
			job.builderFields.add(bfd);
		}
		
		job.typeParams = job.builderTypeParams = td.typarams;
		job.builderClassName = job.replaceBuilderClassName(td.name);
		if (!checkName("builderClassName", job.builderClassName, annotationNode)) return;
		
		// <C, B> are the generics for our builder.
		String classGenericName = "C";
		String builderGenericName = "B";
		// We have to make sure that the generics' names do not collide with any generics on the annotated class,
		// the classname itself, or any member type name of the annotated class.
		// For instance, if there are generics <B, B2, C> on the annotated class, use "C2" and "B3" for our builder.
		java.util.HashSet<String> usedNames = gatherUsedTypeNames(job.typeParams, td);
		classGenericName = generateNonclashingNameFor(classGenericName, usedNames);
		builderGenericName = generateNonclashingNameFor(builderGenericName, usedNames);
		
		JavacTreeMaker maker = annotationNode.getTreeMaker();
		
		{
			JCExpression annotatedClass = namePlusTypeParamsToTypeReference(maker, parent, job.typeParams);
			JCTypeParameter c = maker.TypeParameter(parent.toName(classGenericName), List.<JCExpression>of(annotatedClass));
			ListBuffer<JCExpression> typeParamsForBuilder = getTypeParamExpressions(job.typeParams, maker, job.sourceNode);
			typeParamsForBuilder.append(maker.Ident(parent.toName(classGenericName)));
			typeParamsForBuilder.append(maker.Ident(parent.toName(builderGenericName)));
			JCTypeApply typeApply = maker.TypeApply(namePlusTypeParamsToTypeReference(maker, parent, job.getBuilderClassName(), false, List.<JCTypeParameter>nil()), typeParamsForBuilder.toList());
			JCTypeParameter d = maker.TypeParameter(parent.toName(builderGenericName), List.<JCExpression>of(typeApply));
			if (job.typeParams == null || job.typeParams.isEmpty()) {
				job.builderTypeParams_ = List.of(c, d);
			} else {
				job.builderTypeParams_ = job.typeParams.append(c).append(d);
			}
		}
		
		JCTree extendsClause = Javac.getExtendsClause(td);
		JCExpression superclassBuilderClass = null;
		if (extendsClause instanceof JCTypeApply) {
			// Remember the type arguments, because we need them for the extends clause of our abstract builder class.
			superclassTypeParams = ((JCTypeApply) extendsClause).getTypeArguments();
			// A class name with a generics type, e.g., "Superclass<A>".
			extendsClause = ((JCTypeApply) extendsClause).getType();
		}
		if (extendsClause instanceof JCFieldAccess) {
			Name superclassName = ((JCFieldAccess) extendsClause).getIdentifier();
			String builderClassNameTemplate = BuilderJob.getBuilderClassNameTemplate(annotationNode, null);
			String superclassBuilderClassName = job.replaceBuilderClassName(superclassName.toString(), builderClassNameTemplate);
			superclassBuilderClass = parent.getTreeMaker().Select((JCFieldAccess) extendsClause, parent.toName(superclassBuilderClassName));
		} else if (extendsClause != null) {
			String builderClassNameTemplate = BuilderJob.getBuilderClassNameTemplate(annotationNode, null);
			String superclassBuilderClassName = job.replaceBuilderClassName(extendsClause.toString(), builderClassNameTemplate);
			superclassBuilderClass = chainDots(parent, extendsClause.toString(), superclassBuilderClassName);
		}
		
		// Check validity of @ObtainVia fields, and add check if adding cleaning for @Singular is necessary.
		for (BuilderFieldData bfd : job.builderFields) {
			if (bfd.singularData != null && bfd.singularData.getSingularizer() != null) {
				if (bfd.singularData.getSingularizer().requiresCleaning()) {
					addCleaning = true;
					break;
				}
			}
			if (bfd.obtainVia != null) {
				if (bfd.obtainVia.field().isEmpty() == bfd.obtainVia.method().isEmpty()) {
					bfd.obtainViaNode.addError("The syntax is either @ObtainVia(field = \"fieldName\") or @ObtainVia(method = \"methodName\").");
					return;
				}
				if (bfd.obtainVia.method().isEmpty() && bfd.obtainVia.isStatic()) {
					bfd.obtainViaNode.addError("@ObtainVia(isStatic = true) is not valid unless 'method' has been set.");
					return;
				}
			}
		}
		
		job.builderAbstractClassName = job.builderClassName = job.replaceBuilderClassName(td.name);
		job.builderImplClassName = job.builderAbstractClassName + "Impl";
		
		// Create the abstract builder class.
		job.builderAbstractType = findInnerClass(parent, job.builderClassName);
		if (job.builderAbstractType == null) {
			job.builderAbstractType = generateBuilderAbstractClass(job, superclassBuilderClass, superclassTypeParams, classGenericName, builderGenericName);
			recursiveSetGeneratedBy(job.builderAbstractType.get(), annotationNode);
		} else {
			JCClassDecl builderTypeDeclaration = (JCClassDecl) job.builderAbstractType.get();
			if (!builderTypeDeclaration.getModifiers().getFlags().contains(Modifier.STATIC)
				|| !builderTypeDeclaration.getModifiers().getFlags().contains(Modifier.ABSTRACT)) {
				
				annotationNode.addError("Existing Builder must be an abstract static inner class.");
				return;
			}
			sanityCheckForMethodGeneratingAnnotationsOnBuilderClass(job.builderAbstractType, annotationNode);
			// Generate errors for @Singular BFDs that have one already defined node.
			for (BuilderFieldData bfd : job.builderFields) {
				SingularData sd = bfd.singularData;
				if (sd == null) continue;
				JavacSingularizer singularizer = sd.getSingularizer();
				if (singularizer == null) continue;
				if (singularizer.checkForAlreadyExistingNodesAndGenerateError(job.builderAbstractType, sd)) {
					bfd.singularData = null;
				}
			}
		}
		
		// Generate the fields in the abstract builder class that hold the values for the instance.
		job.setBuilderToAbstract();
		generateBuilderFields(job.builderType, job.builderFields, annotationNode);
		if (addCleaning) {
```

Generate minimal, compilable, style-compliant search/replace edits fixing the bug across ALL genuinely affected localized files and methods (preserving null handling and precision).
```
</details>

<details>
<summary><b>Attempt 1: Raw LLM Response</b></summary>

```text
{
  "edits": [
    {
      "file": "src/core/lombok/javac/handlers/HandleBuilder.java",
      "search": "return maker.MethodDef(maker.Modifiers(modifiers), methodName, cloneType(maker, field.vartype, fieldNode), copyTypeParams(fieldNode, params), List.<JCVariableDecl>nil(), List.<JCExpression>nil(), body, null);",
      "replace": "return maker.MethodDef(maker.Modifiers(modifiers), methodName, cloneType(maker, field.vartype, fieldNode), List.<JCTypeParameter>nil(), List.<JCVariableDecl>nil(), List.<JCExpression>nil(), body, null);"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 1: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index d8fdfb1..4552268 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -813,7 +813,7 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 		
 		JCBlock body = maker.Block(0, List.<JCStatement>of(statement));
 		int modifiers = Flags.PRIVATE | Flags.STATIC;
-		return maker.MethodDef(maker.Modifiers(modifiers), methodName, cloneType(maker, field.vartype, fieldNode), copyTypeParams(fieldNode, params), List.<JCVariableDecl>nil(), List.<JCExpression>nil(), body, null);
+		return maker.MethodDef(maker.Modifiers(modifiers), methodName, cloneType(maker, field.vartype, fieldNode), List.<JCTypeParameter>nil(), List.<JCVariableDecl>nil(), List.<JCExpression>nil(), body, null);
 	}
 	
 	public JCMethodDecl generateBuilderMethod(BuilderJob job) {
```
</details>

### Repair Attempt 2 (`partial_search_match`)
- **Warnings:** Search block not matched in src/core/lombok/javac/handlers/HandleSuperBuilder.java
<details>
<summary><b>Attempt 2: User Prompt</b></summary>

```text
Your previous patch failed Stage-3 SWE-bench verification tests.
Previous patch that was evaluated:
```diff
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index d8fdfb1..4552268 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -813,7 +813,7 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 		
 		JCBlock body = maker.Block(0, List.<JCStatement>of(statement));
 		int modifiers = Flags.PRIVATE | Flags.STATIC;
-		return maker.MethodDef(maker.Modifiers(modifiers), methodName, cloneType(maker, field.vartype, fieldNode), copyTypeParams(fieldNode, params), List.<JCVariableDecl>nil(), List.<JCExpression>nil(), body, null);
+		return maker.MethodDef(maker.Modifiers(modifiers), methodName, cloneType(maker, field.vartype, fieldNode), List.<JCTypeParameter>nil(), List.<JCVariableDecl>nil(), List.<JCExpression>nil(), body, null);
 	}
 	
 	public JCMethodDecl generateBuilderMethod(BuilderJob job) {
```
Verification feedback (sanitized):
```text
Stage-3 SWE-bench Verification Failed:
- Patch applied cleanly: Yes
- FAIL_TO_PASS: 0/2 passed
- PASS_TO_PASS: 299/302 passed
- Summary: Failed 2/2 FAIL_TO_PASS test(s)
- Failing FAIL_TO_PASS entries: javac-BuilderDefaultsTargetTyping.java(lombok.transform.TestWithDelombok), javac-SuperBuilderWithDefaultsAndTargetTyping.java(lombok.transform.TestWithDelombok)
- Failing PASS_TO_PASS entries: javac-BuilderDefaultsGenerics.java(lombok.transform.TestWithDelombok), javac-ConstructorsWithBuilderDefaults2.java(lombok.transform.TestWithDelombok), javac-SuperBuilderWithDefaults.java(lombok.transform.TestWithDelombok)
- Sanitized failure diagnostics:
      [junit] [BuilderDefaultsTargetTyping.java] Unexpected message: 4 ERROR incompatible types: inference variable T has incompatible bounds
      [junit] [SuperBuilderWithDefaultsAndTargetTyping.java] Unexpected message: 5 ERROR incompatible types: inference variable T has incompatible bounds
      [junit] 4 ERROR incompatible types: inference variable T has incompatible bounds
      [junit] 5 ERROR incompatible types: inference variable T has incompatible bounds
      [junit] 10 ERROR incompatible types: inference variable T has incompatible bounds
```
Carefully re-read the Issue Description and diagnose why your previous patch failed these tests.
Keep any edits from your previous patch that are still required, add/revise edits for the remaining issue, and return a COMPLETE updated JSON `edits` list whose `search` blocks match verbatim against the ORIGINAL unpatched `base_commit` file contents (NOT against your previous patch).
```
</details>

<details>
<summary><b>Attempt 2: Raw LLM Response</b></summary>

```text
{
  "edits": [
    {
      "file": "src/core/lombok/javac/handlers/HandleBuilder.java",
      "search": "return maker.MethodDef(maker.Modifiers(modifiers), methodName, cloneType(maker, field.vartype, fieldNode), copyTypeParams(fieldNode, params), List.<JCVariableDecl>nil(), List.<JCExpression>nil(), body, null);",
      "replace": "return maker.MethodDef(maker.Modifiers(modifiers), methodName, cloneType(maker, field.vartype, fieldNode), List.<JCTypeParameter>nil(), List.<JCVariableDecl>nil(), List.<JCExpression>nil(), body, null);"
    },
    {
      "file": "src/core/lombok/javac/handlers/HandleBuilder.java",
      "search": "statements.append(maker.If(maker.Unary(CTC_NOT, maker.Select(maker.Ident(thisName), bfd.nameOfSetFlag)), maker.Exec(maker.Assign(maker.Ident(bfd.builderFieldName), maker.Apply(typeParameterNames(maker, ((JCClassDecl) job.parentType.get()).typarams), maker.Select(maker.Ident(((JCClassDecl) job.parentType.get()).name), bfd.nameOfDefaultProvider), List.<JCExpression>nil()))), null));",
      "replace": "statements.append(maker.If(maker.Unary(CTC_NOT, maker.Select(maker.Ident(thisName), bfd.nameOfSetFlag)), maker.Exec(maker.Assign(maker.Ident(bfd.builderFieldName), maker.Apply(List.<JCExpression>nil(), maker.Select(maker.Ident(((JCClassDecl) job.parentType.get()).name), bfd.nameOfDefaultProvider), List.<JCExpression>nil()))), null));"
    },
    {
      "file": "src/core/lombok/javac/handlers/HandleSuperBuilder.java",
      "search": "maker.Apply(typeParameterNames(maker, ((JCClassDecl) job.parentType.get()).typarams), maker.Select(maker.Ident(((JCClassDecl) job.parentType.get()).name), bfd.nameOfDefaultProvider), List.<JCExpression>nil())",
      "replace": "maker.Apply(List.<JCExpression>nil(), maker.Select(maker.Ident(((JCClassDecl) job.parentType.get()).name), bfd.nameOfDefaultProvider), List.<JCExpression>nil())"
    }
  ]
}
```
</details>

### Repair Attempt 3 (`compile_passed`)
<details>
<summary><b>Attempt 3: User Prompt</b></summary>

```text
One or more of your `search` blocks did not match verbatim. Unmatched edit warnings: Search block not matched in src/core/lombok/javac/handlers/HandleSuperBuilder.java. Every `search` block MUST match verbatim against the ORIGINAL unpatched `base_commit` file contents provided above (NOT against your previous patches). Return a complete updated JSON `edits` list.
```
</details>

<details>
<summary><b>Attempt 3: Raw LLM Response</b></summary>

```text
{
  "edits": [
    {
      "file": "src/core/lombok/javac/handlers/HandleBuilder.java",
      "search": "return maker.MethodDef(maker.Modifiers(modifiers), methodName, cloneType(maker, field.vartype, fieldNode), copyTypeParams(fieldNode, params), List.<JCVariableDecl>nil(), List.<JCExpression>nil(), body, null);",
      "replace": "return maker.MethodDef(maker.Modifiers(modifiers), methodName, cloneType(maker, field.vartype, fieldNode), List.<JCTypeParameter>nil(), List.<JCVariableDecl>nil(), List.<JCExpression>nil(), body, null);"
    },
    {
      "file": "src/core/lombok/javac/handlers/HandleBuilder.java",
      "search": "statements.append(maker.If(maker.Unary(CTC_NOT, maker.Select(maker.Ident(thisName), bfd.nameOfSetFlag)), maker.Exec(maker.Assign(maker.Ident(bfd.builderFieldName), maker.Apply(typeParameterNames(maker, ((JCClassDecl) job.parentType.get()).typarams), maker.Select(maker.Ident(((JCClassDecl) job.parentType.get()).name), bfd.nameOfDefaultProvider), List.<JCExpression>nil()))), null));",
      "replace": "statements.append(maker.If(maker.Unary(CTC_NOT, maker.Select(maker.Ident(thisName), bfd.nameOfSetFlag)), maker.Exec(maker.Assign(maker.Ident(bfd.builderFieldName), maker.Apply(List.<JCExpression>nil(), maker.Select(maker.Ident(((JCClassDecl) job.parentType.get()).name), bfd.nameOfDefaultProvider), List.<JCExpression>nil()))), null));"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 3: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index d8fdfb1..b9550fa 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -758,7 +758,7 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 		for (BuilderFieldData bfd : job.builderFields) {
 			if (bfd.nameOfSetFlag != null) {
 				statements.append(maker.VarDef(maker.Modifiers(0L), bfd.builderFieldName, cloneType(maker, bfd.type, job.sourceNode), maker.Select(maker.Ident(thisName), bfd.builderFieldName)));
-				statements.append(maker.If(maker.Unary(CTC_NOT, maker.Select(maker.Ident(thisName), bfd.nameOfSetFlag)), maker.Exec(maker.Assign(maker.Ident(bfd.builderFieldName), maker.Apply(typeParameterNames(maker, ((JCClassDecl) job.parentType.get()).typarams), maker.Select(maker.Ident(((JCClassDecl) job.parentType.get()).name), bfd.nameOfDefaultProvider), List.<JCExpression>nil()))), null));
+				statements.append(maker.If(maker.Unary(CTC_NOT, maker.Select(maker.Ident(thisName), bfd.nameOfSetFlag)), maker.Exec(maker.Assign(maker.Ident(bfd.builderFieldName), maker.Apply(List.<JCExpression>nil(), maker.Select(maker.Ident(((JCClassDecl) job.parentType.get()).name), bfd.nameOfDefaultProvider), List.<JCExpression>nil()))), null));
 			}
 			if (bfd.nameOfSetFlag != null || (bfd.singularData != null && bfd.singularData.getSingularizer().shadowedDuringBuild())) {
 				args.append(maker.Ident(bfd.builderFieldName));
@@ -813,7 +813,7 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 		
 		JCBlock body = maker.Block(0, List.<JCStatement>of(statement));
 		int modifiers = Flags.PRIVATE | Flags.STATIC;
-		return maker.MethodDef(maker.Modifiers(modifiers), methodName, cloneType(maker, field.vartype, fieldNode), copyTypeParams(fieldNode, params), List.<JCVariableDecl>nil(), List.<JCExpression>nil(), body, null);
+		return maker.MethodDef(maker.Modifiers(modifiers), methodName, cloneType(maker, field.vartype, fieldNode), List.<JCTypeParameter>nil(), List.<JCVariableDecl>nil(), List.<JCExpression>nil(), body, null);
 	}
 	
 	public JCMethodDecl generateBuilderMethod(BuilderJob job) {
```
</details>

### Repair Attempt 4 (`partial_search_match`)
- **Warnings:** Search block not matched in src/core/lombok/javac/handlers/HandleBuilder.java, Search block not matched in src/core/lombok/javac/handlers/HandleSuperBuilder.java
<details>
<summary><b>Attempt 4: User Prompt</b></summary>

```text
Your previous patch failed Stage-3 SWE-bench verification tests.
Previous patch that was evaluated:
```diff
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index d8fdfb1..b9550fa 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -758,7 +758,7 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 		for (BuilderFieldData bfd : job.builderFields) {
 			if (bfd.nameOfSetFlag != null) {
 				statements.append(maker.VarDef(maker.Modifiers(0L), bfd.builderFieldName, cloneType(maker, bfd.type, job.sourceNode), maker.Select(maker.Ident(thisName), bfd.builderFieldName)));
-				statements.append(maker.If(maker.Unary(CTC_NOT, maker.Select(maker.Ident(thisName), bfd.nameOfSetFlag)), maker.Exec(maker.Assign(maker.Ident(bfd.builderFieldName), maker.Apply(typeParameterNames(maker, ((JCClassDecl) job.parentType.get()).typarams), maker.Select(maker.Ident(((JCClassDecl) job.parentType.get()).name), bfd.nameOfDefaultProvider), List.<JCExpression>nil()))), null));
+				statements.append(maker.If(maker.Unary(CTC_NOT, maker.Select(maker.Ident(thisName), bfd.nameOfSetFlag)), maker.Exec(maker.Assign(maker.Ident(bfd.builderFieldName), maker.Apply(List.<JCExpression>nil(), maker.Select(maker.Ident(((JCClassDecl) job.parentType.get()).name), bfd.nameOfDefaultProvider), List.<JCExpression>nil()))), null));
 			}
 			if (bfd.nameOfSetFlag != null || (bfd.singularData != null && bfd.singularData.getSingularizer().shadowedDuringBuild())) {
 				args.append(maker.Ident(bfd.builderFieldName));
@@ -813,7 +813,7 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 		
 		JCBlock body = maker.Block(0, List.<JCStatement>of(statement));
 		int modifiers = Flags.PRIVATE | Flags.STATIC;
-		return maker.MethodDef(maker.Modifiers(modifiers), methodName, cloneType(maker, field.vartype, fieldNode), copyTypeParams(fieldNode, params), List.<JCVariableDecl>nil(), List.<JCExpression>nil(), body, null);
+		return maker.MethodDef(maker.Modifiers(modifiers), methodName, cloneType(maker, field.vartype, fieldNode), List.<JCTypeParameter>nil(), List.<JCVariableDecl>nil(), List.<JCExpression>nil(), body, null);
 	}
 	
 	public JCMethodDecl generateBuilderMethod(BuilderJob job) {
```
Verification feedback (sanitized):
```text
Stage-3 SWE-bench Verification Failed:
- Patch applied cleanly: Yes
- FAIL_TO_PASS: 0/2 passed
- PASS_TO_PASS: 299/302 passed
- Summary: Failed 2/2 FAIL_TO_PASS test(s)
- Failing FAIL_TO_PASS entries: javac-BuilderDefaultsTargetTyping.java(lombok.transform.TestWithDelombok), javac-SuperBuilderWithDefaultsAndTargetTyping.java(lombok.transform.TestWithDelombok)
- Failing PASS_TO_PASS entries: javac-BuilderDefaultsGenerics.java(lombok.transform.TestWithDelombok), javac-ConstructorsWithBuilderDefaults2.java(lombok.transform.TestWithDelombok), javac-SuperBuilderWithDefaults.java(lombok.transform.TestWithDelombok)
- Sanitized failure diagnostics:
      [junit] [BuilderDefaultsTargetTyping.java] Unexpected message: 4 ERROR incompatible types: inference variable T has incompatible bounds
      [junit] [SuperBuilderWithDefaultsAndTargetTyping.java] Unexpected message: 5 ERROR incompatible types: inference variable T has incompatible bounds
      [junit] 4 ERROR incompatible types: inference variable T has incompatible bounds
      [junit] 5 ERROR incompatible types: inference variable T has incompatible bounds
      [junit] 10 ERROR incompatible types: inference variable T has incompatible bounds
```
Carefully re-read the Issue Description and diagnose why your previous patch failed these tests.
Keep any edits from your previous patch that are still required, add/revise edits for the remaining issue, and return a COMPLETE updated JSON `edits` list whose `search` blocks match verbatim against the ORIGINAL unpatched `base_commit` file contents (NOT against your previous patch).
```
</details>

<details>
<summary><b>Attempt 4: Raw LLM Response</b></summary>

```text
{
  "edits": [
    {
      "file": "src/core/lombok/javac/handlers/HandleBuilder.java",
      "search": "return maker.MethodDef(maker.Modifiers(modifiers), methodName, cloneType(maker, field.vartype, fieldNode), List.<JCTypeParameter>nil(), List.<JCVariableDecl>nil(), List.<JCExpression>nil(), body, null);",
      "replace": "return maker.MethodDef(maker.Modifiers(modifiers), methodName, cloneType(maker, field.vartype, fieldNode), copyTypeParams(fieldNode, params), List.<JCVariableDecl>nil(), List.<JCExpression>nil(), body, null);"
    },
    {
      "file": "src/core/lombok/javac/handlers/HandleBuilder.java",
      "search": "statements.append(maker.If(maker.Unary(CTC_NOT, maker.Select(maker.Ident(thisName), bfd.nameOfSetFlag)), maker.Exec(maker.Assign(maker.Ident(bfd.builderFieldName), maker.Apply(typeParameterNames(maker, ((JCClassDecl) job.parentType.get()).typarams), maker.Select(maker.Ident(((JCClassDecl) job.parentType.get()).name), bfd.nameOfDefaultProvider), List.<JCExpression>nil()))), null));",
      "replace": "statements.append(maker.If(maker.Unary(CTC_NOT, maker.Select(maker.Ident(thisName), bfd.nameOfSetFlag)), maker.Exec(maker.Assign(maker.Ident(bfd.builderFieldName), maker.Apply(List.<JCExpression>nil(), maker.Select(maker.Ident(((JCClassDecl) job.parentType.get()).name), bfd.nameOfDefaultProvider), List.<JCExpression>nil()))), null));"
    },
    {
      "file": "src/core/lombok/javac/handlers/HandleSuperBuilder.java",
      "search": "statements.append(maker.If(maker.Unary(CTC_NOT, maker.Select(maker.Ident(thisName), bfd.nameOfSetFlag)), maker.Exec(maker.Assign(maker.Ident(bfd.builderFieldName), maker.Apply(typeParameterNames(maker, ((JCClassDecl) job.parentType.get()).typarams), maker.Select(maker.Ident(((JCClassDecl) job.parentType.get()).name), bfd.nameOfDefaultProvider), List.<JCExpression>nil()))), null));",
      "replace": "statements.append(maker.If(maker.Unary(CTC_NOT, maker.Select(maker.Ident(thisName), bfd.nameOfSetFlag)), maker.Exec(maker.Assign(maker.Ident(bfd.builderFieldName), maker.Apply(List.<JCExpression>nil(), maker.Select(maker.Ident(((JCClassDecl) job.parentType.get()).name), bfd.nameOfDefaultProvider), List.<JCExpression>nil()))), null));"
    }
  ]
}
```
</details>

### Repair Attempt 5 (`partial_search_match`)
- **Warnings:** Search block not matched in src/core/lombok/javac/handlers/HandleSuperBuilder.java
<details>
<summary><b>Attempt 5: User Prompt</b></summary>

```text
One or more of your `search` blocks did not match verbatim. Unmatched edit warnings: Search block not matched in src/core/lombok/javac/handlers/HandleBuilder.java; Search block not matched in src/core/lombok/javac/handlers/HandleSuperBuilder.java. Every `search` block MUST match verbatim against the ORIGINAL unpatched `base_commit` file contents provided above (NOT against your previous patches). Return a complete updated JSON `edits` list.
```
</details>

<details>
<summary><b>Attempt 5: Raw LLM Response</b></summary>

```text
{
  "edits": [
    {
      "file": "src/core/lombok/javac/handlers/HandleBuilder.java",
      "search": "return maker.MethodDef(maker.Modifiers(modifiers), methodName, cloneType(maker, field.vartype, fieldNode), copyTypeParams(fieldNode, params), List.<JCVariableDecl>nil(), List.<JCExpression>nil(), body, null);",
      "replace": "return maker.MethodDef(maker.Modifiers(modifiers), methodName, cloneType(maker, field.vartype, fieldNode), List.<JCTypeParameter>nil(), List.<JCVariableDecl>nil(), List.<JCExpression>nil(), body, null);"
    },
    {
      "file": "src/core/lombok/javac/handlers/HandleBuilder.java",
      "search": "statements.append(maker.If(maker.Unary(CTC_NOT, maker.Select(maker.Ident(thisName), bfd.nameOfSetFlag)), maker.Exec(maker.Assign(maker.Ident(bfd.builderFieldName), maker.Apply(typeParameterNames(maker, ((JCClassDecl) job.parentType.get()).typarams), maker.Select(maker.Ident(((JCClassDecl) job.parentType.get()).name), bfd.nameOfDefaultProvider), List.<JCExpression>nil()))), null));",
      "replace": "statements.append(maker.If(maker.Unary(CTC_NOT, maker.Select(maker.Ident(thisName), bfd.nameOfSetFlag)), maker.Exec(maker.Assign(maker.Ident(bfd.builderFieldName), maker.Apply(List.<JCExpression>nil(), maker.Select(maker.Ident(((JCClassDecl) job.parentType.get()).name), bfd.nameOfDefaultProvider), List.<JCExpression>nil()))), null));"
    },
    {
      "file": "src/core/lombok/javac/handlers/HandleSuperBuilder.java",
      "search": "statements.append(maker.If(maker.Unary(CTC_NOT, maker.Select(maker.Ident(thisName), bfd.nameOfSetFlag)), maker.Exec(maker.Assign(maker.Ident(bfd.builderFieldName), maker.Apply(typeParameterNames(maker, ((JCClassDecl) job.parentType.get()).typarams), maker.Select(maker.Ident(((JCClassDecl) job.parentType.get()).name), bfd.nameOfDefaultProvider), List.<JCExpression>nil()))), null));",
      "replace": "statements.append(maker.If(maker.Unary(CTC_NOT, maker.Select(maker.Ident(thisName), bfd.nameOfSetFlag)), maker.Exec(maker.Assign(maker.Ident(bfd.builderFieldName), maker.Apply(List.<JCExpression>nil(), maker.Select(maker.Ident(((JCClassDecl) job.parentType.get()).name), bfd.nameOfDefaultProvider), List.<JCExpression>nil()))), null));"
    }
  ]
}
```
</details>

### Repair Attempt 6 (`compile_passed`)
- **Warnings:** Search block not matched in src/core/lombok/javac/handlers/HandleSuperBuilder.java
<details>
<summary><b>Attempt 6: User Prompt</b></summary>

```text
One or more of your `search` blocks did not match verbatim. Unmatched edit warnings: Search block not matched in src/core/lombok/javac/handlers/HandleSuperBuilder.java. Every `search` block MUST match verbatim against the ORIGINAL unpatched `base_commit` file contents provided above (NOT against your previous patches). Return a complete updated JSON `edits` list.
```
</details>

<details>
<summary><b>Attempt 6: Raw LLM Response</b></summary>

```text
{
  "edits": [
    {
      "file": "src/core/lombok/javac/handlers/HandleBuilder.java",
      "search": "return maker.MethodDef(maker.Modifiers(modifiers), methodName, cloneType(maker, field.vartype, fieldNode), copyTypeParams(fieldNode, params), List.<JCVariableDecl>nil(), List.<JCExpression>nil(), body, null);",
      "replace": "return maker.MethodDef(maker.Modifiers(modifiers), methodName, cloneType(maker, field.vartype, fieldNode), List.<JCTypeParameter>nil(), List.<JCVariableDecl>nil(), List.<JCExpression>nil(), body, null);"
    },
    {
      "file": "src/core/lombok/javac/handlers/HandleBuilder.java",
      "search": "statements.append(maker.If(maker.Unary(CTC_NOT, maker.Select(maker.Ident(thisName), bfd.nameOfSetFlag)), maker.Exec(maker.Assign(maker.Ident(bfd.builderFieldName), maker.Apply(typeParameterNames(maker, ((JCClassDecl) job.parentType.get()).typarams), maker.Select(maker.Ident(((JCClassDecl) job.parentType.get()).name), bfd.nameOfDefaultProvider), List.<JCExpression>nil()))), null));",
      "replace": "statements.append(maker.If(maker.Unary(CTC_NOT, maker.Select(maker.Ident(thisName), bfd.nameOfSetFlag)), maker.Exec(maker.Assign(maker.Ident(bfd.builderFieldName), maker.Apply(List.<JCExpression>nil(), maker.Select(maker.Ident(((JCClassDecl) job.parentType.get()).name), bfd.nameOfDefaultProvider), List.<JCExpression>nil()))), null));"
    },
    {
      "file": "src/core/lombok/javac/handlers/HandleSuperBuilder.java",
      "search": "maker.Apply(typeParameterNames(maker, ((JCClassDecl) job.parentType.get()).typarams), maker.Select(maker.Ident(((JCClassDecl) job.parentType.get()).name), bfd.nameOfDefaultProvider), List.<JCExpression>nil())",
      "replace": "maker.Apply(List.<JCExpression>nil(), maker.Select(maker.Ident(((JCClassDecl) job.parentType.get()).name), bfd.nameOfDefaultProvider), List.<JCExpression>nil())"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 6: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index d8fdfb1..b9550fa 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -758,7 +758,7 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 		for (BuilderFieldData bfd : job.builderFields) {
 			if (bfd.nameOfSetFlag != null) {
 				statements.append(maker.VarDef(maker.Modifiers(0L), bfd.builderFieldName, cloneType(maker, bfd.type, job.sourceNode), maker.Select(maker.Ident(thisName), bfd.builderFieldName)));
-				statements.append(maker.If(maker.Unary(CTC_NOT, maker.Select(maker.Ident(thisName), bfd.nameOfSetFlag)), maker.Exec(maker.Assign(maker.Ident(bfd.builderFieldName), maker.Apply(typeParameterNames(maker, ((JCClassDecl) job.parentType.get()).typarams), maker.Select(maker.Ident(((JCClassDecl) job.parentType.get()).name), bfd.nameOfDefaultProvider), List.<JCExpression>nil()))), null));
+				statements.append(maker.If(maker.Unary(CTC_NOT, maker.Select(maker.Ident(thisName), bfd.nameOfSetFlag)), maker.Exec(maker.Assign(maker.Ident(bfd.builderFieldName), maker.Apply(List.<JCExpression>nil(), maker.Select(maker.Ident(((JCClassDecl) job.parentType.get()).name), bfd.nameOfDefaultProvider), List.<JCExpression>nil()))), null));
 			}
 			if (bfd.nameOfSetFlag != null || (bfd.singularData != null && bfd.singularData.getSingularizer().shadowedDuringBuild())) {
 				args.append(maker.Ident(bfd.builderFieldName));
@@ -813,7 +813,7 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 		
 		JCBlock body = maker.Block(0, List.<JCStatement>of(statement));
 		int modifiers = Flags.PRIVATE | Flags.STATIC;
-		return maker.MethodDef(maker.Modifiers(modifiers), methodName, cloneType(maker, field.vartype, fieldNode), copyTypeParams(fieldNode, params), List.<JCVariableDecl>nil(), List.<JCExpression>nil(), body, null);
+		return maker.MethodDef(maker.Modifiers(modifiers), methodName, cloneType(maker, field.vartype, fieldNode), List.<JCTypeParameter>nil(), List.<JCVariableDecl>nil(), List.<JCExpression>nil(), body, null);
 	}
 	
 	public JCMethodDecl generateBuilderMethod(BuilderJob job) {
```
</details>

## Stage-3 Verification Attempts
| Verification Attempt | Feedback Mode | Applied | F2P | P2P | Resolved | Eval Latency |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `none (zero-oracle)` | ✅ Yes | 0/2 | 299/302 | ❌ No | 70.16s |
| 2 | `sanitized` | ✅ Yes | 0/2 | 299/302 | ❌ No | 70.25s |
| 3 | `sanitized` | ✅ Yes | 0/2 | 299/302 | ❌ No | 74.03s |

### Verification Attempt 1 (Failed)
- **Failure Reason:** Failed 2/2 FAIL_TO_PASS test(s)
<details>
<summary><b>Verification Attempt 1: Evaluated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index d8fdfb1..4552268 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -813,7 +813,7 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 		
 		JCBlock body = maker.Block(0, List.<JCStatement>of(statement));
 		int modifiers = Flags.PRIVATE | Flags.STATIC;
-		return maker.MethodDef(maker.Modifiers(modifiers), methodName, cloneType(maker, field.vartype, fieldNode), copyTypeParams(fieldNode, params), List.<JCVariableDecl>nil(), List.<JCExpression>nil(), body, null);
+		return maker.MethodDef(maker.Modifiers(modifiers), methodName, cloneType(maker, field.vartype, fieldNode), List.<JCTypeParameter>nil(), List.<JCVariableDecl>nil(), List.<JCExpression>nil(), body, null);
 	}
 	
 	public JCMethodDecl generateBuilderMethod(BuilderJob job) {
```
</details>

### Verification Attempt 2 (Failed)
- **Failure Reason:** Failed 2/2 FAIL_TO_PASS test(s)
<details>
<summary><b>Verification Attempt 2: Feedback Sent to LLM</b></summary>

```text
Stage-3 SWE-bench Verification Failed:
- Patch applied cleanly: Yes
- FAIL_TO_PASS: 0/2 passed
- PASS_TO_PASS: 299/302 passed
- Summary: Failed 2/2 FAIL_TO_PASS test(s)
- Failing FAIL_TO_PASS entries: javac-BuilderDefaultsTargetTyping.java(lombok.transform.TestWithDelombok), javac-SuperBuilderWithDefaultsAndTargetTyping.java(lombok.transform.TestWithDelombok)
- Failing PASS_TO_PASS entries: javac-BuilderDefaultsGenerics.java(lombok.transform.TestWithDelombok), javac-ConstructorsWithBuilderDefaults2.java(lombok.transform.TestWithDelombok), javac-SuperBuilderWithDefaults.java(lombok.transform.TestWithDelombok)
- Sanitized failure diagnostics:
      [junit] [BuilderDefaultsTargetTyping.java] Unexpected message: 4 ERROR incompatible types: inference variable T has incompatible bounds
      [junit] [SuperBuilderWithDefaultsAndTargetTyping.java] Unexpected message: 5 ERROR incompatible types: inference variable T has incompatible bounds
      [junit] 4 ERROR incompatible types: inference variable T has incompatible bounds
      [junit] 5 ERROR incompatible types: inference variable T has incompatible bounds
      [junit] 10 ERROR incompatible types: inference variable T has incompatible bounds
```
</details>

<details>
<summary><b>Verification Attempt 2: Evaluated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index d8fdfb1..b9550fa 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -758,7 +758,7 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 		for (BuilderFieldData bfd : job.builderFields) {
 			if (bfd.nameOfSetFlag != null) {
 				statements.append(maker.VarDef(maker.Modifiers(0L), bfd.builderFieldName, cloneType(maker, bfd.type, job.sourceNode), maker.Select(maker.Ident(thisName), bfd.builderFieldName)));
-				statements.append(maker.If(maker.Unary(CTC_NOT, maker.Select(maker.Ident(thisName), bfd.nameOfSetFlag)), maker.Exec(maker.Assign(maker.Ident(bfd.builderFieldName), maker.Apply(typeParameterNames(maker, ((JCClassDecl) job.parentType.get()).typarams), maker.Select(maker.Ident(((JCClassDecl) job.parentType.get()).name), bfd.nameOfDefaultProvider), List.<JCExpression>nil()))), null));
+				statements.append(maker.If(maker.Unary(CTC_NOT, maker.Select(maker.Ident(thisName), bfd.nameOfSetFlag)), maker.Exec(maker.Assign(maker.Ident(bfd.builderFieldName), maker.Apply(List.<JCExpression>nil(), maker.Select(maker.Ident(((JCClassDecl) job.parentType.get()).name), bfd.nameOfDefaultProvider), List.<JCExpression>nil()))), null));
 			}
 			if (bfd.nameOfSetFlag != null || (bfd.singularData != null && bfd.singularData.getSingularizer().shadowedDuringBuild())) {
 				args.append(maker.Ident(bfd.builderFieldName));
@@ -813,7 +813,7 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 		
 		JCBlock body = maker.Block(0, List.<JCStatement>of(statement));
 		int modifiers = Flags.PRIVATE | Flags.STATIC;
-		return maker.MethodDef(maker.Modifiers(modifiers), methodName, cloneType(maker, field.vartype, fieldNode), copyTypeParams(fieldNode, params), List.<JCVariableDecl>nil(), List.<JCExpression>nil(), body, null);
+		return maker.MethodDef(maker.Modifiers(modifiers), methodName, cloneType(maker, field.vartype, fieldNode), List.<JCTypeParameter>nil(), List.<JCVariableDecl>nil(), List.<JCExpression>nil(), body, null);
 	}
 	
 	public JCMethodDecl generateBuilderMethod(BuilderJob job) {
```
</details>

### Verification Attempt 3 (Failed)
- **Failure Reason:** Failed 2/2 FAIL_TO_PASS test(s)
<details>
<summary><b>Verification Attempt 3: Feedback Sent to LLM</b></summary>

```text
Stage-3 SWE-bench Verification Failed:
- Patch applied cleanly: Yes
- FAIL_TO_PASS: 0/2 passed
- PASS_TO_PASS: 299/302 passed
- Summary: Failed 2/2 FAIL_TO_PASS test(s)
- Failing FAIL_TO_PASS entries: javac-BuilderDefaultsTargetTyping.java(lombok.transform.TestWithDelombok), javac-SuperBuilderWithDefaultsAndTargetTyping.java(lombok.transform.TestWithDelombok)
- Failing PASS_TO_PASS entries: javac-BuilderDefaultsGenerics.java(lombok.transform.TestWithDelombok), javac-ConstructorsWithBuilderDefaults2.java(lombok.transform.TestWithDelombok), javac-SuperBuilderWithDefaults.java(lombok.transform.TestWithDelombok)
- Sanitized failure diagnostics:
      [junit] [BuilderDefaultsTargetTyping.java] Unexpected message: 4 ERROR incompatible types: inference variable T has incompatible bounds
      [junit] [SuperBuilderWithDefaultsAndTargetTyping.java] Unexpected message: 5 ERROR incompatible types: inference variable T has incompatible bounds
      [junit] 4 ERROR incompatible types: inference variable T has incompatible bounds
      [junit] 5 ERROR incompatible types: inference variable T has incompatible bounds
      [junit] 10 ERROR incompatible types: inference variable T has incompatible bounds
```
</details>

<details>
<summary><b>Verification Attempt 3: Evaluated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index d8fdfb1..b9550fa 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -758,7 +758,7 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 		for (BuilderFieldData bfd : job.builderFields) {
 			if (bfd.nameOfSetFlag != null) {
 				statements.append(maker.VarDef(maker.Modifiers(0L), bfd.builderFieldName, cloneType(maker, bfd.type, job.sourceNode), maker.Select(maker.Ident(thisName), bfd.builderFieldName)));
-				statements.append(maker.If(maker.Unary(CTC_NOT, maker.Select(maker.Ident(thisName), bfd.nameOfSetFlag)), maker.Exec(maker.Assign(maker.Ident(bfd.builderFieldName), maker.Apply(typeParameterNames(maker, ((JCClassDecl) job.parentType.get()).typarams), maker.Select(maker.Ident(((JCClassDecl) job.parentType.get()).name), bfd.nameOfDefaultProvider), List.<JCExpression>nil()))), null));
+				statements.append(maker.If(maker.Unary(CTC_NOT, maker.Select(maker.Ident(thisName), bfd.nameOfSetFlag)), maker.Exec(maker.Assign(maker.Ident(bfd.builderFieldName), maker.Apply(List.<JCExpression>nil(), maker.Select(maker.Ident(((JCClassDecl) job.parentType.get()).name), bfd.nameOfDefaultProvider), List.<JCExpression>nil()))), null));
 			}
 			if (bfd.nameOfSetFlag != null || (bfd.singularData != null && bfd.singularData.getSingularizer().shadowedDuringBuild())) {
 				args.append(maker.Ident(bfd.builderFieldName));
@@ -813,7 +813,7 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 		
 		JCBlock body = maker.Block(0, List.<JCStatement>of(statement));
 		int modifiers = Flags.PRIVATE | Flags.STATIC;
-		return maker.MethodDef(maker.Modifiers(modifiers), methodName, cloneType(maker, field.vartype, fieldNode), copyTypeParams(fieldNode, params), List.<JCVariableDecl>nil(), List.<JCExpression>nil(), body, null);
+		return maker.MethodDef(maker.Modifiers(modifiers), methodName, cloneType(maker, field.vartype, fieldNode), List.<JCTypeParameter>nil(), List.<JCVariableDecl>nil(), List.<JCExpression>nil(), body, null);
 	}
 	
 	public JCMethodDecl generateBuilderMethod(BuilderJob job) {
```
</details>

## Turn 1: Initial Prompts Given to Subject LLM

<details>
<summary><b>View System Prompt</b></summary>

```text
You are an autonomous Java program analysis agent equipped with repository navigation tools and the SootUp static analysis tool suite.
Your goal is to pinpoint the exact root-cause bug locations across the Java repository for the issue described below.

You have access to two complementary tool suites:

1. Repository Source Navigation Tools:
- find_files: Finds files matching a glob pattern (e.g. '*Handler*.java', '*Adapter*.java').
- list_directory: Lists directory layout and packages (e.g. 'src/main/java' or empty for repository root).
- search_source_code: Searches for literal text (or regex when is_regex=true). Supports optional `path` prefix and `file_pattern`.
- read_source_file: Reads exact line ranges from Java source files (up to 250 lines per call).

2. SootUp Static Analysis Tools (Bytecode Analysis — accepts FQCN or simple class names, no target_dir needed):
- sootup_hierarchy: Discovers superclasses, subclasses, implementers, and anonymous inner classes grouped by declaring outer files. Pass optional target_method to focus on subclasses across declaring files that declare or override that method.
- sootup_inspect_method: Disassembles method bodies into Jimple IR with line numbers and outer enclosing class info. Set include_inner=true on an outer class to inspect all nested/anonymous ($*) inner class declarations of target_method in ONE call.
- sootup_find_allocations: Scans Jimple bodies for JNewExpr across all production files, grouped by outer container, to uncover factory instantiation sites of a class or its subtypes.
- sootup_find_invocations: Traces caller sites across all production files, grouped by outer container (with `Containers summary` and `Container sites overview` showing each file's calling methods & lines). Pass optional signature_filter (e.g. 'java.lang.Number' or a parameter type) to isolate overloads, target_class='*' for project-wide callers, or scope_class to inspect all matches in one container.
- sootup_callgraph: Builds interprocedural call graphs using CHA, RTA, or SPARK (`return_type` optional/auto-resolved; supports `max_depth` 1-3).

Systematic Multi-File Investigation Protocol:
1. Early Discovery + Immediate SootUp Consultation: Use search_source_code or find_files to find the first relevant class/method (1-2 calls), then invoke SootUp tools early BEFORE reading exhaustively through long files.
2. Cross-File Exploration via Static Analysis: Real-world Java bugs frequently span multiple non-local files across inheritance trees, factory-instantiated inner classes, or shared callee/utility pipelines. Whenever you identify a relevant abstraction, class, or method:
   - Run sootup_hierarchy (with target_method when a specific method/behavior is involved) on the base class or interface to discover ALL declaring outer files that implement or override it.
   - Run sootup_find_invocations (using target_class='*' or the callee library/application class, plus signature_filter if overloaded) on any helper/writer/callee API involved in the bug to see `Container sites overview` across EVERY outer file in a SINGLE query. When a callee has overloaded signatures (e.g., accepting both a boxed/base type and a String or primitive), also check unfiltered or sibling overloads so parallel callers using a different overload are not hidden.
   - Follow 1-hop pipeline callers: when `Container sites overview` reveals a utility/helper method in another file calling the problematic API, run `sootup_find_invocations(helper_class, helper_method)` to discover upstream callers (e.g. spec/builder/config classes) whose inputs need filtering or normalization too.
   - Run sootup_find_allocations on the base type or factory-created subtype to locate all factory registration/instantiation sites across other files.
   - AVOID SEQUENTIAL INNER-CLASS LOOPS: Never loop sootup_inspect_method over numbered anonymous subclasses ($1, $2, $3, ...) one by one. Pass `include_inner=true` on the outer class in a SINGLE call, or use `sootup_find_invocations` (with `scope_class` if needed) to scan all inner call sites at once.
   - CRITICAL CROSS-FILE CHECK: Whenever sootup_hierarchy (`Declaring outer files/classes:`), sootup_find_invocations (`Containers summary:` / `Container sites overview:`), or sootup_find_allocations reports companion outer files besides the first file you read, you MUST inspect those companion containers using `read_source_file` or `sootup_inspect_method`. Do NOT stop after finding a defect in one file when other containers share the same faulty pattern; conversely, if verified evidence shows sibling files are clean, include ONLY genuinely buggy files in localized_files.
3. Verify Intended Semantics & Inspect Source: Use read_source_file to confirm exact line numbers across every affected file, and double-check whether the issue expects boundary/empty inputs to be excluded/rejected vs. included.
4. Conclude with your structured diagnosis JSON block containing ALL localized files:

```json
{
  "localized_files": ["path/to/FaultyFile1.java", "path/to/FaultyFile2.java"],
  "localized_classes": ["fully.qualified.ClassName1", "fully.qualified.ClassName2"],
  "localized_methods": ["fully.qualified.ClassName1.methodName1", "fully.qualified.ClassName2.methodName2"],
  "localized_lines": {
    "path/to/FaultyFile1.java": [123, 124],
    "path/to/FaultyFile2.java": [200, 205]
  },
  "root_cause_explanation": "Detailed explanation of the technical failure mechanism"
}
```
```
</details>

<details>
<summary><b>View Initial User Prompt</b></summary>

```text
### Target Repository: projectlombok/lombok
### Base Commit: ff7b1fbb438dbb378f9e0f725ed5f80fa7b82f55
### Bytecode Analysis Scope: Pre-loaded in active SootUp MCP session (all application modules & dependencies ready; pass FQCN or simple class names directly)

### Problem Statement:
[BUG] Using @Builder.Default with Java 11 may lead to wrong generic type
**Describe the bug**
When trying to compile a class annotated with `@Builder` and a `@Builder.Default` value, its types cannot be determined correctly which causes an error for the compiler.

This issue occurs within Java 11 but not Java 8.

**To Reproduce**
The following code cannot be compiled.
```MyTest.java
import lombok.Builder;
import lombok.Value;

@Builder
public class MyTest {

    @Builder.Default
    String foo = doSth(MyClass.myInt(), MyClass.myChar());

    @Value
    static class MyClass<T> {
        T value;
        static MyClass<Integer> myInt() {
            return new MyClass<>(42);
        }
        static MyClass<Character> myChar() {
            return new MyClass<>('A');
        }
    }

    static String doSth(MyClass<Integer> i, MyClass<Character> c) {
        return i.value.toString() + c.value.toString();
    }

    public static void main(String... args) {
        MyTest test = MyTest.builder().build();
        System.out.println(test.foo);
    }

}
```

Trying to do so using `javac -cp lombok-1.18.22.jar MyTest.java` will fail with
```
MyTest.java:4: error: incompatible types: MyClass<Integer> cannot be converted to MyClass<Character>
@Builder
^
```

**Expected behavior**
I would expect that the above code compiles

**Version info**
 - Lombok version 1.18.22
 - javac 11.0.13


### Task Instructions:
Follow the Systematic Multi-File Investigation Protocol using SootUp MCP static analysis tools alongside source inspection:
1. Locate your initial candidate class/method (1-2 source lookups), then invoke SootUp tools early instead of deferring static analysis to the end:
   - sootup_hierarchy (with optional target_method): Discover base types, subclasses, and anonymous inner classes across ALL declaring outer files/containers.
   - sootup_find_invocations (with optional target_class='*' and signature_filter): Trace every declaring container/file invoking a shared or problematic method overload.
   - sootup_find_allocations: Locate factory instantiation sites creating subtypes or anonymous classes across other files.
   - sootup_inspect_method: Disassemble candidate or inner-class method bodies into Jimple IR with source line numbers.
2. Verify whether parallel implementations, companion subclasses, or other callers in separate files shown in SootUp's container summaries share the same root cause. Include all genuinely affected files (and exclude unrelated files) in localized_files.
3. Use read_source_file to confirm exact code lines across all affected files.
4. Output your diagnosis in the required JSON format.
```
</details>
