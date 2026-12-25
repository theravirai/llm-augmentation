# Fault Localization Report: `projectlombok__lombok-3215`

**Condition:** C  
**Model:** gpt-oss-120b  
**Target Commit:** `f090e50d0d5d75c121b6170927b1e776160eb37d` ([tests] testing eclipse-full works on more platforms.) [Verified Faulty Base Commit]  
**Compilation Status:** OK  
**Exact File Match:** ✅ Yes  
**All Files + Fault Region (Method or ≤25L):** ✅ Yes  

## RQ1: Localization Accuracy
| Metric | Value |
| :--- | :--- |
| File Recall | 100.0% |
| File Precision | 100.0% |
| File F1-Score | 100.0% |
| Method Hit | ❌ No (None) |
| Min Line Proximity | 0.0 lines |
| All Files + Fault Region (Method or ≤25L) | ✅ Yes |

### File Identification Details
- **Gold Files (2):** `src/core/lombok/eclipse/handlers/HandleSuperBuilder.java, src/core/lombok/javac/handlers/HandleSuperBuilder.java`
- **Predicted Files (2):** `src/core/lombok/javac/handlers/HandleSuperBuilder.java, src/core/lombok/eclipse/handlers/HandleSuperBuilder.java`
- **Matched Files (1):** `src/core/lombok/javac/handlers/HandleSuperBuilder.java`

## RQ2: Efficiency & Cost
| Metric | Value |
| :--- | :--- |
| Tool Calls Count | 21 (19 Source, 2 SootUp MCP) |
| Prompt Tokens | 292901 |
| Completion Tokens | 4120 |
| Total Tokens | 297021 |
| Execution Latency | 95.97s |

## RQ1b: Downstream Patch Synthesis & SWE-bench Verification
| Metric | Value |
| :--- | :--- |
| Patch Generated | ✅ Yes (5 attempt(s)) |
| Container Compile / Style Check | ✅ Passed |
| Baseline Smoke Test | ✅ Passed |
| Verification Attempts | 3 (feedback: `sanitized`) |
| Initial SWE-bench Resolved (Pass@1) | ❌ No (0/1 F2P) |
| Patch Applied cleanly | ✅ Yes |
| FAIL_TO_PASS | 0/1 |
| PASS_TO_PASS | 282/311 |
| SWE-bench Resolved | ❌ No |
| Resolution Notes | Failed 1/1 FAIL_TO_PASS test(s) |
| Repair Tokens | 69289 |
| Repair Latency | 196.77s |
| Verification Latency | 225.81s |

## Step-by-Step Tool Execution Trace
| Step | Tool Type | Tool Name | Arguments | Output Preview |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Source Tool | `search_source_code` | `{"query": "SuperBuilder", "path": "", "file_pattern": "*.java", "max_results"...` | === Search Results for 'SuperBuilder' (20 matches) === src/core/lombok/ConfigurationKeys.java:668... |
| 2 | Source Tool | `search_source_code` | `{"query": "SuperBuilderHandler", "path": "", "file_pattern": "*.java", "max_r...` | No matches found for query 'SuperBuilderHandler' across *.java files in src. |
| 3 | Source Tool | `search_source_code` | `{"query": "SuperBuilder", "path": "src", "file_pattern": "*Handler*.java", "m...` | No matches found for query 'SuperBuilder' under 'src' across *Handler*.java files in src. |
| 4 | Source Tool | `list_directory` | `{"path": "src/core/lombok/javac/handlers", "max_depth": 1}` | === Directory Listing: src/core/lombok/javac/handlers (max depth: 1) === [DIR]  src/core/lombok/j... |
| 5 | Source Tool | `search_source_code` | `{"query": "class B", "path": "src/core/lombok", "file_pattern": "*.java", "ma...` | BLOCKED: 'search_source_code' is disabled on this turn because you have not called a cross-file S... |
| 6 | SootUp MCP | `sootup_hierarchy` | `{"target_class": "HandleSuperBuilder", "target_method": null}` | === CLASS HIERARCHY FACT === Target: lombok.javac.handlers.HandleSuperBuilder [Note: Simple class... |
| 7 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "star...` | === File: src/core/lombok/javac/handlers/HandleSuperBuilder.java (Lines 1-200 of 1142) ===    1 \... |
| 8 | Source Tool | `search_source_code` | `{"query": "constructor", "path": "src/core/lombok/javac/handlers/HandleSuperB...` | === Search Results for 'constructor' (19 matches) === src/core/lombok/javac/handlers/HandleSuperB... |
| 9 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "star...` | === File: src/core/lombok/javac/handlers/HandleSuperBuilder.java (Lines 520-620 of 1142) ===  520... |
| 10 | Source Tool | `search_source_code` | `{"query": "builderAbstractClassName", "path": "src/core/lombok/javac/handlers...` | === Search Results for 'builderAbstractClassName' (8 matches) === src/core/lombok/javac/handlers/... |
| 11 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "star...` | === File: src/core/lombok/javac/handlers/HandleSuperBuilder.java (Lines 260-320 of 1142) ===  260... |
| 12 | Source Tool | `search_source_code` | `{"query": "typeParams", "path": "src/core/lombok/javac/handlers/HandleSuperBu...` | === Search Results for 'typeParams' (20 matches) === src/core/lombok/javac/handlers/HandleSuperBu... |
| 13 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "star...` | === File: src/core/lombok/javac/handlers/HandleSuperBuilder.java (Lines 440-540 of 1142) ===  440... |
| 14 | Source Tool | `search_source_code` | `{"query": "classGenericName", "path": "src/core/lombok/javac/handlers/HandleS...` | === Search Results for 'classGenericName' (20 matches) === src/core/lombok/javac/handlers/HandleS... |
| 15 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "star...` | === File: src/core/lombok/javac/handlers/HandleSuperBuilder.java (Lines 210-260 of 1142) ===  210... |
| 16 | Source Tool | `search_source_code` | `{"query": "gatherUsedTypeNames", "path": "src/core/lombok/javac/handlers/Hand...` | === Search Results for 'gatherUsedTypeNames' (2 matches) === src/core/lombok/javac/handlers/Handl... |
| 17 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "star...` | === File: src/core/lombok/javac/handlers/HandleSuperBuilder.java (Lines 1020-1050 of 1142) === 10... |
| 18 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "star...` | === File: src/core/lombok/javac/handlers/HandleSuperBuilder.java (Lines 1048-1065 of 1142) === 10... |
| 19 | SootUp MCP | `sootup_find_invocations` | `{"target_class": "HandleSuperBuilder", "target_method": "generateNonclashingN...` | === INVOCATION SITE FACT === Target Method: HandleSuperBuilder.generateNonclashingNameFor [Note: ... |
| 20 | Source Tool | `find_files` | `{"file_pattern": "HandleSuperBuilder.java", "max_results": 20}` | === Found 2 files matching 'HandleSuperBuilder.java' in src === - src/core/lombok/javac/handlers/... |
| 21 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/eclipse/handlers/HandleSuperBuilder.java", "st...` | === File: src/core/lombok/eclipse/handlers/HandleSuperBuilder.java (Lines 200-260 of 1218) ===  2... |

## LLM Model Final Diagnosis
```json
Thus same issue exists in Eclipse handler. So we need to include both files.

Now we have cross-file verification. No other callers.

Thus final JSON includes both files and methods.


{
  "localized_files": [
    "src/core/lombok/javac/handlers/HandleSuperBuilder.java",
    "src/core/lombok/eclipse/handlers/HandleSuperBuilder.java"
  ],
  "localized_classes": [
    "lombok.javac.handlers.HandleSuperBuilder",
    "lombok.eclipse.handlers.HandleSuperBuilder"
  ],
  "localized_methods": [
    "lombok.javac.handlers.HandleSuperBuilder.handle",
    "lombok.javac.handlers.HandleSuperBuilder.generateNonclashingNameFor",
    "lombok.eclipse.handlers.HandleSuperBuilder.handle",
    "lombok.eclipse.handlers.HandleSuperBuilder.generateNonclashingNameFor"
  ],
  "localized_lines": {
    "src/core/lombok/javac/handlers/HandleSuperBuilder.java": [230, 231, 232, 233, 1057, 1058, 1059, 1060, 1061, 1062],
    "src/core/lombok/eclipse/handlers/HandleSuperBuilder.java": [248, 249, 250, 254, 255, 256]
  },
  "root_cause_explanation": "The @SuperBuilder implementation generates two generic type parameters named `C` and `B` for the builder. To avoid name clashes it calls `generateNonclashingNameFor` with a set of names gathered by `gatherUsedTypeNames`, which only includes the type parameters, the class name, and member type names **of the class being processed**. It does **not** include the name of any superclass. When a superclass is named `B`, the subclass’s builder generic name `B` is considered non‑conflicting (the superclass name isn’t in the used‑names set) and is left unchanged. Consequently the subclass’s abstract builder is declared with `<C, B>` while the superclass’s builder (which correctly renamed its generic to avoid the clash with its own class name) uses `<C, B1>`. The generated constructor in the superclass expects a parameter of type `B.BBuilder<C, B1>`, but the subclass’s constructor calls `super(builder)` with a parameter of type `A.ABuilder<C, B>`. This mismatch leads to the compilation error “The constructor B(A.ABuilder<?,?>) is undefined”. The fix is to extend the clash‑checking to also consider the names of super‑classes (or otherwise ensure generic names are unique across the inheritance hierarchy)."
}
```

## Stage-2 Repair Attempts
| Attempt | Verification Round | Status | Compile Check | Tokens | Latency |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 1 | `partial_search_match` | Not run | 12352 | 36.49s |
| 2 | 1 | `partial_search_match` | Not run | 12855 | 24.58s |
| 3 | 1 | `compile_passed` | ✅ Passed | 13150 | 36.59s |
| 4 | 2 | `compile_passed` | ✅ Passed | 14582 | 55.76s |
| 5 | 3 | `compile_passed` | ✅ Passed | 16350 | 43.19s |

<details>
<summary><b>View Stage-2 System Prompt</b></summary>

```text
You are an expert Java developer generating a minimal, clean, compilable bug-fix patch.
You MUST ONLY edit the localized Java files provided below. Do NOT assume or invent other files.
Review EVERY localized file, method, and line hint provided: if multiple localized files share the same root-cause pattern (e.g., companion subclasses or parallel helper/factory implementations), apply the fix consistently across ALL affected localized files rather than patching only one file.
Preserve null checks (e.g., guard null inputs before unboxing/dereferencing when replacing a null-safe callee), numeric/type precision, and existing exception contracts. When guarding equality or comparison logic with `instanceof` checks on two operands, also handle asymmetric mixed-type pairs where only one operand is that subtype.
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

### Repair Attempt 1 (`partial_search_match`)
- **Warnings:** Search block not matched in src/core/lombok/eclipse/handlers/HandleSuperBuilder.java
<details>
<summary><b>Attempt 1: User Prompt</b></summary>

```text
### Target Repository: projectlombok/lombok
### Issue Description:
[BUG] @SuperBuilder compilation issue
**Describe the bug**

I faced strange issue when Lombok failed to compile the code with the error: "The constructor B(A.ABuilder<capture#1-of ?,capture#2-of ?>) is undefined"

**To Reproduce**

```
@SuperBuilder
class A extends B {}

@SuperBuilder
@Getter
class B {
	private final int a ;
}
```

However if I rename B to B1 then everything works correctly:

```
@SuperBuilder
class A extends B1 {}

@SuperBuilder
@Getter
class B1 {
	private final int a ;
}
```

**Expected behavior**

Lombok should work without compilation errors.

**Version info (please complete the following information):**
 - Lombok version: 1.18.20
 - Platform JDK 18.0.1




### Stage-1 Fault Localization (Condition C):
- Localized files: ['src/core/lombok/javac/handlers/HandleSuperBuilder.java', 'src/core/lombok/eclipse/handlers/HandleSuperBuilder.java']
- Localized methods: ['lombok.javac.handlers.HandleSuperBuilder.handle', 'lombok.javac.handlers.HandleSuperBuilder.generateNonclashingNameFor', 'lombok.eclipse.handlers.HandleSuperBuilder.handle', 'lombok.eclipse.handlers.HandleSuperBuilder.generateNonclashingNameFor']
- Diagnosis summary: The @SuperBuilder implementation generates two generic type parameters named `C` and `B` for the builder. To avoid name clashes it calls `generateNonclashingNameFor` with a set of names gathered by `gatherUsedTypeNames`, which only includes the type parameters, the class name, and member type names **of the class being processed**. It does **not** include the name of any superclass. When a superclass is named `B`, the subclass’s builder generic name `B` is considered non‑conflicting (the superclass name isn’t in the used‑names set) and is left unchanged. Consequently the subclass’s abstract builder is declared with `<C, B>` while the superclass’s builder (which correctly renamed its generic to avoid the clash with its own class name) uses `<C, B1>`. The generated constructor in the superclass expects a parameter of type `B.BBuilder<C, B1>`, but the subclass’s constructor calls `super(builder)` with a parameter of type `A.ABuilder<C, B>`. This mismatch leads to the compilation error “The constructor B(A.ABuilder<?,?>) is undefined”. The fix is to extend the clash‑checking to also consider the names of super‑classes (or otherwise ensure generic names are unique across the inheritance hierarchy).

### Source Code (strictly scoped to localized files):
### File: `src/core/lombok/javac/handlers/HandleSuperBuilder.java` (localized lines: [230, 231, 232, 233, 1057, 1058, 1059, 1060, 1061, 1062])
Localized line anchors:
- Line 230: `java.util.HashSet<String> usedNames = gatherUsedTypeNames(job.typeParams, td);`
- Line 231: `classGenericName = generateNonclashingNameFor(classGenericName, usedNames);`
- Line 232: `builderGenericName = generateNonclashingNameFor(builderGenericName, usedNames);`
- Line 233: ``
- Line 1057: `private String generateNonclashingNameFor(String classGenericName, java.util.HashSet<String> typeParamStrings) {` [in `private java.util.HashSet<String> gatherUsedTypeNames(List<JCTypeParameter> typeParams, JC`]
- Line 1058: `if (!typeParamStrings.contains(classGenericName)) return classGenericName;` [in `private String generateNonclashingNameFor(String classGenericName, java.util.HashSet<Strin`]
- Line 1059: `int counter = 2;` [in `private String generateNonclashingNameFor(String classGenericName, java.util.HashSet<Strin`]
- Line 1060: `while (typeParamStrings.contains(classGenericName + counter)) counter++;` [in `private String generateNonclashingNameFor(String classGenericName, java.util.HashSet<Strin`]
- Line 1061: `return classGenericName + counter;` [in `private String generateNonclashingNameFor(String classGenericName, java.util.HashSet<Strin`]
- Line 1062: `}` [in `private String generateNonclashingNameFor(String classGenericName, java.util.HashSet<Strin`]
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

// --- Lines 120-343 ---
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
				JCMethodDecl md = HandleBuilder.generateDefaultProvider(bfd.nameOfDefaultProvider, fieldNode, td.typarams, job);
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
			JCVariableDecl uncleanField = maker.VarDef(maker.Modifiers(Flags.PRIVATE), job.toName("$lombokUnclean"), maker.TypeIdent(CTC_BOOLEAN), null);
			recursiveSetGeneratedBy(uncleanField, annotationNode);
			injectFieldAndMarkGenerated(job.builderType, uncleanField);
		}
		
		if (job.toBuilder) {
			// Generate $fillValuesFrom() method in the abstract builder.
			JCMethodDecl fvm = generateFillValuesMethod(job, superclassBuilderClass != null, builderGenericName, classGenericName);
			recursiveSetGeneratedBy(fvm, annotationNode);
			injectMethod(job.builderType, fvm);
			// Generate $fillValuesFromInstanceIntoBuilder() method in the builder implementation class.
			JCMethodDecl sfvm = generateStaticFillValuesMethod(job, annInstance.setterPrefix());
			recursiveSetGeneratedBy(sfvm, annotationNode);
			injectMethod(job.builderType, sfvm);
		}
		
		// Generate abstract self() and build() methods in the abstract builder.
		JCMethodDecl asm = generateAbstractSelfMethod(job, superclassBuilderClass != null, builderGenericName);
		recursiveSetGeneratedBy(asm, annotationNode);
		injectMethod(job.builderType, asm);
		JCMethodDecl abm = generateAbstractBuildMethod(job, superclassBuilderClass != null, classGenericName);

// --- Lines 947-1142 ---
		}
	}
	
	private void generateSimpleSetterMethodForBuilder(SuperBuilderJob job, boolean deprecate, JavacNode fieldNode, Name paramName, Name nameOfSetFlag, JCExpression returnType, JCStatement returnStatement, List<JCAnnotation> annosOnParam, JavacNode originalFieldNode, String setterPrefix) {
		String setterName = HandlerUtil.buildAccessorName(job.sourceNode, setterPrefix, paramName.toString());
		Name setterName_ = job.builderType.toName(setterName);
		
		for (JavacNode child : job.builderType.down()) {
			if (child.getKind() != Kind.METHOD) continue;
			JCMethodDecl methodDecl = (JCMethodDecl) child.get();
			Name existingName = methodDecl.name;
			if (existingName.equals(setterName_) && !isTolerate(fieldNode, methodDecl)) return;
		}
		
		JavacTreeMaker maker = fieldNode.getTreeMaker();
		
		List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(originalFieldNode);
		returnType = addCheckerFrameworkReturnsReceiver(returnType, maker, job.builderType, job.checkerFramework);

		JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);
		injectMethod(job.builderType, newMethod);
	}
	
	private void addObtainVia(BuilderFieldData bfd, JavacNode node) {
		for (JavacNode child : node.down()) {
			if (!annotationTypeMatches(ObtainVia.class, child)) continue;
			AnnotationValues<ObtainVia> ann = createAnnotation(ObtainVia.class, child);
			bfd.obtainVia = ann.getInstance();
			bfd.obtainViaNode = child;
			deleteAnnotationIfNeccessary(child, ObtainVia.class);
			return;
		}
	}
	
	/**
	 * Returns the explicitly requested singular annotation on this node (field
	 * or parameter), or null if there's no {@code @Singular} annotation on it.
	 *
	 * @param node The node (field or method param) to inspect for its name and potential {@code @Singular} annotation.
	 * @param setterPrefix the prefix for setter methods
	 */
	private SingularData getSingularData(JavacNode node, String setterPrefix) {
		for (JavacNode child : node.down()) {
			if (!annotationTypeMatches(Singular.class, child)) continue;
			Name pluralName = node.getKind() == Kind.FIELD ? removePrefixFromField(node) : ((JCVariableDecl) node.get()).name;
			AnnotationValues<Singular> ann = createAnnotation(Singular.class, child);
			Singular singularInstance = ann.getInstance();
			deleteAnnotationIfNeccessary(child, Singular.class);
			String explicitSingular = singularInstance.value();
			if (explicitSingular.isEmpty()) {
				if (Boolean.FALSE.equals(node.getAst().readConfiguration(ConfigurationKeys.SINGULAR_AUTO))) {
					node.addError("The singular must be specified explicitly (e.g. @Singular(\"task\")) because auto singularization is disabled.");
					explicitSingular = pluralName.toString();
				} else {
					explicitSingular = autoSingularize(pluralName.toString());
					if (explicitSingular == null) {
						node.addError("Can't singularize this name; please specify the singular explicitly (i.e. @Singular(\"sheep\"))");
						explicitSingular = pluralName.toString();
					}
				}
			}
			Name singularName = node.toName(explicitSingular);
			
			JCExpression type = null;
			if (node.get() instanceof JCVariableDecl) type = ((JCVariableDecl) node.get()).vartype;
			
			String name = null;
			List<JCExpression> typeArgs = List.nil();
			if (type instanceof JCTypeApply) {
				typeArgs = ((JCTypeApply) type).arguments;
				type = ((JCTypeApply) type).clazz;
			}
			
			name = type.toString();
			
			String targetFqn = JavacSingularsRecipes.get().toQualified(name);
			JavacSingularizer singularizer = JavacSingularsRecipes.get().getSingularizer(targetFqn, node);
			if (singularizer == null) {
				node.addError("Lombok does not know how to create the singular-form builder methods for type '" + name + "'; they won't be generated.");
				return null;
			}
			
			return new SingularData(child, singularName, pluralName, typeArgs, targetFqn, singularizer, singularInstance.ignoreNullCollections(), setterPrefix);
		}
		
		return null;
	}
	
	private java.util.HashSet<String> gatherUsedTypeNames(List<JCTypeParameter> typeParams, JCClassDecl td) {
		java.util.HashSet<String> usedNames = new HashSet<String>();
		
		// 1. Add type parameter names.
		for (JCTypeParameter typeParam : typeParams)
			usedNames.add(typeParam.getName().toString());
		
		// 2. Add class name.
		usedNames.add(td.name.toString());
		
		// 3. Add used type names.
		for (JCTree member : td.getMembers()) {
			if (member.getKind() == com.sun.source.tree.Tree.Kind.VARIABLE && member instanceof JCVariableDecl) {
				JCTree type = ((JCVariableDecl)member).getType();
				if (type instanceof JCIdent)
					usedNames.add(((JCIdent)type).getName().toString());
			}
		}
		
		return usedNames;
	}
	
	private String generateNonclashingNameFor(String classGenericName, java.util.HashSet<String> typeParamStrings) {
		if (!typeParamStrings.contains(classGenericName)) return classGenericName;
		int counter = 2;
		while (typeParamStrings.contains(classGenericName + counter)) counter++;
		return classGenericName + counter;
	}
	
	private JavacNode findInnerClass(JavacNode parent, String name) {
		for (JavacNode child : parent.down()) {
			if (child.getKind() != Kind.TYPE) continue;
			JCClassDecl td = (JCClassDecl) child.get();
			if (td.name.contentEquals(name)) return child;
		}
		return null;
	}
	
	private ListBuffer<JCExpression> getTypeParamExpressions(List<? extends JCTree> typeParams, JavacTreeMaker maker, JavacNode source) {
		ListBuffer<JCExpression> typeParamsForBuilderParameter = new ListBuffer<JCExpression>();
		for (JCTree typeParam : typeParams) {
			if (typeParam instanceof JCTypeParameter) {
				typeParamsForBuilderParameter.append(maker.Ident(((JCTypeParameter)typeParam).getName()));
			} else if (typeParam instanceof JCIdent) {
				typeParamsForBuilderParameter.append(maker.Ident(((JCIdent)typeParam).getName()));
			} else if (typeParam instanceof JCFieldAccess) {
				typeParamsForBuilderParameter.append(copySelect(maker, (JCFieldAccess) typeParam));
			} else if (typeParam instanceof JCTypeApply) {
				typeParamsForBuilderParameter.append(cloneType(maker, (JCTypeApply)typeParam, source));
			}
		}
		return typeParamsForBuilderParameter;
	}

	private JCExpression copySelect(JavacTreeMaker maker, JCFieldAccess typeParam) {
		java.util.List<Name> chainNames = new ArrayList<Name>();
		JCExpression expression = typeParam;
		while (expression != null) {
			if (expression instanceof JCFieldAccess) {
				chainNames.add(((JCFieldAccess) expression).getIdentifier());
				expression = ((JCFieldAccess) expression).getExpression();
			} else if (expression instanceof JCIdent) {
				chainNames.add(((JCIdent) expression).getName());
				expression = null;
			}
		}

		Collections.reverse(chainNames);
		JCExpression typeParameter = null;
		for (Name name : chainNames) {
			if (typeParameter == null) {
				typeParameter = maker.Ident(name);
			} else {
				typeParameter = maker.Select(typeParameter, name);
			}
		}
		return typeParameter;
	}
	
	/**
	 * Checks if there is a manual constructor in the given type with a single parameter (builder).
	 */
	private boolean constructorExists(JavacNode type, String builderClassName) {
		if (type != null && type.get() instanceof JCClassDecl) {
			for (JCTree def : ((JCClassDecl)type.get()).defs) {
				if (def instanceof JCMethodDecl) {
					JCMethodDecl md = (JCMethodDecl) def;
					String name = md.name.toString();
					boolean matches = name.equals("<init>");
					if (isTolerate(type, md)) 
						continue;
					if (matches && md.params != null && md.params.length() == 1) {
						// Cannot use typeMatches() here, because the parameter could be fully-qualified, partially-qualified, or not qualified.
						// A string-compare of the last part should work. If it's a false-positive, users could still @Tolerate it.
						String typeName = md.params.get(0).getType().toString();
						int lastIndexOfDot = typeName.lastIndexOf('.');
						if (lastIndexOfDot >= 0) {
							typeName = typeName.substring(lastIndexOfDot+1);
						}
						if ((builderClassName+"<?, ?>").equals(typeName))
							return true;
					}
				}
			}
		}
		return false;
	}
}
```

### File: `src/core/lombok/eclipse/handlers/HandleSuperBuilder.java` (localized lines: [248, 249, 250, 254, 255, 256])
Localized line anchors:
- Line 248: `// <C, B> are the generics for our builder.`
- Line 249: `String classGenericName = "C";`
- Line 250: `String builderGenericName = "B";`
- Line 254: `java.util.Set<String> usedNames = gatherUsedTypeNames(job.typeParams, td);`
- Line 255: `classGenericName = generateNonclashingNameFor(classGenericName, usedNames);`
- Line 256: `builderGenericName = generateNonclashingNameFor(builderGenericName, usedNames);`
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
package lombok.eclipse.handlers;

import static lombok.eclipse.handlers.HandleBuilder.*;
import static lombok.core.handlers.HandlerUtil.*;
import static lombok.eclipse.Eclipse.*;
import static lombok.eclipse.handlers.EclipseHandlerUtil.*;

import java.lang.reflect.Modifier;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.HashSet;
import java.util.List;

import org.eclipse.jdt.internal.compiler.ast.ASTNode;
import org.eclipse.jdt.internal.compiler.ast.AbstractMethodDeclaration;
import org.eclipse.jdt.internal.compiler.ast.AbstractVariableDeclaration;
import org.eclipse.jdt.internal.compiler.ast.AllocationExpression;
import org.eclipse.jdt.internal.compiler.ast.Annotation;
import org.eclipse.jdt.internal.compiler.ast.Argument;
import org.eclipse.jdt.internal.compiler.ast.Assignment;
import org.eclipse.jdt.internal.compiler.ast.CompilationUnitDeclaration;
import org.eclipse.jdt.internal.compiler.ast.ConditionalExpression;
import org.eclipse.jdt.internal.compiler.ast.ConstructorDeclaration;

// --- Lines 138-366 ---
		void setBuilderToImpl() {
			builderType = builderImplType;
			builderClassName = builderImplClassName;
			builderClassNameArr = builderImplClassNameArr;
			builderTypeParams = typeParams;
		}
		
		void setBuilderToAbstract() {
			builderType = builderAbstractType;
			builderClassName = builderAbstractClassName;
			builderClassNameArr = builderAbstractClassNameArr;
			builderTypeParams = builderTypeParams_;
		}
	}
	
	@Override public void handle(AnnotationValues<SuperBuilder> annotation, Annotation ast, EclipseNode annotationNode) {
		handleExperimentalFlagUsage(annotationNode, ConfigurationKeys.SUPERBUILDER_FLAG_USAGE, "@SuperBuilder");
		SuperBuilderJob job = new SuperBuilderJob();
		job.sourceNode = annotationNode;
		job.source = ast;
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
		
		EclipseNode parent = annotationNode.up();
		
		job.builderFields = new ArrayList<BuilderFieldData>();
		TypeReference buildMethodReturnType;
		
		boolean addCleaning = false;
		
		List<EclipseNode> nonFinalNonDefaultedFields = null;
		
		if (!isClass(parent)) {
			annotationNode.addError("@SuperBuilder is only supported on classes.");
			return;
		}
		if (!isStaticAllowed(parent)) {
			annotationNode.addError("@SuperBuilder is not supported on non-static nested classes.");
			return;
		}
		
		job.parentType = parent;
		TypeDeclaration td = (TypeDeclaration) parent.get();
		
		// Gather all fields of the class that should be set by the builder.
		List<EclipseNode> allFields = new ArrayList<EclipseNode>();
		
		boolean valuePresent = (hasAnnotation(lombok.Value.class, parent) || hasAnnotation("lombok.experimental.Value", parent));
		for (EclipseNode fieldNode : HandleConstructor.findAllFields(parent, true)) {
			FieldDeclaration fd = (FieldDeclaration) fieldNode.get();
			EclipseNode isDefault = findAnnotation(Builder.Default.class, fieldNode);
			boolean isFinal = ((fd.modifiers & ClassFileConstants.AccFinal) != 0) || (valuePresent && !hasAnnotation(NonFinal.class, fieldNode));
			
			Annotation[] copyableAnnotations = findCopyableAnnotations(fieldNode);
			
			BuilderFieldData bfd = new BuilderFieldData();
			bfd.rawName = fieldNode.getName().toCharArray();
			bfd.name = removePrefixFromField(fieldNode);
			bfd.builderFieldName = bfd.name;
			bfd.annotations = copyAnnotations(fd, copyableAnnotations);
			bfd.type = fd.type;
			bfd.singularData = getSingularData(fieldNode, ast, annInstance.setterPrefix());
			bfd.originalFieldNode = fieldNode;
			
			if (bfd.singularData != null && isDefault != null) {
				isDefault.addError("@Builder.Default and @Singular cannot be mixed.");
				isDefault = null;
			}
			
			if (fd.initialization == null && isDefault != null) {
				isDefault.addWarning("@Builder.Default requires an initializing expression (' = something;').");
				isDefault = null;
			}
			
			if (fd.initialization != null && isDefault == null) {
				if (isFinal) continue;
				if (nonFinalNonDefaultedFields == null) nonFinalNonDefaultedFields = new ArrayList<EclipseNode>();
				nonFinalNonDefaultedFields.add(fieldNode);
			}
			
			if (isDefault != null) {
				bfd.nameOfDefaultProvider = prefixWith(DEFAULT_PREFIX, bfd.name);
				bfd.nameOfSetFlag = prefixWith(bfd.name, SET_PREFIX);
				bfd.builderFieldName = prefixWith(bfd.name, VALUE_PREFIX);
				
				MethodDeclaration md = HandleBuilder.generateDefaultProvider(bfd.nameOfDefaultProvider, td.typeParameters, fieldNode, ast);
				if (md != null) injectMethod(parent, md);
			}
			addObtainVia(bfd, fieldNode);
			job.builderFields.add(bfd);
			allFields.add(fieldNode);
		}
		
		job.typeParams = td.typeParameters != null ? td.typeParameters : new TypeParameter[0];
		buildMethodReturnType = job.createBuilderParentTypeReference();
		
		// <C, B> are the generics for our builder.
		String classGenericName = "C";
		String builderGenericName = "B";
		// We have to make sure that the generics' names do not collide with any generics on the annotated class,
		// the classname itself, or any member type name of the annotated class.
		// For instance, if there are generics <B, B2, C> on the annotated class, use "C2" and "B3" for our builder.
		java.util.Set<String> usedNames = gatherUsedTypeNames(job.typeParams, td);
		classGenericName = generateNonclashingNameFor(classGenericName, usedNames);
		builderGenericName = generateNonclashingNameFor(builderGenericName, usedNames);
		
		TypeParameter[] paddedTypeParameters; {
			paddedTypeParameters = new TypeParameter[job.typeParams.length + 2];
			System.arraycopy(job.typeParams, 0, paddedTypeParameters, 0, job.typeParams.length);
			
			TypeParameter c = new TypeParameter();
			c.name = classGenericName.toCharArray();
			c.type = cloneSelfType(job.parentType, job.source);
			paddedTypeParameters[paddedTypeParameters.length - 2] = c;
			
			TypeParameter b = new TypeParameter();
			b.name = builderGenericName.toCharArray();
			b.type = cloneSelfType(job.parentType, job.source);
			paddedTypeParameters[paddedTypeParameters.length - 1] = b;
		}
		job.builderTypeParams = job.builderTypeParams_ = paddedTypeParameters;
		
		TypeReference extendsClause = td.superclass;
		TypeReference superclassBuilderClass = null;
		TypeReference[] typeArguments = new TypeReference[] {
			new SingleTypeReference(classGenericName.toCharArray(), 0), 
			new SingleTypeReference(builderGenericName.toCharArray(), 0), 
		};
		if (extendsClause instanceof QualifiedTypeReference) {
			QualifiedTypeReference qualifiedTypeReference = (QualifiedTypeReference)extendsClause;
			char[] superclassClassName = qualifiedTypeReference.getLastToken();
			String builderClassNameTemplate = BuilderJob.getBuilderClassNameTemplate(annotationNode, null);
			String superclassBuilderClassName = job.replaceBuilderClassName(superclassClassName, builderClassNameTemplate);
			
			char[][] tokens = Arrays.copyOf(qualifiedTypeReference.tokens, qualifiedTypeReference.tokens.length + 1);
			tokens[tokens.length-1] = superclassBuilderClassName.toCharArray();
			long[] poss = new long[tokens.length];
			Arrays.fill(poss, job.getPos());
			
			TypeReference[] superclassTypeArgs = getTypeParametersFrom(extendsClause);
			
			// Every token may potentially have type args. Here, we only have
			// type args for the last token, the superclass' builder.
			TypeReference[][] typeArgsForTokens = new TypeReference[tokens.length][];
			typeArgsForTokens[typeArgsForTokens.length-1] = mergeTypeReferences(superclassTypeArgs, typeArguments);
			
			superclassBuilderClass = new ParameterizedQualifiedTypeReference(tokens, typeArgsForTokens, 0, poss);
		} else if (extendsClause != null) {
			char[] superclassClassName = extendsClause.getTypeName()[0];
			String builderClassNameTemplate = BuilderJob.getBuilderClassNameTemplate(annotationNode, null);
			String superclassBuilderClassName = job.replaceBuilderClassName(superclassClassName, builderClassNameTemplate);
			
			char[][] tokens = new char[][] {superclassClassName, superclassBuilderClassName.toCharArray()};
			long[] poss = new long[tokens.length];
			Arrays.fill(poss, job.getPos());
			
			TypeReference[] superclassTypeArgs = getTypeParametersFrom(extendsClause);
			
			// Every token may potentially have type args. Here, we only have
			// type args for the last token, the superclass' builder.
			TypeReference[][] typeArgsForTokens = new TypeReference[tokens.length][];
			typeArgsForTokens[typeArgsForTokens.length-1] = mergeTypeReferences(superclassTypeArgs, typeArguments);
			
			superclassBuilderClass = new ParameterizedQualifiedTypeReference(tokens, typeArgsForTokens, 0, poss);
		}
		job.builderAbstractClassName = job.builderClassName = job.replaceBuilderClassName(td.name);
		job.builderAbstractClassNameArr = job.builderClassNameArr = job.builderAbstractClassName.toCharArray();
		job.builderImplClassName = job.builderAbstractClassName + "Impl";
		job.builderImplClassNameArr = job.builderImplClassName.toCharArray();
		
		// If there is no superclass, superclassBuilderClassExpression is still == null at this point.
		// You can use it to check whether to inherit or not.
		
		if (!constructorExists(parent, job.builderClassName)) {
			generateBuilderBasedConstructor(job, superclassBuilderClass != null);
		}
		
		// Create the abstract builder class, or reuse an existing one.
		job.builderAbstractType = findInnerClass(parent, job.builderClassName);
		if (job.builderAbstractType == null) {
			job.builderAbstractType = generateBuilderAbstractClass(job, superclassBuilderClass, classGenericName, builderGenericName);
		} else {
			TypeDeclaration builderTypeDeclaration = (TypeDeclaration) job.builderAbstractType.get();
			if ((builderTypeDeclaration.modifiers & (ClassFileConstants.AccStatic | ClassFileConstants.AccAbstract)) == 0) {
				annotationNode.addError("Existing Builder must be an abstract static inner class.");
				return;
			}
			sanityCheckForMethodGeneratingAnnotationsOnBuilderClass(job.builderAbstractType, annotationNode);
			// Generate errors for @Singular BFDs that have one already defined node.
			for (BuilderFieldData bfd : job.builderFields) {
				SingularData sd = bfd.singularData;
				if (sd == null) continue;
				EclipseSingularizer singularizer = sd.getSingularizer();
				if (singularizer == null) continue;
				if (singularizer.checkForAlreadyExistingNodesAndGenerateError(job.builderAbstractType, sd)) {
					bfd.singularData = null;
				}
			}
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
      "file": "src/core/lombok/javac/handlers/HandleSuperBuilder.java",
      "search": "private java.util.HashSet<String> gatherUsedTypeNames(List<JCTypeParameter> typeParams, JCClassDecl td) {\n\tjava.util.HashSet<String> usedNames = new HashSet<String>();\n\t\n\t// 1. Add type parameter names.\n\tfor (JCTypeParameter typeParam : typeParams)\n\t\tusedNames.add(typeParam.getName().toString());\n\t\n\t// 2. Add class name.\n\tusedNames.add(td.name.toString());\n\t\n\t// 3. Add used type names.\n\tfor (JCTree member : td.getMembers()) {\n\t\tif (member.getKind() == com.sun.source.tree.Tree.Kind.VARIABLE && member instanceof JCVariableDecl) {\n\t\t\tJCTree type = ((JCVariableDecl)member).getType();\n\t\t\tif (type instanceof JCIdent)\n\t\t\t\tusedNames.add(((JCIdent)type).getName().toString());\n\t\t}\n\t}\n\t\n\treturn usedNames;\n}",
      "replace": "private java.util.HashSet<String> gatherUsedTypeNames(List<JCTypeParameter> typeParams, JCClassDecl td) {\n        java.util.HashSet<String> usedNames = new HashSet<String>();\n        \n        // 1. Add type parameter names.\n        for (JCTypeParameter typeParam : typeParams)\n            usedNames.add(typeParam.getName().toString());\n        \n        // 2. Add class name.\n        usedNames.add(td.name.toString());\n        \n        // 2b. Add superclass name (if any) to avoid generic name clashes with the super‑class.\n        if (td.extending != null) {\n            if (td.extending instanceof JCIdent) {\n                usedNames.add(((JCIdent) td.extending).getName().toString());\n            } else if (td.extending instanceof JCFieldAccess) {\n                usedNames.add(((JCFieldAccess) td.extending).getIdentifier().toString());\n            }\n        }\n        \n        // 3. Add used type names.\n        for (JCTree member : td.getMembers()) {\n            if (member.getKind() == com.sun.source.tree.Tree.Kind.VARIABLE && member instanceof JCVariableDecl) {\n                JCTree type = ((JCVariableDecl)member).getType();\n                if (type instanceof JCIdent)\n                    usedNames.add(((JCIdent)type).getName().toString());\n            }\n        }\n        \n        return usedNames;\n    }"
    },
    {
      "file": "src/core/lombok/eclipse/handlers/HandleSuperBuilder.java",
      "search": "private java.util.Set<String> gatherUsedTypeNames(TypeParameter[] typeParams, TypeDeclaration td) {\n\tjava.util.Set<String> usedNames = new HashSet<String>();\n\t\n\t// 1. Add type parameter names.\n\tfor (TypeParameter typeParam : typeParams)\n\t\tusedNames.add(new String(typeParam.name));\n\t\n\t// 2. Add class name.\n\tusedNames.add(new String(td.name));\n\t\n\t// 3. Add used type names.\n\tif (td.fields != null) {\n\t\tfor (AbstractVariableDeclaration field : td.fields) {\n\t\t\tif (field.type instanceof SingleTypeReference) {\n\t\t\t\tusedNames.add(new String(((SingleTypeReference) field.type).token));\n\t\t\t}\n\t\t}\n\t}\n\t\n\treturn usedNames;\n}",
      "replace": "private java.util.Set<String> gatherUsedTypeNames(TypeParameter[] typeParams, TypeDeclaration td) {\n        java.util.Set<String> usedNames = new HashSet<String>();\n        \n        // 1. Add type parameter names.\n        for (TypeParameter typeParam : typeParams)\n            usedNames.add(new String(typeParam.name));\n        \n        // 2. Add class name.\n        usedNames.add(new String(td.name));\n        \n        // 2b. Add superclass name (if any) to avoid generic name clashes with the super‑class.\n        if (td.superclass != null) {\n            char[][] superTokens = td.superclass.getTypeName();\n            if (superTokens != null && superTokens.length > 0 && superTokens[0] != null) {\n                usedNames.add(new String(superTokens[0]));\n            }\n        }\n        \n        // 3. Add used type names.\n        if (td.fields != null) {\n            for (AbstractVariableDeclaration field : td.fields) {\n                if (field.type instanceof SingleTypeReference) {\n                    usedNames.add(new String(((SingleTypeReference) field.type).token));\n                }\n            }\n        }\n        \n        return usedNames;\n    }"
    }
  ]
}
```
</details>

### Repair Attempt 2 (`partial_search_match`)
- **Warnings:** Search block not matched in src/core/lombok/eclipse/handlers/HandleSuperBuilder.java
<details>
<summary><b>Attempt 2: User Prompt</b></summary>

```text
One or more of your `search` blocks did not match verbatim. Unmatched edit warnings: Search block not matched in src/core/lombok/eclipse/handlers/HandleSuperBuilder.java. Every `search` block MUST match verbatim against the ORIGINAL unpatched `base_commit` file contents provided above (NOT against your previous patches). Return a complete updated JSON `edits` list.
```
</details>

<details>
<summary><b>Attempt 2: Raw LLM Response</b></summary>

```text
{
  "edits": [
    {
      "file": "src/core/lombok/javac/handlers/HandleSuperBuilder.java",
      "search": "usedNames.add(td.name.toString());",
      "replace": "usedNames.add(td.name.toString());\n        // Add superclass name to avoid generic name clashes with the super‑class.\n        if (td.extending != null) {\n            if (td.extending instanceof JCIdent) {\n                usedNames.add(((JCIdent) td.extending).getName().toString());\n            } else if (td.extending instanceof JCFieldAccess) {\n                usedNames.add(((JCFieldAccess) td.extending).getIdentifier().toString());\n            }\n        }"
    },
    {
      "file": "src/core/lombok/eclipse/handlers/HandleSuperBuilder.java",
      "search": "usedNames.add(new String(td.name));",
      "replace": "usedNames.add(new String(td.name));\n        // Add superclass name to avoid generic name clashes with the super‑class.\n        if (td.superclass != null) {\n            char[][] superTokens = td.superclass.getTypeName();\n            if (superTokens != null && superTokens.length > 0 && superTokens[0] != null) {\n                usedNames.add(new String(superTokens[0]));\n            }\n        }"
    }
  ]
}
```
</details>

### Repair Attempt 3 (`compile_passed`)
<details>
<summary><b>Attempt 3: User Prompt</b></summary>

```text
One or more of your `search` blocks did not match verbatim. Unmatched edit warnings: Search block not matched in src/core/lombok/eclipse/handlers/HandleSuperBuilder.java. Every `search` block MUST match verbatim against the ORIGINAL unpatched `base_commit` file contents provided above (NOT against your previous patches). Return a complete updated JSON `edits` list.
```
</details>

<details>
<summary><b>Attempt 3: Raw LLM Response</b></summary>

```text
{
  "edits": [
    {
      "file": "src/core/lombok/javac/handlers/HandleSuperBuilder.java",
      "search": "java.util.HashSet<String> usedNames = gatherUsedTypeNames(job.typeParams, td);",
      "replace": "java.util.HashSet<String> usedNames = gatherUsedTypeNames(job.typeParams, td);\n        // Include superclass name to avoid generic name clashes with the super‑class.\n        if (td.extending != null) {\n            if (td.extending instanceof JCIdent) {\n                usedNames.add(((JCIdent) td.extending).getName().toString());\n            } else if (td.extending instanceof JCFieldAccess) {\n                usedNames.add(((JCFieldAccess) td.extending).getIdentifier().toString());\n            }\n        }"
    },
    {
      "file": "src/core/lombok/eclipse/handlers/HandleSuperBuilder.java",
      "search": "java.util.Set<String> usedNames = gatherUsedTypeNames(job.typeParams, td);",
      "replace": "java.util.Set<String> usedNames = gatherUsedTypeNames(job.typeParams, td);\n        // Include superclass name to avoid generic name clashes with the super‑class.\n        if (td.superclass != null) {\n            char[][] superTokens = td.superclass.getTypeName();\n            if (superTokens != null && superTokens.length > 0 && superTokens[0] != null) {\n                usedNames.add(new String(superTokens[0]));\n            }\n        }"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 3: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java b/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java
index 0d327d5..4f31c6d 100644
--- a/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java
@@ -252,6 +252,13 @@ public class HandleSuperBuilder extends EclipseAnnotationHandler<SuperBuilder> {
 		// the classname itself, or any member type name of the annotated class.
 		// For instance, if there are generics <B, B2, C> on the annotated class, use "C2" and "B3" for our builder.
 		java.util.Set<String> usedNames = gatherUsedTypeNames(job.typeParams, td);
+        // Include superclass name to avoid generic name clashes with the super‑class.
+        if (td.superclass != null) {
+            char[][] superTokens = td.superclass.getTypeName();
+            if (superTokens != null && superTokens.length > 0 && superTokens[0] != null) {
+                usedNames.add(new String(superTokens[0]));
+            }
+        }
 		classGenericName = generateNonclashingNameFor(classGenericName, usedNames);
 		builderGenericName = generateNonclashingNameFor(builderGenericName, usedNames);
 		
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 7418ac8..a948fa5 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -228,6 +228,14 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		// the classname itself, or any member type name of the annotated class.
 		// For instance, if there are generics <B, B2, C> on the annotated class, use "C2" and "B3" for our builder.
 		java.util.HashSet<String> usedNames = gatherUsedTypeNames(job.typeParams, td);
+        // Include superclass name to avoid generic name clashes with the super‑class.
+        if (td.extending != null) {
+            if (td.extending instanceof JCIdent) {
+                usedNames.add(((JCIdent) td.extending).getName().toString());
+            } else if (td.extending instanceof JCFieldAccess) {
+                usedNames.add(((JCFieldAccess) td.extending).getIdentifier().toString());
+            }
+        }
 		classGenericName = generateNonclashingNameFor(classGenericName, usedNames);
 		builderGenericName = generateNonclashingNameFor(builderGenericName, usedNames);
```
</details>

### Repair Attempt 4 (`compile_passed`)
<details>
<summary><b>Attempt 4: User Prompt</b></summary>

```text
Your previous patch failed Stage-3 SWE-bench verification tests.
Previous patch that was evaluated:
```diff
diff --git a/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java b/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java
index 0d327d5..4f31c6d 100644
--- a/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java
@@ -252,6 +252,13 @@ public class HandleSuperBuilder extends EclipseAnnotationHandler<SuperBuilder> {
 		// the classname itself, or any member type name of the annotated class.
 		// For instance, if there are generics <B, B2, C> on the annotated class, use "C2" and "B3" for our builder.
 		java.util.Set<String> usedNames = gatherUsedTypeNames(job.typeParams, td);
+        // Include superclass name to avoid generic name clashes with the super‑class.
+        if (td.superclass != null) {
+            char[][] superTokens = td.superclass.getTypeName();
+            if (superTokens != null && superTokens.length > 0 && superTokens[0] != null) {
+                usedNames.add(new String(superTokens[0]));
+            }
+        }
 		classGenericName = generateNonclashingNameFor(classGenericName, usedNames);
 		builderGenericName = generateNonclashingNameFor(builderGenericName, usedNames);
 		
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 7418ac8..a948fa5 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -228,6 +228,14 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		// the classname itself, or any member type name of the annotated class.
 		// For instance, if there are generics <B, B2, C> on the annotated class, use "C2" and "B3" for our builder.
 		java.util.HashSet<String> usedNames = gatherUsedTypeNames(job.typeParams, td);
+        // Include superclass name to avoid generic name clashes with the super‑class.
+        if (td.extending != null) {
+            if (td.extending instanceof JCIdent) {
+                usedNames.add(((JCIdent) td.extending).getName().toString());
+            } else if (td.extending instanceof JCFieldAccess) {
+                usedNames.add(((JCFieldAccess) td.extending).getIdentifier().toString());
+            }
+        }
 		classGenericName = generateNonclashingNameFor(classGenericName, usedNames);
 		builderGenericName = generateNonclashingNameFor(builderGenericName, usedNames);
```
Verification feedback (sanitized):
```text
Stage-3 SWE-bench Verification Failed:
- Patch applied cleanly: Yes
- FAIL_TO_PASS: 0/1 passed
- PASS_TO_PASS: 282/311 passed
- Summary: Failed 1/1 FAIL_TO_PASS test(s)
- Failing FAIL_TO_PASS entries: javac-SuperBuilderNameClashes.java(lombok.transform.TestWithDelombok)
- Failing PASS_TO_PASS entries: javac-BuilderCustomName.java(lombok.transform.TestWithDelombok), javac-CheckerFrameworkSuperBuilder.java(lombok.transform.TestWithDelombok), javac-ConstructorsWithSuperBuilderDefaults.java(lombok.transform.TestWithDelombok), javac-JacksonizedSuperBuilderSimple.java(lombok.transform.TestWithDelombok), javac-JacksonizedSuperBuilderWithJsonDeserialize.java(lombok.transform.TestWithDelombok), javac-NullAnnotatedCheckerFrameworkSuperBuilder.java(lombok.transform.TestWithDelombok), javac-SuperBuilderAbstract.java(lombok.transform.TestWithDelombok), javac-SuperBuilderAbstractToBuilder.java(lombok.transform.TestWithDelombok), javac-SuperBuilderBasic.java(lombok.transform.TestWithDelombok), javac-SuperBuilderBasicToBuilder.java(lombok.transform.TestWithDelombok) (+19 more)
- Sanitized failure diagnostics:
      [junit] 40 ERROR cannot find symbol
      [junit] 32 ERROR cannot find symbol
      [junit] 14 ERROR cannot find symbol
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
      "file": "src/core/lombok/javac/handlers/HandleSuperBuilder.java",
      "search": "java.util.HashSet<String> usedNames = gatherUsedTypeNames(job.typeParams, td);",
      "replace": "java.util.HashSet<String> usedNames = gatherUsedTypeNames(job.typeParams, td);\n        // Include superclass name to avoid generic name clashes with the super‑class, but only if it collides with our generic names.\n        if (td.extending != null) {\n            String superName = null;\n            if (td.extending instanceof JCIdent) {\n                superName = ((JCIdent) td.extending).getName().toString();\n            } else if (td.extending instanceof JCFieldAccess) {\n                superName = ((JCFieldAccess) td.extending).getIdentifier().toString();\n            }\n            if (\"C\".equals(superName) || \"B\".equals(superName)) usedNames.add(superName);\n        }"
    },
    {
      "file": "src/core/lombok/eclipse/handlers/HandleSuperBuilder.java",
      "search": "java.util.Set<String> usedNames = gatherUsedTypeNames(job.typeParams, td);",
      "replace": "java.util.Set<String> usedNames = gatherUsedTypeNames(job.typeParams, td);\n        // Include superclass name to avoid generic name clashes with the super‑class, but only if it collides with our generic names.\n        if (td.superclass != null) {\n            char[][] superTokens = td.superclass.getTypeName();\n            if (superTokens != null && superTokens.length > 0 && superTokens[0] != null) {\n                String superName = new String(superTokens[0]);\n                if (\"C\".equals(superName) || \"B\".equals(superName)) usedNames.add(superName);\n            }\n        }"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 4: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java b/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java
index 0d327d5..20882df 100644
--- a/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java
@@ -252,6 +252,14 @@ public class HandleSuperBuilder extends EclipseAnnotationHandler<SuperBuilder> {
 		// the classname itself, or any member type name of the annotated class.
 		// For instance, if there are generics <B, B2, C> on the annotated class, use "C2" and "B3" for our builder.
 		java.util.Set<String> usedNames = gatherUsedTypeNames(job.typeParams, td);
+        // Include superclass name to avoid generic name clashes with the super‑class, but only if it collides with our generic names.
+        if (td.superclass != null) {
+            char[][] superTokens = td.superclass.getTypeName();
+            if (superTokens != null && superTokens.length > 0 && superTokens[0] != null) {
+                String superName = new String(superTokens[0]);
+                if ("C".equals(superName) || "B".equals(superName)) usedNames.add(superName);
+            }
+        }
 		classGenericName = generateNonclashingNameFor(classGenericName, usedNames);
 		builderGenericName = generateNonclashingNameFor(builderGenericName, usedNames);
 		
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 7418ac8..66a6cf9 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -228,6 +228,16 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		// the classname itself, or any member type name of the annotated class.
 		// For instance, if there are generics <B, B2, C> on the annotated class, use "C2" and "B3" for our builder.
 		java.util.HashSet<String> usedNames = gatherUsedTypeNames(job.typeParams, td);
+        // Include superclass name to avoid generic name clashes with the super‑class, but only if it collides with our generic names.
+        if (td.extending != null) {
+            String superName = null;
+            if (td.extending instanceof JCIdent) {
+                superName = ((JCIdent) td.extending).getName().toString();
+            } else if (td.extending instanceof JCFieldAccess) {
+                superName = ((JCFieldAccess) td.extending).getIdentifier().toString();
+            }
+            if ("C".equals(superName) || "B".equals(superName)) usedNames.add(superName);
+        }
 		classGenericName = generateNonclashingNameFor(classGenericName, usedNames);
 		builderGenericName = generateNonclashingNameFor(builderGenericName, usedNames);
```
</details>

### Repair Attempt 5 (`compile_passed`)
<details>
<summary><b>Attempt 5: User Prompt</b></summary>

```text
Your previous patch failed Stage-3 SWE-bench verification tests.
Previous patch that was evaluated:
```diff
diff --git a/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java b/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java
index 0d327d5..20882df 100644
--- a/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java
@@ -252,6 +252,14 @@ public class HandleSuperBuilder extends EclipseAnnotationHandler<SuperBuilder> {
 		// the classname itself, or any member type name of the annotated class.
 		// For instance, if there are generics <B, B2, C> on the annotated class, use "C2" and "B3" for our builder.
 		java.util.Set<String> usedNames = gatherUsedTypeNames(job.typeParams, td);
+        // Include superclass name to avoid generic name clashes with the super‑class, but only if it collides with our generic names.
+        if (td.superclass != null) {
+            char[][] superTokens = td.superclass.getTypeName();
+            if (superTokens != null && superTokens.length > 0 && superTokens[0] != null) {
+                String superName = new String(superTokens[0]);
+                if ("C".equals(superName) || "B".equals(superName)) usedNames.add(superName);
+            }
+        }
 		classGenericName = generateNonclashingNameFor(classGenericName, usedNames);
 		builderGenericName = generateNonclashingNameFor(builderGenericName, usedNames);
 		
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 7418ac8..66a6cf9 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -228,6 +228,16 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		// the classname itself, or any member type name of the annotated class.
 		// For instance, if there are generics <B, B2, C> on the annotated class, use "C2" and "B3" for our builder.
 		java.util.HashSet<String> usedNames = gatherUsedTypeNames(job.typeParams, td);
+        // Include superclass name to avoid generic name clashes with the super‑class, but only if it collides with our generic names.
+        if (td.extending != null) {
+            String superName = null;
+            if (td.extending instanceof JCIdent) {
+                superName = ((JCIdent) td.extending).getName().toString();
+            } else if (td.extending instanceof JCFieldAccess) {
+                superName = ((JCFieldAccess) td.extending).getIdentifier().toString();
+            }
+            if ("C".equals(superName) || "B".equals(superName)) usedNames.add(superName);
+        }
 		classGenericName = generateNonclashingNameFor(classGenericName, usedNames);
 		builderGenericName = generateNonclashingNameFor(builderGenericName, usedNames);
```
Verification feedback (sanitized):
```text
Stage-3 SWE-bench Verification Failed:
- Patch applied cleanly: Yes
- FAIL_TO_PASS: 0/1 passed
- PASS_TO_PASS: 282/311 passed
- Summary: Failed 1/1 FAIL_TO_PASS test(s)
- Failing FAIL_TO_PASS entries: javac-SuperBuilderNameClashes.java(lombok.transform.TestWithDelombok)
- Failing PASS_TO_PASS entries: javac-BuilderCustomName.java(lombok.transform.TestWithDelombok), javac-CheckerFrameworkSuperBuilder.java(lombok.transform.TestWithDelombok), javac-ConstructorsWithSuperBuilderDefaults.java(lombok.transform.TestWithDelombok), javac-JacksonizedSuperBuilderSimple.java(lombok.transform.TestWithDelombok), javac-JacksonizedSuperBuilderWithJsonDeserialize.java(lombok.transform.TestWithDelombok), javac-NullAnnotatedCheckerFrameworkSuperBuilder.java(lombok.transform.TestWithDelombok), javac-SuperBuilderAbstract.java(lombok.transform.TestWithDelombok), javac-SuperBuilderAbstractToBuilder.java(lombok.transform.TestWithDelombok), javac-SuperBuilderBasic.java(lombok.transform.TestWithDelombok), javac-SuperBuilderBasicToBuilder.java(lombok.transform.TestWithDelombok) (+19 more)
- Sanitized failure diagnostics:
      [junit] 40 ERROR cannot find symbol
      [junit] 32 ERROR cannot find symbol
      [junit] 14 ERROR cannot find symbol
```
Carefully re-read the Issue Description and diagnose why your previous patch failed these tests.
Keep any edits from your previous patch that are still required, add/revise edits for the remaining issue, and return a COMPLETE updated JSON `edits` list whose `search` blocks match verbatim against the ORIGINAL unpatched `base_commit` file contents (NOT against your previous patch).
```
</details>

<details>
<summary><b>Attempt 5: Raw LLM Response</b></summary>

```text
{
  "edits": [
    {
      "file": "src/core/lombok/javac/handlers/HandleSuperBuilder.java",
      "search": "java.util.HashSet<String> usedNames = gatherUsedTypeNames(job.typeParams, td);",
      "replace": "java.util.HashSet<String> usedNames = gatherUsedTypeNames(job.typeParams, td);\n        // Add superclass name to avoid generic name clashes with the super‑class.\n        if (td.extending != null) {\n            if (td.extending instanceof JCIdent) {\n                usedNames.add(((JCIdent) td.extending).getName().toString());\n            } else if (td.extending instanceof JCFieldAccess) {\n                usedNames.add(((JCFieldAccess) td.extending).getIdentifier().toString());\n            }\n        }"
    },
    {
      "file": "src/core/lombok/eclipse/handlers/HandleSuperBuilder.java",
      "search": "java.util.Set<String> usedNames = gatherUsedTypeNames(job.typeParams, td);",
      "replace": "java.util.Set<String> usedNames = gatherUsedTypeNames(job.typeParams, td);\n        // Add superclass name to avoid generic name clashes with the super‑class.\n        if (td.superclass != null) {\n            char[][] superTokens = td.superclass.getTypeName();\n            if (superTokens != null && superTokens.length > 0 && superTokens[0] != null) {\n                usedNames.add(new String(superTokens[0]));\n            }\n        }"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 5: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java b/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java
index 0d327d5..0775504 100644
--- a/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java
@@ -252,6 +252,13 @@ public class HandleSuperBuilder extends EclipseAnnotationHandler<SuperBuilder> {
 		// the classname itself, or any member type name of the annotated class.
 		// For instance, if there are generics <B, B2, C> on the annotated class, use "C2" and "B3" for our builder.
 		java.util.Set<String> usedNames = gatherUsedTypeNames(job.typeParams, td);
+        // Add superclass name to avoid generic name clashes with the super‑class.
+        if (td.superclass != null) {
+            char[][] superTokens = td.superclass.getTypeName();
+            if (superTokens != null && superTokens.length > 0 && superTokens[0] != null) {
+                usedNames.add(new String(superTokens[0]));
+            }
+        }
 		classGenericName = generateNonclashingNameFor(classGenericName, usedNames);
 		builderGenericName = generateNonclashingNameFor(builderGenericName, usedNames);
 		
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 7418ac8..e1b34b8 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -228,6 +228,14 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		// the classname itself, or any member type name of the annotated class.
 		// For instance, if there are generics <B, B2, C> on the annotated class, use "C2" and "B3" for our builder.
 		java.util.HashSet<String> usedNames = gatherUsedTypeNames(job.typeParams, td);
+        // Add superclass name to avoid generic name clashes with the super‑class.
+        if (td.extending != null) {
+            if (td.extending instanceof JCIdent) {
+                usedNames.add(((JCIdent) td.extending).getName().toString());
+            } else if (td.extending instanceof JCFieldAccess) {
+                usedNames.add(((JCFieldAccess) td.extending).getIdentifier().toString());
+            }
+        }
 		classGenericName = generateNonclashingNameFor(classGenericName, usedNames);
 		builderGenericName = generateNonclashingNameFor(builderGenericName, usedNames);
```
</details>

## Stage-3 Verification Attempts
| Verification Attempt | Feedback Mode | Applied | F2P | P2P | Resolved | Eval Latency |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `none (zero-oracle)` | ✅ Yes | 0/1 | 282/311 | ❌ No | 75.17s |
| 2 | `sanitized` | ✅ Yes | 0/1 | 282/311 | ❌ No | 74.64s |
| 3 | `sanitized` | ✅ Yes | 0/1 | 282/311 | ❌ No | 76.00s |

### Verification Attempt 1 (Failed)
- **Failure Reason:** Failed 1/1 FAIL_TO_PASS test(s)
<details>
<summary><b>Verification Attempt 1: Evaluated Patch</b></summary>

```diff
diff --git a/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java b/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java
index 0d327d5..4f31c6d 100644
--- a/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java
@@ -252,6 +252,13 @@ public class HandleSuperBuilder extends EclipseAnnotationHandler<SuperBuilder> {
 		// the classname itself, or any member type name of the annotated class.
 		// For instance, if there are generics <B, B2, C> on the annotated class, use "C2" and "B3" for our builder.
 		java.util.Set<String> usedNames = gatherUsedTypeNames(job.typeParams, td);
+        // Include superclass name to avoid generic name clashes with the super‑class.
+        if (td.superclass != null) {
+            char[][] superTokens = td.superclass.getTypeName();
+            if (superTokens != null && superTokens.length > 0 && superTokens[0] != null) {
+                usedNames.add(new String(superTokens[0]));
+            }
+        }
 		classGenericName = generateNonclashingNameFor(classGenericName, usedNames);
 		builderGenericName = generateNonclashingNameFor(builderGenericName, usedNames);
 		
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 7418ac8..a948fa5 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -228,6 +228,14 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		// the classname itself, or any member type name of the annotated class.
 		// For instance, if there are generics <B, B2, C> on the annotated class, use "C2" and "B3" for our builder.
 		java.util.HashSet<String> usedNames = gatherUsedTypeNames(job.typeParams, td);
+        // Include superclass name to avoid generic name clashes with the super‑class.
+        if (td.extending != null) {
+            if (td.extending instanceof JCIdent) {
+                usedNames.add(((JCIdent) td.extending).getName().toString());
+            } else if (td.extending instanceof JCFieldAccess) {
+                usedNames.add(((JCFieldAccess) td.extending).getIdentifier().toString());
+            }
+        }
 		classGenericName = generateNonclashingNameFor(classGenericName, usedNames);
 		builderGenericName = generateNonclashingNameFor(builderGenericName, usedNames);
```
</details>

### Verification Attempt 2 (Failed)
- **Failure Reason:** Failed 1/1 FAIL_TO_PASS test(s)
<details>
<summary><b>Verification Attempt 2: Feedback Sent to LLM</b></summary>

```text
Stage-3 SWE-bench Verification Failed:
- Patch applied cleanly: Yes
- FAIL_TO_PASS: 0/1 passed
- PASS_TO_PASS: 282/311 passed
- Summary: Failed 1/1 FAIL_TO_PASS test(s)
- Failing FAIL_TO_PASS entries: javac-SuperBuilderNameClashes.java(lombok.transform.TestWithDelombok)
- Failing PASS_TO_PASS entries: javac-BuilderCustomName.java(lombok.transform.TestWithDelombok), javac-CheckerFrameworkSuperBuilder.java(lombok.transform.TestWithDelombok), javac-ConstructorsWithSuperBuilderDefaults.java(lombok.transform.TestWithDelombok), javac-JacksonizedSuperBuilderSimple.java(lombok.transform.TestWithDelombok), javac-JacksonizedSuperBuilderWithJsonDeserialize.java(lombok.transform.TestWithDelombok), javac-NullAnnotatedCheckerFrameworkSuperBuilder.java(lombok.transform.TestWithDelombok), javac-SuperBuilderAbstract.java(lombok.transform.TestWithDelombok), javac-SuperBuilderAbstractToBuilder.java(lombok.transform.TestWithDelombok), javac-SuperBuilderBasic.java(lombok.transform.TestWithDelombok), javac-SuperBuilderBasicToBuilder.java(lombok.transform.TestWithDelombok) (+19 more)
- Sanitized failure diagnostics:
      [junit] 40 ERROR cannot find symbol
      [junit] 32 ERROR cannot find symbol
      [junit] 14 ERROR cannot find symbol
```
</details>

<details>
<summary><b>Verification Attempt 2: Evaluated Patch</b></summary>

```diff
diff --git a/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java b/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java
index 0d327d5..20882df 100644
--- a/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java
@@ -252,6 +252,14 @@ public class HandleSuperBuilder extends EclipseAnnotationHandler<SuperBuilder> {
 		// the classname itself, or any member type name of the annotated class.
 		// For instance, if there are generics <B, B2, C> on the annotated class, use "C2" and "B3" for our builder.
 		java.util.Set<String> usedNames = gatherUsedTypeNames(job.typeParams, td);
+        // Include superclass name to avoid generic name clashes with the super‑class, but only if it collides with our generic names.
+        if (td.superclass != null) {
+            char[][] superTokens = td.superclass.getTypeName();
+            if (superTokens != null && superTokens.length > 0 && superTokens[0] != null) {
+                String superName = new String(superTokens[0]);
+                if ("C".equals(superName) || "B".equals(superName)) usedNames.add(superName);
+            }
+        }
 		classGenericName = generateNonclashingNameFor(classGenericName, usedNames);
 		builderGenericName = generateNonclashingNameFor(builderGenericName, usedNames);
 		
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 7418ac8..66a6cf9 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -228,6 +228,16 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		// the classname itself, or any member type name of the annotated class.
 		// For instance, if there are generics <B, B2, C> on the annotated class, use "C2" and "B3" for our builder.
 		java.util.HashSet<String> usedNames = gatherUsedTypeNames(job.typeParams, td);
+        // Include superclass name to avoid generic name clashes with the super‑class, but only if it collides with our generic names.
+        if (td.extending != null) {
+            String superName = null;
+            if (td.extending instanceof JCIdent) {
+                superName = ((JCIdent) td.extending).getName().toString();
+            } else if (td.extending instanceof JCFieldAccess) {
+                superName = ((JCFieldAccess) td.extending).getIdentifier().toString();
+            }
+            if ("C".equals(superName) || "B".equals(superName)) usedNames.add(superName);
+        }
 		classGenericName = generateNonclashingNameFor(classGenericName, usedNames);
 		builderGenericName = generateNonclashingNameFor(builderGenericName, usedNames);
```
</details>

### Verification Attempt 3 (Failed)
- **Failure Reason:** Failed 1/1 FAIL_TO_PASS test(s)
<details>
<summary><b>Verification Attempt 3: Feedback Sent to LLM</b></summary>

```text
Stage-3 SWE-bench Verification Failed:
- Patch applied cleanly: Yes
- FAIL_TO_PASS: 0/1 passed
- PASS_TO_PASS: 282/311 passed
- Summary: Failed 1/1 FAIL_TO_PASS test(s)
- Failing FAIL_TO_PASS entries: javac-SuperBuilderNameClashes.java(lombok.transform.TestWithDelombok)
- Failing PASS_TO_PASS entries: javac-BuilderCustomName.java(lombok.transform.TestWithDelombok), javac-CheckerFrameworkSuperBuilder.java(lombok.transform.TestWithDelombok), javac-ConstructorsWithSuperBuilderDefaults.java(lombok.transform.TestWithDelombok), javac-JacksonizedSuperBuilderSimple.java(lombok.transform.TestWithDelombok), javac-JacksonizedSuperBuilderWithJsonDeserialize.java(lombok.transform.TestWithDelombok), javac-NullAnnotatedCheckerFrameworkSuperBuilder.java(lombok.transform.TestWithDelombok), javac-SuperBuilderAbstract.java(lombok.transform.TestWithDelombok), javac-SuperBuilderAbstractToBuilder.java(lombok.transform.TestWithDelombok), javac-SuperBuilderBasic.java(lombok.transform.TestWithDelombok), javac-SuperBuilderBasicToBuilder.java(lombok.transform.TestWithDelombok) (+19 more)
- Sanitized failure diagnostics:
      [junit] 40 ERROR cannot find symbol
      [junit] 32 ERROR cannot find symbol
      [junit] 14 ERROR cannot find symbol
```
</details>

<details>
<summary><b>Verification Attempt 3: Evaluated Patch</b></summary>

```diff
diff --git a/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java b/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java
index 0d327d5..0775504 100644
--- a/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java
@@ -252,6 +252,13 @@ public class HandleSuperBuilder extends EclipseAnnotationHandler<SuperBuilder> {
 		// the classname itself, or any member type name of the annotated class.
 		// For instance, if there are generics <B, B2, C> on the annotated class, use "C2" and "B3" for our builder.
 		java.util.Set<String> usedNames = gatherUsedTypeNames(job.typeParams, td);
+        // Add superclass name to avoid generic name clashes with the super‑class.
+        if (td.superclass != null) {
+            char[][] superTokens = td.superclass.getTypeName();
+            if (superTokens != null && superTokens.length > 0 && superTokens[0] != null) {
+                usedNames.add(new String(superTokens[0]));
+            }
+        }
 		classGenericName = generateNonclashingNameFor(classGenericName, usedNames);
 		builderGenericName = generateNonclashingNameFor(builderGenericName, usedNames);
 		
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 7418ac8..e1b34b8 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -228,6 +228,14 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		// the classname itself, or any member type name of the annotated class.
 		// For instance, if there are generics <B, B2, C> on the annotated class, use "C2" and "B3" for our builder.
 		java.util.HashSet<String> usedNames = gatherUsedTypeNames(job.typeParams, td);
+        // Add superclass name to avoid generic name clashes with the super‑class.
+        if (td.extending != null) {
+            if (td.extending instanceof JCIdent) {
+                usedNames.add(((JCIdent) td.extending).getName().toString());
+            } else if (td.extending instanceof JCFieldAccess) {
+                usedNames.add(((JCFieldAccess) td.extending).getIdentifier().toString());
+            }
+        }
 		classGenericName = generateNonclashingNameFor(classGenericName, usedNames);
 		builderGenericName = generateNonclashingNameFor(builderGenericName, usedNames);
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
   - CRITICAL CROSS-FILE CHECK: Whenever sootup_hierarchy (`Declaring outer files/classes:`), sootup_find_invocations (`Containers summary:` / `Container sites overview:`), or sootup_find_allocations reports companion outer files besides the first file you read, you MUST inspect those companion containers using `read_source_file` or `sootup_inspect_method`. In particular, do NOT dismiss a companion container listed under a matching `signature_filter` overload without verifying the actual reported line(s) / method body (e.g., via `sootup_inspect_method` with `include_inner=true` or `read_source_file` at the exact reported line). Do NOT stop after finding a defect in one file when other containers share the same faulty pattern. Do NOT exclude sibling or companion classes that repeat the same faulty pattern or invoke the same callee/API overload simply because the issue report only showed one example class or type; verify whether the actual argument or logic at the shared call truly differs before excluding them (for example, if a companion validates or converts a value locally yet still passes the original raw/unconverted value into the shared call, it is still affected). Conversely, exclude unrelated files once verified.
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
### Base Commit: f090e50d0d5d75c121b6170927b1e776160eb37d
### Bytecode Analysis Scope: Pre-loaded in active SootUp MCP session (all application modules & dependencies ready; pass FQCN or simple class names directly)

### Problem Statement:
[BUG] @SuperBuilder compilation issue
**Describe the bug**

I faced strange issue when Lombok failed to compile the code with the error: "The constructor B(A.ABuilder<capture#1-of ?,capture#2-of ?>) is undefined"

**To Reproduce**

```
@SuperBuilder
class A extends B {}

@SuperBuilder
@Getter
class B {
	private final int a ;
}
```

However if I rename B to B1 then everything works correctly:

```
@SuperBuilder
class A extends B1 {}

@SuperBuilder
@Getter
class B1 {
	private final int a ;
}
```

**Expected behavior**

Lombok should work without compilation errors.

**Version info (please complete the following information):**
 - Lombok version: 1.18.20
 - Platform JDK 18.0.1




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
