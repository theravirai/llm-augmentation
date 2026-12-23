# Fault Localization Report: `projectlombok__lombok-3571`

**Condition:** C  
**Model:** gpt-oss-120b  
**Target Commit:** `55f3a02909957f97c2496ef25135857bf27cdd36` ([review] Split off POJOs modelling XML tags into its own package) [Verified Faulty Base Commit]  
**Compilation Status:** OK  
**Exact File Match:** ❌ No  
**All Files + Fault Region (Method or ≤25L):** ❌ No  

## RQ1: Localization Accuracy
| Metric | Value |
| :--- | :--- |
| File Recall | 0.0% |
| File Precision | 0.0% |
| File F1-Score | 0.0% |
| Method Hit | ❌ No (None) |
| Min Line Proximity | N/A |
| All Files + Fault Region (Method or ≤25L) | ❌ No |

### File Identification Details
- **Gold Files (4):** `src/core/lombok/eclipse/EclipseNode.java, src/core/lombok/javac/JavacNode.java, src/core/lombok/eclipse/handlers/EclipseHandlerUtil.java, src/core/lombok/javac/handlers/JavacHandlerUtil.java`
- **Predicted Files (2):** `src/core/lombok/javac/handlers/HandleBuilder.java, src/core/lombok/eclipse/handlers/HandleBuilder.java`
- **Matched Files (0):** `None`
- **Missed Files (4):** `src/core/lombok/eclipse/EclipseNode.java, src/core/lombok/javac/handlers/JavacHandlerUtil.java, src/core/lombok/javac/JavacNode.java, src/core/lombok/eclipse/handlers/EclipseHandlerUtil.java`
- **Spurious Files (1):** `src/core/lombok/eclipse/handlers/HandleBuilder.java`

## RQ2: Efficiency & Cost
| Metric | Value |
| :--- | :--- |
| Tool Calls Count | 23 (20 Source, 3 SootUp MCP) |
| Prompt Tokens | 280723 |
| Completion Tokens | 3248 |
| Total Tokens | 283971 |
| Execution Latency | 58.80s |

## RQ1b: Downstream Patch Synthesis & SWE-bench Verification
| Metric | Value |
| :--- | :--- |
| Patch Generated | ✅ Yes (4 attempt(s)) |
| Container Compile / Style Check | ✅ Passed |
| Verification Attempts | 3 (feedback: `sanitized`) |
| Initial SWE-bench Resolved (Pass@1) | ❌ No (0/2 F2P) |
| Patch Applied cleanly | ✅ Yes |
| FAIL_TO_PASS | 0/2 |
| PASS_TO_PASS | 2/2 |
| SWE-bench Resolved | ❌ No |
| Resolution Notes | Failed 2/2 FAIL_TO_PASS test(s) |
| Repair Tokens | 48465 |
| Repair Latency | 186.95s |
| Verification Latency | 230.74s |

## Step-by-Step Tool Execution Trace
| Step | Tool Type | Tool Name | Arguments | Output Preview |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Source Tool | `search_source_code` | `{"query": "@Builder", "path": "", "file_pattern": "*.java", "max_results": 20}` | === Search Results for '@Builder' (20 matches) === src/core/lombok/Builder.java:32: * that contai... |
| 2 | Source Tool | `search_source_code` | `{"query": "record", "path": "src", "file_pattern": "*.java", "max_results": 20}` | === Search Results for 'record' (20 matches) === src/eclipseAgent/lombok/eclipse/agent/PatchValEc... |
| 3 | Source Tool | `search_source_code` | `{"query": "BuilderProcessor", "path": "src", "file_pattern": "*.java", "max_r...` | No matches found for query 'BuilderProcessor' under 'src' across *.java files in src. |
| 4 | Source Tool | `search_source_code` | `{"query": "class Builder", "path": "src", "file_pattern": "*.java", "max_resu...` | === Search Results for 'class Builder' (4 matches) === src/core/lombok/javac/handlers/HandleBuild... |
| 5 | SootUp MCP | `sootup_hierarchy` | `{"target_class": "HandleBuilder", "target_method": "handle"}` | === CLASS HIERARCHY FACT === Target: lombok.javac.handlers.HandleBuilder Method Override Filter: ... |
| 6 | Source Tool | `search_source_code` | `{"query": "record", "path": "src/core/lombok/javac/handlers/HandleBuilder.jav...` | === Search Results for 'record' (4 matches) === src/core/lombok/javac/handlers/HandleBuilder.java... |
| 7 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleBuilder.java", "start_lin...` | === File: src/core/lombok/javac/handlers/HandleBuilder.java (Lines 250-340 of 1023) ===  250 \| 	... |
| 8 | Source Tool | `search_source_code` | `{"query": "builderClassName", "path": "src/core/lombok/javac/handlers/HandleB...` | === Search Results for 'builderClassName' (20 matches) === src/core/lombok/javac/handlers/HandleB... |
| 9 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleBuilder.java", "start_lin...` | === File: src/core/lombok/javac/handlers/HandleBuilder.java (Lines 540-620 of 1023) ===  540 \| 	... |
| 10 | Source Tool | `search_source_code` | `{"query": "generateBuilder", "path": "src/core/lombok/javac/handlers/HandleBu...` | === Search Results for 'generateBuilder' (10 matches) === src/core/lombok/javac/handlers/HandleBu... |
| 11 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleBuilder.java", "start_lin...` | === File: src/core/lombok/javac/handlers/HandleBuilder.java (Lines 850-940 of 1023) ===  850 \| 	... |
| 12 | Source Tool | `search_source_code` | `{"query": "builderType", "path": "src/core/lombok/javac/handlers/HandleBuilde...` | === Search Results for 'builderType' (20 matches) === src/core/lombok/javac/handlers/HandleBuilde... |
| 13 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleBuilder.java", "start_lin...` | === File: src/core/lombok/javac/handlers/HandleBuilder.java (Lines 430-470 of 1023) ===  430 \| 	... |
| 14 | Source Tool | `search_source_code` | `{"query": "makeBuilderClass", "path": "src/core/lombok/javac/handlers/HandleB...` | === Search Results for 'makeBuilderClass' (2 matches) === src/core/lombok/javac/handlers/HandleBu... |
| 15 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleBuilder.java", "start_lin...` | === File: src/core/lombok/javac/handlers/HandleBuilder.java (Lines 940-1010 of 1023) ===  940 \| ... |
| 16 | Source Tool | `search_source_code` | `{"query": "isRecord(parent)", "path": "src/core/lombok/eclipse/handlers/Handl...` | === Search Results for 'isRecord(parent)' (2 matches) === src/core/lombok/eclipse/handlers/Handle... |
| 17 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/eclipse/handlers/HandleBuilder.java", "start_l...` | === File: src/core/lombok/eclipse/handlers/HandleBuilder.java (Lines 300-380 of 1145) ===  300 \|... |
| 18 | Source Tool | `search_source_code` | `{"query": "copyTypeParams()", "path": "src/core/lombok/javac/handlers/HandleB...` | === Search Results for 'copyTypeParams()' (3 matches) === src/core/lombok/javac/handlers/HandleBu... |
| 19 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleBuilder.java", "start_lin...` | === File: src/core/lombok/javac/handlers/HandleBuilder.java (Lines 150-190 of 1023) ===  150 \| 	... |
| 20 | Source Tool | `search_source_code` | `{"query": "copyTypeParams(", "path": "src/core/lombok/javac", "file_pattern":...` | === Search Results for 'copyTypeParams(' (10 matches) === src/core/lombok/javac/handlers/JavacHan... |
| 21 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/JavacHandlerUtil.java", "start_...` | === File: src/core/lombok/javac/handlers/JavacHandlerUtil.java (Lines 1990-2020 of 2470) === 1990... |
| 22 | SootUp MCP | `sootup_find_invocations` | `{"target_class": "HandleBuilder", "target_method": "handle"}` | === INVOCATION SITE FACT === Target Method: HandleBuilder.handle Total Matches: 1 across 1 declar... |
| 23 | SootUp MCP | `sootup_find_invocations` | `{"target_class": "HandleBuilder", "target_method": "handle"}` | === INVOCATION SITE FACT === Target Method: HandleBuilder.handle Total Matches: 1 across 1 declar... |

## LLM Model Final Diagnosis
```json
It shows same; Eclipse handler maybe not invoked? Might be separate registration. But fine.

Thus cross-file verification shows only HandlerLibrary.

Thus final diagnosis includes those two files.


{
  "localized_files": [
    "src/core/lombok/javac/handlers/HandleBuilder.java",
    "src/core/lombok/eclipse/handlers/HandleBuilder.java"
  ],
  "localized_classes": [
    "lombok.javac.handlers.HandleBuilder",
    "lombok.eclipse.handlers.HandleBuilder"
  ],
  "localized_methods": [
    "lombok.javac.handlers.HandleBuilder.handle",
    "lombok.eclipse.handlers.HandleBuilder.handle"
  ],
  "localized_lines": {
    "src/core/lombok/javac/handlers/HandleBuilder.java": [304, 305, 306, 319, 320, 321, 333, 334, 335],
    "src/core/lombok/eclipse/handlers/HandleBuilder.java": [363, 364, 378, 379]
  },
  "root_cause_explanation": "When @Builder is applied to a nested record inside a generic outer class, the builder handler treats the record like a normal class. In both the Javac and Eclipse handlers the code unconditionally copies the enclosing class's type parameters to the builder job (`job.typeParams = job.builderTypeParams = td.typarams` / `td.typeParameters`). For a record, `td` refers to the *enclosing* generic class, not the record itself, so the generated builder class incorrectly receives those type parameters. Records are implicitly static and must not capture outer generic parameters, causing the generated builder to be generic and the compiler to emit `non-static type variable T cannot be referenced from a static context`. The fix is to skip assigning type parameters when `isRecord(parent)` is true (i.e., use an empty type‑parameter list for the builder)."
}
```

## Stage-2 Repair Attempts
| Attempt | Verification Round | Status | Compile Check | Tokens | Latency |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 1 | `compile_failed` | ❌ Failed | 10138 | 49.34s |
| 2 | 1 | `compile_passed` | ✅ Passed | 11040 | 58.27s |
| 3 | 2 | `compile_passed` | ✅ Passed | 12788 | 43.47s |
| 4 | 3 | `compile_passed` | ✅ Passed | 14499 | 35.75s |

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

### Repair Attempt 1 (`compile_failed`)
<details>
<summary><b>Attempt 1: User Prompt</b></summary>

```text
### Target Repository: projectlombok/lombok
### Issue Description:
[BUG] @Builder requires nested record to be explicitly static when enclosing class is parametrized
**Describe the bug**

When a nested record is annotated with `@Builder`, and the enclosing class is parametrized with generics, compilation fails with `non-static type variable T cannot be referenced from a static context`. Apparently, generated builder is wrongly parametrized with enclosing class generics. 

Once the record is explicitly marked as `static`, issue is resolved and compilation succeeds.

**To Reproduce**
Can be reproduced on this minimal sample:
```
public class Reproducer<T> {

    @Builder
    record NestedRecord(String value) {

    }
}
```

**Expected behavior**
No need to explicitly mark records as static as they are such by the definition.

**Version info:**
 - 1.18.24
 - javac 17.0.4.1

**Additional context**
Similar to #3140, but we have this reproduced on `1.18.24`.



### Stage-1 Fault Localization (Condition C):
- Localized files: ['src/core/lombok/javac/handlers/HandleBuilder.java', 'src/core/lombok/eclipse/handlers/HandleBuilder.java']
- Localized methods: ['lombok.javac.handlers.HandleBuilder.handle', 'lombok.eclipse.handlers.HandleBuilder.handle']
- Diagnosis summary: When @Builder is applied to a nested record inside a generic outer class, the builder handler treats the record like a normal class. In both the Javac and Eclipse handlers the code unconditionally copies the enclosing class's type parameters to the builder job (`job.typeParams = job.builderTypeParams = td.typarams` / `td.typeParameters`). For a record, `td` refers to the *enclosing* generic class, not the record itself, so the generated builder class incorrectly receives those type parameters. Records are implicitly static and must not capture outer generic parameters, causing the generated builder to be generic and the compiler to emit `non-static type variable T cannot be referenced from a static context`. The fix is to skip assigning type parameters when `isRecord(parent)` is true (i.e., use an empty type‑parameter list for the builder).

### Source Code (strictly scoped to localized files):
### File: `src/core/lombok/javac/handlers/HandleBuilder.java` (localized lines: [304, 305, 306, 319, 320, 321, 333, 334, 335])
Localized line anchors:
- Line 304: `buildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, td.typarams);`
- Line 305: `job.typeParams = job.builderTypeParams = td.typarams;`
- Line 306: `buildMethodThrownExceptions = List.nil();`
- Line 319: `job.typeParams = job.builderTypeParams = td.typarams;`
- Line 320: `buildMethodReturnType = job.createBuilderParentTypeReference();`
- Line 321: `buildMethodThrownExceptions = jmd.thrown;`
- Line 333: `job.typeParams = job.builderTypeParams = jmd.typarams;`
- Line 334: `buildMethodThrownExceptions = jmd.thrown;`
- Line 335: `nameOfBuilderMethod = jmd.name;`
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
import com.sun.tools.javac.tree.JCTree.JCExpression;
import com.sun.tools.javac.tree.JCTree.JCFieldAccess;
import com.sun.tools.javac.tree.JCTree.JCIdent;
import com.sun.tools.javac.tree.JCTree.JCIf;
import com.sun.tools.javac.tree.JCTree.JCLiteral;
import com.sun.tools.javac.tree.JCTree.JCMethodDecl;
import com.sun.tools.javac.tree.JCTree.JCMethodInvocation;

// --- Lines 194-445 ---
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
					JCMethodDecl md = generateDefaultProvider(bfd.nameOfDefaultProvider, fieldNode, td.typarams, job);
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
					}
					
					if (pos == -1 || tpOnType.size() <= pos) {
						annotationNode.addError("@Builder(toBuilder=true) requires that each type parameter on the static method is part of the typeargs of the return value. Type parameter " + tp.name + " is not part of the return type.");
						return;
					}
					typeArgsForToBuilder.add(tpOnType.get(pos).name);
				}
			}
		} else {
			annotationNode.addError(BUILDER_NODE_NOT_SUPPORTED_ERR);
			return;
		}
		
		if (fillParametersFrom != null) {
			for (JavacNode param : fillParametersFrom.down()) {
				if (param.getKind() != Kind.ARGUMENT) continue;
				BuilderFieldData bfd = new BuilderFieldData();
				
				JCVariableDecl raw = (JCVariableDecl) param.get();
				bfd.name = raw.name;
				bfd.builderFieldName = bfd.name;
				bfd.rawName = raw.name;
				bfd.annotations = findCopyableAnnotations(param);
				bfd.type = raw.vartype;
				bfd.singularData = getSingularData(param, annInstance.setterPrefix());
				bfd.originalFieldNode = param;
				addObtainVia(bfd, param);
				job.builderFields.add(bfd);
			}
		}
		
		job.builderType = findInnerClass(job.parentType, job.builderClassName);
		if (job.builderType == null) {
			job.builderType = makeBuilderClass(job);
			recursiveSetGeneratedBy(job.builderType.get(), annotationNode);
		} else {
			JCClassDecl builderTypeDeclaration = (JCClassDecl) job.builderType.get();
			if (job.isStatic && !builderTypeDeclaration.getModifiers().getFlags().contains(Modifier.STATIC)) {
				annotationNode.addError("Existing Builder must be a static inner class.");
				return;
			} else if (!job.isStatic && builderTypeDeclaration.getModifiers().getFlags().contains(Modifier.STATIC)) {
				annotationNode.addError("Existing Builder must be a non-static inner class.");
				return;
			}
			sanityCheckForMethodGeneratingAnnotationsOnBuilderClass(job.builderType, annotationNode);
```

### File: `src/core/lombok/eclipse/handlers/HandleBuilder.java` (localized lines: [363, 364, 378, 379])
Localized line anchors:
- Line 363: `job.typeParams = job.builderTypeParams = td.typeParameters;`
- Line 364: `buildMethodReturnType = job.createBuilderParentTypeReference();`
- Line 378: `job.typeParams = job.builderTypeParams = td.typeParameters;`
- Line 379: `buildMethodReturnType = job.createBuilderParentTypeReference();`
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

import static lombok.core.handlers.HandlerUtil.*;
import static lombok.eclipse.Eclipse.*;
import static lombok.eclipse.handlers.EclipseHandlerUtil.*;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.List;

import org.eclipse.jdt.internal.compiler.ast.ASTNode;
import org.eclipse.jdt.internal.compiler.ast.AbstractMethodDeclaration;
import org.eclipse.jdt.internal.compiler.ast.AbstractVariableDeclaration;
import org.eclipse.jdt.internal.compiler.ast.AllocationExpression;
import org.eclipse.jdt.internal.compiler.ast.Annotation;
import org.eclipse.jdt.internal.compiler.ast.Argument;
import org.eclipse.jdt.internal.compiler.ast.ArrayAllocationExpression;
import org.eclipse.jdt.internal.compiler.ast.ArrayInitializer;
import org.eclipse.jdt.internal.compiler.ast.Assignment;
import org.eclipse.jdt.internal.compiler.ast.CompilationUnitDeclaration;
import org.eclipse.jdt.internal.compiler.ast.ConstructorDeclaration;
import org.eclipse.jdt.internal.compiler.ast.EqualExpression;
import org.eclipse.jdt.internal.compiler.ast.Expression;

// --- Lines 253-489 ---
	private static final char[] prefixWith(char[] prefix, char[] name) {
		char[] out = new char[prefix.length + name.length];
		System.arraycopy(prefix, 0, out, 0, prefix.length);
		System.arraycopy(name, 0, out, prefix.length, name.length);
		return out;
	}
	
	@Override public void handle(AnnotationValues<Builder> annotation, Annotation ast, EclipseNode annotationNode) {
		final String BUILDER_NODE_NOT_SUPPORTED_ERR = "@Builder is only supported on classes, records, constructors, and methods.";
		
		handleFlagUsage(annotationNode, ConfigurationKeys.BUILDER_FLAG_USAGE, "@Builder");
		BuilderJob job = new BuilderJob();
		job.sourceNode = annotationNode;
		job.source = ast;
		job.checkerFramework = getCheckerFrameworkVersion(annotationNode);
		job.isStatic = true;
		
		Builder annInstance = annotation.getInstance();
		job.init(annotation, annInstance, annotationNode);
		List<char[]> typeArgsForToBuilder = null;
		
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
		TypeReference[] buildMethodThrownExceptions;
		char[] nameOfBuilderMethod;
		
		EclipseNode fillParametersFrom = parent.get() instanceof AbstractMethodDeclaration ? parent : null;
		boolean addCleaning = false;
		
		List<EclipseNode> nonFinalNonDefaultedFields = null;
		
		if (!isStaticAllowed(upToTypeNode(parent))) {
			annotationNode.addError("@Builder is not supported on non-static nested classes.");
			return;
		}
		
		if (parent.get() instanceof TypeDeclaration) {
			if (!isClass(parent) && !isRecord(parent)) {
				annotationNode.addError(BUILDER_NODE_NOT_SUPPORTED_ERR);
				return;
			}
			
			job.parentType = parent;
			TypeDeclaration td = (TypeDeclaration) parent.get();
			
			List<EclipseNode> allFields = new ArrayList<EclipseNode>();
			boolean valuePresent = (hasAnnotation(lombok.Value.class, parent) || hasAnnotation("lombok.experimental.Value", parent));
			for (EclipseNode fieldNode : HandleConstructor.findAllFields(parent, true)) {
				FieldDeclaration fd = (FieldDeclaration) fieldNode.get();
				EclipseNode isDefault = findAnnotation(Builder.Default.class, fieldNode);
				boolean isFinal = ((fd.modifiers & ClassFileConstants.AccFinal) != 0) || (valuePresent && !hasAnnotation(NonFinal.class, fieldNode));
				
				BuilderFieldData bfd = new BuilderFieldData();
				bfd.rawName = fieldNode.getName().toCharArray();
				bfd.name = removePrefixFromField(fieldNode);
				bfd.builderFieldName = bfd.name;
				bfd.annotations = copyAnnotations(fd, findCopyableAnnotations(fieldNode));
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
					
					MethodDeclaration md = generateDefaultProvider(bfd.nameOfDefaultProvider, td.typeParameters, fieldNode, ast);
					if (md != null) injectMethod(parent, md);
				}
				addObtainVia(bfd, fieldNode);
				job.builderFields.add(bfd);
				allFields.add(fieldNode);
			}
			
			if (!isRecord(parent)) {
				// Records ship with a canonical constructor that acts as @AllArgsConstructor - just use that one.
				
				handleConstructor.generateConstructor(parent, AccessLevel.PACKAGE, allFields, false, null, SkipIfConstructorExists.I_AM_BUILDER,
					Collections.<Annotation>emptyList(), annotationNode);
			}
			
			job.typeParams = job.builderTypeParams = td.typeParameters;
			buildMethodReturnType = job.createBuilderParentTypeReference();
			buildMethodThrownExceptions = null;
			nameOfBuilderMethod = null;
			job.setBuilderClassName(job.replaceBuilderClassName(td.name));
			if (!checkName("builderClassName", job.builderClassName, annotationNode)) return;
		} else if (parent.get() instanceof ConstructorDeclaration) {
			ConstructorDeclaration cd = (ConstructorDeclaration) parent.get();
			if (cd.typeParameters != null && cd.typeParameters.length > 0) {
				annotationNode.addError("@Builder is not supported on constructors with constructor type parameters.");
				return;
			}
			
			job.parentType = parent.up();
			TypeDeclaration td = (TypeDeclaration) job.parentType.get();
			job.typeParams = job.builderTypeParams = td.typeParameters;
			buildMethodReturnType = job.createBuilderParentTypeReference();
			buildMethodThrownExceptions = cd.thrownExceptions;
			nameOfBuilderMethod = null;
			job.setBuilderClassName(job.replaceBuilderClassName(cd.selector));
			if (!checkName("builderClassName", job.builderClassName, annotationNode)) return;
		} else if (parent.get() instanceof MethodDeclaration) {
			MethodDeclaration md = (MethodDeclaration) parent.get();
			job.parentType = parent.up();
			job.isStatic = md.isStatic();
			
			if (job.toBuilder) {
				char[] token;
				char[][] pkg = null;
				if (md.returnType.dimensions() > 0) {
					annotationNode.addError(TO_BUILDER_NOT_SUPPORTED);
					return;
				}
				
				if (md.returnType instanceof SingleTypeReference) {
					token = ((SingleTypeReference) md.returnType).token;
				} else if (md.returnType instanceof QualifiedTypeReference) {
					pkg = ((QualifiedTypeReference) md.returnType).tokens;
					token = pkg[pkg.length];
					char[][] pkg_ = new char[pkg.length - 1][];
					System.arraycopy(pkg, 0, pkg_, 0, pkg_.length);
					pkg = pkg_;
				} else {
					annotationNode.addError(TO_BUILDER_NOT_SUPPORTED);
					return;
				}
				
				if (pkg != null && !equals(parent.getPackageDeclaration(), pkg)) {
					annotationNode.addError(TO_BUILDER_NOT_SUPPORTED);
					return;
				}
				
				if (job.parentType == null || !equals(job.parentType.getName(), token)) {
					annotationNode.addError(TO_BUILDER_NOT_SUPPORTED);
					return;
				}
				
				TypeParameter[] tpOnType = ((TypeDeclaration) job.parentType.get()).typeParameters;
				TypeParameter[] tpOnMethod = md.typeParameters;
				TypeReference[][] tpOnRet_ = null;
				if (md.returnType instanceof ParameterizedSingleTypeReference) {
					tpOnRet_ = new TypeReference[1][];
					tpOnRet_[0] = ((ParameterizedSingleTypeReference) md.returnType).typeArguments;
				} else if (md.returnType instanceof ParameterizedQualifiedTypeReference) {
					tpOnRet_ = ((ParameterizedQualifiedTypeReference) md.returnType).typeArguments;
				}
				
				if (tpOnRet_ != null) for (int i = 0; i < tpOnRet_.length - 1; i++) {
					if (tpOnRet_[i] != null && tpOnRet_[i].length > 0) {
						annotationNode.addError("@Builder(toBuilder=true) is not supported if returning a type with generics applied to an intermediate.");
						return;
					}
				}
				TypeReference[] tpOnRet = tpOnRet_ == null ? null : tpOnRet_[tpOnRet_.length - 1];
				typeArgsForToBuilder = new ArrayList<char[]>();
				
				// Every typearg on this method needs to be found in the return type, but the reverse is not true.
				// We also need to 'map' them.
				
				
				if (tpOnMethod != null) for (TypeParameter onMethod : tpOnMethod) {
					int pos = -1;
					if (tpOnRet != null) for (int i = 0; i < tpOnRet.length; i++) {
						if (tpOnRet[i].getClass() != SingleTypeReference.class) continue;
						if (!Arrays.equals(((SingleTypeReference) tpOnRet[i]).token, onMethod.name)) continue;
						pos = i;
					}
					if (pos == -1 || tpOnType == null || tpOnType.length <= pos) {
						annotationNode.addError("@Builder(toBuilder=true) requires that each type parameter on the static method is part of the typeargs of the return value. Type parameter " + new String(onMethod.name) + " is not part of the return type.");
						return;
					}
					
					typeArgsForToBuilder.add(tpOnType[pos].name);
				}
			}
			
			job.typeParams = job.builderTypeParams = md.typeParameters;
			buildMethodReturnType = copyType(md.returnType, ast);
			buildMethodThrownExceptions = md.thrownExceptions;
			nameOfBuilderMethod = md.selector;
			if (job.builderClassName.indexOf('*') > -1) {
				char[] token = returnTypeToBuilderClassName(annotationNode, md, job.typeParams);
				if (token == null) return; // should not happen.
				job.setBuilderClassName(job.replaceBuilderClassName(token));
				if (!checkName("builderClassName", job.builderClassName, annotationNode)) return;
			}
		} else {
			annotationNode.addError(BUILDER_NODE_NOT_SUPPORTED_ERR);
			return;
		}
		
		if (fillParametersFrom != null) {
			for (EclipseNode param : fillParametersFrom.down()) {
				if (param.getKind() != Kind.ARGUMENT) continue;
				BuilderFieldData bfd = new BuilderFieldData();
				Argument arg = (Argument) param.get();
				
				Annotation[] copyableAnnotations = findCopyableAnnotations(param);
				
				bfd.rawName = arg.name;
				bfd.name = arg.name;
				bfd.builderFieldName = bfd.name;
				bfd.annotations = copyAnnotations(arg, copyableAnnotations);
				bfd.type = arg.type;
				bfd.singularData = getSingularData(param, ast, annInstance.setterPrefix());
				bfd.originalFieldNode = param;
				addObtainVia(bfd, param);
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
      "search": "buildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, td.typarams);\n\t\t\tjob.typeParams = job.builderTypeParams = td.typarams;\n\t\t\tbuildMethodThrownExceptions = List.nil();",
      "replace": "if (isRecord(parent)) {\n\t\t\t\tbuildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, List.nil());\n\t\t\t\tjob.typeParams = job.builderTypeParams = List.nil();\n\t\t\t} else {\n\t\t\t\tbuildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, td.typarams);\n\t\t\t\tjob.typeParams = job.builderTypeParams = td.typarams;\n\t\t\t}\n\t\t\tbuildMethodThrownExceptions = List.nil();"
    },
    {
      "file": "src/core/lombok/javac/handlers/HandleBuilder.java",
      "search": "job.typeParams = job.builderTypeParams = td.typarams;\n\t\t\tbuildMethodReturnType = job.createBuilderParentTypeReference();\n\t\t\tbuildMethodThrownExceptions = jmd.thrown;",
      "replace": "if (isRecord(parent)) {\n\t\t\t\tjob.typeParams = job.builderTypeParams = List.nil();\n\t\t\t} else {\n\t\t\t\tjob.typeParams = job.builderTypeParams = td.typarams;\n\t\t\t}\n\t\t\tbuildMethodReturnType = job.createBuilderParentTypeReference();\n\t\t\tbuildMethodThrownExceptions = jmd.thrown;"
    },
    {
      "file": "src/core/lombok/eclipse/handlers/HandleBuilder.java",
      "search": "job.typeParams = job.builderTypeParams = td.typeParameters;\n\t\t\tbuildMethodReturnType = job.createBuilderParentTypeReference();",
      "replace": "if (isRecord(parent)) {\n\t\t\t\tjob.typeParams = job.builderTypeParams = new TypeParameter[0];\n\t\t\t} else {\n\t\t\t\tjob.typeParams = job.builderTypeParams = td.typeParameters;\n\t\t\t}\n\t\t\tbuildMethodReturnType = job.createBuilderParentTypeReference();"
    },
    {
      "file": "src/core/lombok/eclipse/handlers/HandleBuilder.java",
      "search": "job.typeParams = job.builderTypeParams = td.typeParameters;\n\t\t\tbuildMethodReturnType = job.createBuilderParentTypeReference();",
      "replace": "if (isRecord(parent)) {\n\t\t\t\tjob.typeParams = job.builderTypeParams = new TypeParameter[0];\n\t\t\t} else {\n\t\t\t\tjob.typeParams = job.builderTypeParams = td.typeParameters;\n\t\t\t}\n\t\t\tbuildMethodReturnType = job.createBuilderParentTypeReference();"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 1: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/eclipse/handlers/HandleBuilder.java b/src/core/lombok/eclipse/handlers/HandleBuilder.java
index 0a6b344..7b8937b 100644
--- a/src/core/lombok/eclipse/handlers/HandleBuilder.java
+++ b/src/core/lombok/eclipse/handlers/HandleBuilder.java
@@ -360,7 +360,11 @@ public class HandleBuilder extends EclipseAnnotationHandler<Builder> {
 					Collections.<Annotation>emptyList(), annotationNode);
 			}
 			
-			job.typeParams = job.builderTypeParams = td.typeParameters;
+			if (isRecord(parent)) {
+				job.typeParams = job.builderTypeParams = new TypeParameter[0];
+			} else {
+				job.typeParams = job.builderTypeParams = td.typeParameters;
+			}
 			buildMethodReturnType = job.createBuilderParentTypeReference();
 			buildMethodThrownExceptions = null;
 			nameOfBuilderMethod = null;
@@ -375,7 +379,11 @@ public class HandleBuilder extends EclipseAnnotationHandler<Builder> {
 			
 			job.parentType = parent.up();
 			TypeDeclaration td = (TypeDeclaration) job.parentType.get();
-			job.typeParams = job.builderTypeParams = td.typeParameters;
+			if (isRecord(parent)) {
+				job.typeParams = job.builderTypeParams = new TypeParameter[0];
+			} else {
+				job.typeParams = job.builderTypeParams = td.typeParameters;
+			}
 			buildMethodReturnType = job.createBuilderParentTypeReference();
 			buildMethodThrownExceptions = cd.thrownExceptions;
 			nameOfBuilderMethod = null;
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index d814c05..a4c2f40 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -301,8 +301,13 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 				handleConstructor.generateConstructor(parent, AccessLevel.PACKAGE, List.<JCAnnotation>nil(), allFields.toList(), false, null, SkipIfConstructorExists.I_AM_BUILDER, annotationNode);
 			}
 			
-			buildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, td.typarams);
-			job.typeParams = job.builderTypeParams = td.typarams;
+			if (isRecord(parent)) {
+				buildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, List.nil());
+				job.typeParams = job.builderTypeParams = List.nil();
+			} else {
+				buildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, td.typarams);
+				job.typeParams = job.builderTypeParams = td.typarams;
+			}
 			buildMethodThrownExceptions = List.nil();
 			nameOfBuilderMethod = null;
 			job.builderClassName = job.replaceBuilderClassName(td.name);
@@ -316,7 +321,11 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 			
 			job.parentType = parent.up();
 			JCClassDecl td = (JCClassDecl) job.parentType.get();
-			job.typeParams = job.builderTypeParams = td.typarams;
+			if (isRecord(parent)) {
+				job.typeParams = job.builderTypeParams = List.nil();
+			} else {
+				job.typeParams = job.builderTypeParams = td.typarams;
+			}
 			buildMethodReturnType = job.createBuilderParentTypeReference();
 			buildMethodThrownExceptions = jmd.thrown;
 			nameOfBuilderMethod = null;
```
</details>

<details>
<summary><b>Attempt 1: Compile / Test Error</b></summary>

```text
WARNING: System::setSecurityManager will be removed in a future release
Compile errors: 
----------
2. ERROR in /testbed/src/core/lombok/javac/handlers/HandleBuilder.java (at line 305)
				buildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, List.nil());
				                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
The method namePlusTypeParamsToTypeReference(JavacTreeMaker, JavacNode, List<JCTree.JCTypeParameter>) in the type JavacHandlerUtil is not applicable for the arguments (JavacTreeMaker, JavacNode, List<Object>)

BUILD FAILED
```
</details>

### Repair Attempt 2 (`compile_passed`)
<details>
<summary><b>Attempt 2: User Prompt</b></summary>

```text
Your patch failed repository compilation / Checkstyle verification inside the target build environment.
Build error output:
```text
WARNING: System::setSecurityManager will be removed in a future release
Compile errors: 
----------
2. ERROR in /testbed/src/core/lombok/javac/handlers/HandleBuilder.java (at line 305)
				buildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, List.nil());
				                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
The method namePlusTypeParamsToTypeReference(JavacTreeMaker, JavacNode, List<JCTree.JCTypeParameter>) in the type JavacHandlerUtil is not applicable for the arguments (JavacTreeMaker, JavacNode, List<Object>)

BUILD FAILED
```
Fix all compiler, API, and Checkstyle issues while editing ONLY the localized files, and return a complete updated JSON `edits` list against the original unpatched file contents.
```
</details>

<details>
<summary><b>Attempt 2: Raw LLM Response</b></summary>

```text
{
  "edits": [
    {
      "file": "src/core/lombok/javac/handlers/HandleBuilder.java",
      "search": "\t\t\tbuildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, td.typarams);\n\t\t\tjob.typeParams = job.builderTypeParams = td.typarams;\n\t\t\tbuildMethodThrownExceptions = List.nil();",
      "replace": "\t\t\tif (isRecord(parent)) {\n\t\t\t\tbuildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, List.<JCTypeParameter>nil());\n\t\t\t\tjob.typeParams = job.builderTypeParams = List.<JCTypeParameter>nil();\n\t\t\t} else {\n\t\t\t\tbuildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, td.typarams);\n\t\t\t\tjob.typeParams = job.builderTypeParams = td.typarams;\n\t\t\t}\n\t\t\tbuildMethodThrownExceptions = List.nil();"
    },
    {
      "file": "src/core/lombok/javac/handlers/HandleBuilder.java",
      "search": "\t\t\tjob.typeParams = job.builderTypeParams = td.typarams;\n\t\t\tbuildMethodReturnType = job.createBuilderParentTypeReference();\n\t\t\tbuildMethodThrownExceptions = jmd.thrown;",
      "replace": "\t\t\tif (isRecord(parent)) {\n\t\t\t\tjob.typeParams = job.builderTypeParams = List.<JCTypeParameter>nil();\n\t\t\t} else {\n\t\t\t\tjob.typeParams = job.builderTypeParams = td.typarams;\n\t\t\t}\n\t\t\tbuildMethodReturnType = job.createBuilderParentTypeReference();\n\t\t\tbuildMethodThrownExceptions = jmd.thrown;"
    },
    {
      "file": "src/core/lombok/eclipse/handlers/HandleBuilder.java",
      "search": "\t\t\tjob.typeParams = job.builderTypeParams = td.typeParameters;\n\t\t\tbuildMethodReturnType = job.createBuilderParentTypeReference();",
      "replace": "\t\t\tif (isRecord(parent)) {\n\t\t\t\tjob.typeParams = job.builderTypeParams = new TypeParameter[0];\n\t\t\t} else {\n\t\t\t\tjob.typeParams = job.builderTypeParams = td.typeParameters;\n\t\t\t}\n\t\t\tbuildMethodReturnType = job.createBuilderParentTypeReference();"
    },
    {
      "file": "src/core/lombok/eclipse/handlers/HandleBuilder.java",
      "search": "\t\t\tjob.typeParams = job.builderTypeParams = td.typeParameters;\n\t\t\tbuildMethodReturnType = job.createBuilderParentTypeReference();",
      "replace": "\t\t\tif (isRecord(parent)) {\n\t\t\t\tjob.typeParams = job.builderTypeParams = new TypeParameter[0];\n\t\t\t} else {\n\t\t\t\tjob.typeParams = job.builderTypeParams = td.typeParameters;\n\t\t\t}\n\t\t\tbuildMethodReturnType = job.createBuilderParentTypeReference();"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 2: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/eclipse/handlers/HandleBuilder.java b/src/core/lombok/eclipse/handlers/HandleBuilder.java
index 0a6b344..7b8937b 100644
--- a/src/core/lombok/eclipse/handlers/HandleBuilder.java
+++ b/src/core/lombok/eclipse/handlers/HandleBuilder.java
@@ -360,7 +360,11 @@ public class HandleBuilder extends EclipseAnnotationHandler<Builder> {
 					Collections.<Annotation>emptyList(), annotationNode);
 			}
 			
-			job.typeParams = job.builderTypeParams = td.typeParameters;
+			if (isRecord(parent)) {
+				job.typeParams = job.builderTypeParams = new TypeParameter[0];
+			} else {
+				job.typeParams = job.builderTypeParams = td.typeParameters;
+			}
 			buildMethodReturnType = job.createBuilderParentTypeReference();
 			buildMethodThrownExceptions = null;
 			nameOfBuilderMethod = null;
@@ -375,7 +379,11 @@ public class HandleBuilder extends EclipseAnnotationHandler<Builder> {
 			
 			job.parentType = parent.up();
 			TypeDeclaration td = (TypeDeclaration) job.parentType.get();
-			job.typeParams = job.builderTypeParams = td.typeParameters;
+			if (isRecord(parent)) {
+				job.typeParams = job.builderTypeParams = new TypeParameter[0];
+			} else {
+				job.typeParams = job.builderTypeParams = td.typeParameters;
+			}
 			buildMethodReturnType = job.createBuilderParentTypeReference();
 			buildMethodThrownExceptions = cd.thrownExceptions;
 			nameOfBuilderMethod = null;
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index d814c05..c6f5f95 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -301,8 +301,13 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 				handleConstructor.generateConstructor(parent, AccessLevel.PACKAGE, List.<JCAnnotation>nil(), allFields.toList(), false, null, SkipIfConstructorExists.I_AM_BUILDER, annotationNode);
 			}
 			
-			buildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, td.typarams);
-			job.typeParams = job.builderTypeParams = td.typarams;
+			if (isRecord(parent)) {
+				buildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, List.<JCTypeParameter>nil());
+				job.typeParams = job.builderTypeParams = List.<JCTypeParameter>nil();
+			} else {
+				buildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, td.typarams);
+				job.typeParams = job.builderTypeParams = td.typarams;
+			}
 			buildMethodThrownExceptions = List.nil();
 			nameOfBuilderMethod = null;
 			job.builderClassName = job.replaceBuilderClassName(td.name);
@@ -316,7 +321,11 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 			
 			job.parentType = parent.up();
 			JCClassDecl td = (JCClassDecl) job.parentType.get();
-			job.typeParams = job.builderTypeParams = td.typarams;
+			if (isRecord(parent)) {
+				job.typeParams = job.builderTypeParams = List.<JCTypeParameter>nil();
+			} else {
+				job.typeParams = job.builderTypeParams = td.typarams;
+			}
 			buildMethodReturnType = job.createBuilderParentTypeReference();
 			buildMethodThrownExceptions = jmd.thrown;
 			nameOfBuilderMethod = null;
```
</details>

### Repair Attempt 3 (`compile_passed`)
<details>
<summary><b>Attempt 3: User Prompt</b></summary>

```text
Your previous patch failed Stage-3 SWE-bench verification tests.
Previous patch that was evaluated:
```diff
diff --git a/src/core/lombok/eclipse/handlers/HandleBuilder.java b/src/core/lombok/eclipse/handlers/HandleBuilder.java
index 0a6b344..7b8937b 100644
--- a/src/core/lombok/eclipse/handlers/HandleBuilder.java
+++ b/src/core/lombok/eclipse/handlers/HandleBuilder.java
@@ -360,7 +360,11 @@ public class HandleBuilder extends EclipseAnnotationHandler<Builder> {
 					Collections.<Annotation>emptyList(), annotationNode);
 			}
 			
-			job.typeParams = job.builderTypeParams = td.typeParameters;
+			if (isRecord(parent)) {
+				job.typeParams = job.builderTypeParams = new TypeParameter[0];
+			} else {
+				job.typeParams = job.builderTypeParams = td.typeParameters;
+			}
 			buildMethodReturnType = job.createBuilderParentTypeReference();
 			buildMethodThrownExceptions = null;
 			nameOfBuilderMethod = null;
@@ -375,7 +379,11 @@ public class HandleBuilder extends EclipseAnnotationHandler<Builder> {
 			
 			job.parentType = parent.up();
 			TypeDeclaration td = (TypeDeclaration) job.parentType.get();
-			job.typeParams = job.builderTypeParams = td.typeParameters;
+			if (isRecord(parent)) {
+				job.typeParams = job.builderTypeParams = new TypeParameter[0];
+			} else {
+				job.typeParams = job.builderTypeParams = td.typeParameters;
+			}
 			buildMethodReturnType = job.createBuilderParentTypeReference();
 			buildMethodThrownExceptions = cd.thrownExceptions;
 			nameOfBuilderMethod = null;
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index d814c05..c6f5f95 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -301,8 +301,13 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 				handleConstructor.generateConstructor(parent, AccessLevel.PACKAGE, List.<JCAnnotation>nil(), allFields.toList(), false, null, SkipIfConstructorExists.I_AM_BUILDER, annotationNode);
 			}
 			
-			buildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, td.typarams);
-			job.typeParams = job.builderTypeParams = td.typarams;
+			if (isRecord(parent)) {
+				buildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, List.<JCTypeParameter>nil());
+				job.typeParams = job.builderTypeParams = List.<JCTypeParameter>nil();
+			} else {
+				buildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, td.typarams);
+				job.typeParams = job.builderTypeParams = td.typarams;
+			}
 			buildMethodThrownExceptions = List.nil();
 			nameOfBuilderMethod = null;
 			job.builderClassName = job.replaceBuilderClassName(td.name);
@@ -316,7 +321,11 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 			
 			job.parentType = parent.up();
 			JCClassDecl td = (JCClassDecl) job.parentType.get();
-			job.typeParams = job.builderTypeParams = td.typarams;
+			if (isRecord(parent)) {
+				job.typeParams = job.builderTypeParams = List.<JCTypeParameter>nil();
+			} else {
+				job.typeParams = job.builderTypeParams = td.typarams;
+			}
 			buildMethodReturnType = job.createBuilderParentTypeReference();
 			buildMethodThrownExceptions = jmd.thrown;
 			nameOfBuilderMethod = null;
```
Verification feedback (sanitized):
```text
Stage-3 SWE-bench Verification Failed:
- Patch applied cleanly: Yes
- FAIL_TO_PASS: 0/2 passed
- PASS_TO_PASS: 1/2 passed
- Summary: Failed 2/2 FAIL_TO_PASS test(s)
- Failing FAIL_TO_PASS entries: javac-BuilderOnNestedRecord.java(lombok.transform.TestWithDelombok), javac-WithOnNestedRecord.java(lombok.transform.TestWithDelombok)
- Failing PASS_TO_PASS entries: javac-BuilderSimpleOnRecord.java(lombok.transform.TestWithDelombok)
```
Carefully re-read the Issue Description and diagnose why your previous patch failed these tests.
Keep any edits from your previous patch that are still required, add/revise edits for the remaining issue, and return a COMPLETE updated JSON `edits` list whose `search` blocks match verbatim against the ORIGINAL unpatched `base_commit` file contents (NOT against your previous patch).
```
</details>

<details>
<summary><b>Attempt 3: Raw LLM Response</b></summary>

```text
{
  "edits": [
    {
      "file": "src/core/lombok/javac/handlers/HandleBuilder.java",
      "search": "\t\t\tbuildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, td.typarams);\n\t\t\tjob.typeParams = job.builderTypeParams = td.typarams;\n\t\t\tbuildMethodThrownExceptions = List.nil();",
      "replace": "\t\t\tif (isRecord(parent)) {\n\t\t\t\tbuildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, List.<JCTypeParameter>nil());\n\t\t\t\tjob.typeParams = job.builderTypeParams = List.<JCTypeParameter>nil();\n\t\t\t} else {\n\t\t\t\tbuildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, td.typarams);\n\t\t\t\tjob.typeParams = job.builderTypeParams = td.typarams;\n\t\t\t}\n\t\t\tbuildMethodThrownExceptions = List.nil();"
    },
    {
      "file": "src/core/lombok/javac/handlers/HandleBuilder.java",
      "search": "\t\t\tjob.typeParams = job.builderTypeParams = td.typarams;\n\t\t\tbuildMethodReturnType = job.createBuilderParentTypeReference();\n\t\t\tbuildMethodThrownExceptions = jmd.thrown;",
      "replace": "\t\t\tif (isRecord(parent)) {\n\t\t\t\tjob.typeParams = job.builderTypeParams = List.<JCTypeParameter>nil();\n\t\t\t} else {\n\t\t\t\tjob.typeParams = job.builderTypeParams = td.typarams;\n\t\t\t}\n\t\t\tbuildMethodReturnType = job.createBuilderParentTypeReference();\n\t\t\tbuildMethodThrownExceptions = jmd.thrown;"
    },
    {
      "file": "src/core/lombok/eclipse/handlers/HandleBuilder.java",
      "search": "\t\t\tjob.typeParams = job.builderTypeParams = td.typeParameters;\n\t\t\tbuildMethodReturnType = job.createBuilderParentTypeReference();",
      "replace": "\t\t\tif (isRecord(parent)) {\n\t\t\t\tjob.typeParams = job.builderTypeParams = null;\n\t\t\t} else {\n\t\t\t\tjob.typeParams = job.builderTypeParams = td.typeParameters;\n\t\t\t}\n\t\t\tbuildMethodReturnType = job.createBuilderParentTypeReference();"
    },
    {
      "file": "src/core/lombok/eclipse/handlers/HandleBuilder.java",
      "search": "\t\t\tjob.typeParams = job.builderTypeParams = td.typeParameters;\n\t\t\tbuildMethodReturnType = job.createBuilderParentTypeReference();",
      "replace": "\t\t\tif (isRecord(parent)) {\n\t\t\t\tjob.typeParams = job.builderTypeParams = null;\n\t\t\t} else {\n\t\t\t\tjob.typeParams = job.builderTypeParams = td.typeParameters;\n\t\t\t}\n\t\t\tbuildMethodReturnType = job.createBuilderParentTypeReference();"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 3: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/eclipse/handlers/HandleBuilder.java b/src/core/lombok/eclipse/handlers/HandleBuilder.java
index 0a6b344..44f533a 100644
--- a/src/core/lombok/eclipse/handlers/HandleBuilder.java
+++ b/src/core/lombok/eclipse/handlers/HandleBuilder.java
@@ -360,7 +360,11 @@ public class HandleBuilder extends EclipseAnnotationHandler<Builder> {
 					Collections.<Annotation>emptyList(), annotationNode);
 			}
 			
-			job.typeParams = job.builderTypeParams = td.typeParameters;
+			if (isRecord(parent)) {
+				job.typeParams = job.builderTypeParams = null;
+			} else {
+				job.typeParams = job.builderTypeParams = td.typeParameters;
+			}
 			buildMethodReturnType = job.createBuilderParentTypeReference();
 			buildMethodThrownExceptions = null;
 			nameOfBuilderMethod = null;
@@ -375,7 +379,11 @@ public class HandleBuilder extends EclipseAnnotationHandler<Builder> {
 			
 			job.parentType = parent.up();
 			TypeDeclaration td = (TypeDeclaration) job.parentType.get();
-			job.typeParams = job.builderTypeParams = td.typeParameters;
+			if (isRecord(parent)) {
+				job.typeParams = job.builderTypeParams = null;
+			} else {
+				job.typeParams = job.builderTypeParams = td.typeParameters;
+			}
 			buildMethodReturnType = job.createBuilderParentTypeReference();
 			buildMethodThrownExceptions = cd.thrownExceptions;
 			nameOfBuilderMethod = null;
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index d814c05..c6f5f95 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -301,8 +301,13 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 				handleConstructor.generateConstructor(parent, AccessLevel.PACKAGE, List.<JCAnnotation>nil(), allFields.toList(), false, null, SkipIfConstructorExists.I_AM_BUILDER, annotationNode);
 			}
 			
-			buildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, td.typarams);
-			job.typeParams = job.builderTypeParams = td.typarams;
+			if (isRecord(parent)) {
+				buildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, List.<JCTypeParameter>nil());
+				job.typeParams = job.builderTypeParams = List.<JCTypeParameter>nil();
+			} else {
+				buildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, td.typarams);
+				job.typeParams = job.builderTypeParams = td.typarams;
+			}
 			buildMethodThrownExceptions = List.nil();
 			nameOfBuilderMethod = null;
 			job.builderClassName = job.replaceBuilderClassName(td.name);
@@ -316,7 +321,11 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 			
 			job.parentType = parent.up();
 			JCClassDecl td = (JCClassDecl) job.parentType.get();
-			job.typeParams = job.builderTypeParams = td.typarams;
+			if (isRecord(parent)) {
+				job.typeParams = job.builderTypeParams = List.<JCTypeParameter>nil();
+			} else {
+				job.typeParams = job.builderTypeParams = td.typarams;
+			}
 			buildMethodReturnType = job.createBuilderParentTypeReference();
 			buildMethodThrownExceptions = jmd.thrown;
 			nameOfBuilderMethod = null;
```
</details>

### Repair Attempt 4 (`compile_passed`)
<details>
<summary><b>Attempt 4: User Prompt</b></summary>

```text
Your previous patch failed Stage-3 SWE-bench verification tests.
Previous patch that was evaluated:
```diff
diff --git a/src/core/lombok/eclipse/handlers/HandleBuilder.java b/src/core/lombok/eclipse/handlers/HandleBuilder.java
index 0a6b344..44f533a 100644
--- a/src/core/lombok/eclipse/handlers/HandleBuilder.java
+++ b/src/core/lombok/eclipse/handlers/HandleBuilder.java
@@ -360,7 +360,11 @@ public class HandleBuilder extends EclipseAnnotationHandler<Builder> {
 					Collections.<Annotation>emptyList(), annotationNode);
 			}
 			
-			job.typeParams = job.builderTypeParams = td.typeParameters;
+			if (isRecord(parent)) {
+				job.typeParams = job.builderTypeParams = null;
+			} else {
+				job.typeParams = job.builderTypeParams = td.typeParameters;
+			}
 			buildMethodReturnType = job.createBuilderParentTypeReference();
 			buildMethodThrownExceptions = null;
 			nameOfBuilderMethod = null;
@@ -375,7 +379,11 @@ public class HandleBuilder extends EclipseAnnotationHandler<Builder> {
 			
 			job.parentType = parent.up();
 			TypeDeclaration td = (TypeDeclaration) job.parentType.get();
-			job.typeParams = job.builderTypeParams = td.typeParameters;
+			if (isRecord(parent)) {
+				job.typeParams = job.builderTypeParams = null;
+			} else {
+				job.typeParams = job.builderTypeParams = td.typeParameters;
+			}
 			buildMethodReturnType = job.createBuilderParentTypeReference();
 			buildMethodThrownExceptions = cd.thrownExceptions;
 			nameOfBuilderMethod = null;
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index d814c05..c6f5f95 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -301,8 +301,13 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 				handleConstructor.generateConstructor(parent, AccessLevel.PACKAGE, List.<JCAnnotation>nil(), allFields.toList(), false, null, SkipIfConstructorExists.I_AM_BUILDER, annotationNode);
 			}
 			
-			buildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, td.typarams);
-			job.typeParams = job.builderTypeParams = td.typarams;
+			if (isRecord(parent)) {
+				buildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, List.<JCTypeParameter>nil());
+				job.typeParams = job.builderTypeParams = List.<JCTypeParameter>nil();
+			} else {
+				buildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, td.typarams);
+				job.typeParams = job.builderTypeParams = td.typarams;
+			}
 			buildMethodThrownExceptions = List.nil();
 			nameOfBuilderMethod = null;
 			job.builderClassName = job.replaceBuilderClassName(td.name);
@@ -316,7 +321,11 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 			
 			job.parentType = parent.up();
 			JCClassDecl td = (JCClassDecl) job.parentType.get();
-			job.typeParams = job.builderTypeParams = td.typarams;
+			if (isRecord(parent)) {
+				job.typeParams = job.builderTypeParams = List.<JCTypeParameter>nil();
+			} else {
+				job.typeParams = job.builderTypeParams = td.typarams;
+			}
 			buildMethodReturnType = job.createBuilderParentTypeReference();
 			buildMethodThrownExceptions = jmd.thrown;
 			nameOfBuilderMethod = null;
```
Verification feedback (sanitized):
```text
Stage-3 SWE-bench Verification Failed:
- Patch applied cleanly: Yes
- FAIL_TO_PASS: 0/2 passed
- PASS_TO_PASS: 1/2 passed
- Summary: Failed 2/2 FAIL_TO_PASS test(s)
- Failing FAIL_TO_PASS entries: javac-BuilderOnNestedRecord.java(lombok.transform.TestWithDelombok), javac-WithOnNestedRecord.java(lombok.transform.TestWithDelombok)
- Failing PASS_TO_PASS entries: javac-BuilderSimpleOnRecord.java(lombok.transform.TestWithDelombok)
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
      "search": "buildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, td.typarams);\n\t\t\tjob.typeParams = job.builderTypeParams = td.typarams;\n\t\t\tbuildMethodThrownExceptions = List.nil();",
      "replace": "if (isRecord(parent) && parent.up() != null && parent.up().get() instanceof JCClassDecl) {\n\t\t\t\t// Nested record: do not inherit enclosing type parameters.\n\t\t\t\tbuildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, List.<JCTypeParameter>nil());\n\t\t\t\tjob.typeParams = job.builderTypeParams = List.<JCTypeParameter>nil();\n\t\t\t} else {\n\t\t\t\tbuildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, td.typarams);\n\t\t\t\tjob.typeParams = job.builderTypeParams = td.typarams;\n\t\t\t}\n\t\t\tbuildMethodThrownExceptions = List.nil();"
    },
    {
      "file": "src/core/lombok/javac/handlers/HandleBuilder.java",
      "search": "job.typeParams = job.builderTypeParams = td.typarams;\n\t\t\tbuildMethodReturnType = job.createBuilderParentTypeReference();\n\t\t\tbuildMethodThrownExceptions = jmd.thrown;",
      "replace": "if (isRecord(parent) && parent.up() != null && parent.up().get() instanceof JCClassDecl) {\n\t\t\t\tjob.typeParams = job.builderTypeParams = List.<JCTypeParameter>nil();\n\t\t\t} else {\n\t\t\t\tjob.typeParams = job.builderTypeParams = td.typarams;\n\t\t\t}\n\t\t\tbuildMethodReturnType = job.createBuilderParentTypeReference();\n\t\t\tbuildMethodThrownExceptions = jmd.thrown;"
    },
    {
      "file": "src/core/lombok/eclipse/handlers/HandleBuilder.java",
      "search": "job.typeParams = job.builderTypeParams = td.typeParameters;\n\t\t\tbuildMethodReturnType = job.createBuilderParentTypeReference();",
      "replace": "if (isRecord(parent) && parent.up() != null && parent.up().get() instanceof TypeDeclaration) {\n\t\t\t\tjob.typeParams = job.builderTypeParams = new TypeParameter[0];\n\t\t\t} else {\n\t\t\t\tjob.typeParams = job.builderTypeParams = td.typeParameters;\n\t\t\t}\n\t\t\tbuildMethodReturnType = job.createBuilderParentTypeReference();"
    },
    {
      "file": "src/core/lombok/eclipse/handlers/HandleBuilder.java",
      "search": "job.typeParams = job.builderTypeParams = td.typeParameters;\n\t\t\tbuildMethodReturnType = job.createBuilderParentTypeReference();",
      "replace": "if (isRecord(parent) && parent.up() != null && parent.up().get() instanceof TypeDeclaration) {\n\t\t\t\tjob.typeParams = job.builderTypeParams = new TypeParameter[0];\n\t\t\t} else {\n\t\t\t\tjob.typeParams = job.builderTypeParams = td.typeParameters;\n\t\t\t}\n\t\t\tbuildMethodReturnType = job.createBuilderParentTypeReference();"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 4: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/eclipse/handlers/HandleBuilder.java b/src/core/lombok/eclipse/handlers/HandleBuilder.java
index 0a6b344..a4fb55e 100644
--- a/src/core/lombok/eclipse/handlers/HandleBuilder.java
+++ b/src/core/lombok/eclipse/handlers/HandleBuilder.java
@@ -360,7 +360,11 @@ public class HandleBuilder extends EclipseAnnotationHandler<Builder> {
 					Collections.<Annotation>emptyList(), annotationNode);
 			}
 			
-			job.typeParams = job.builderTypeParams = td.typeParameters;
+			if (isRecord(parent) && parent.up() != null && parent.up().get() instanceof TypeDeclaration) {
+				job.typeParams = job.builderTypeParams = new TypeParameter[0];
+			} else {
+				job.typeParams = job.builderTypeParams = td.typeParameters;
+			}
 			buildMethodReturnType = job.createBuilderParentTypeReference();
 			buildMethodThrownExceptions = null;
 			nameOfBuilderMethod = null;
@@ -375,7 +379,11 @@ public class HandleBuilder extends EclipseAnnotationHandler<Builder> {
 			
 			job.parentType = parent.up();
 			TypeDeclaration td = (TypeDeclaration) job.parentType.get();
-			job.typeParams = job.builderTypeParams = td.typeParameters;
+			if (isRecord(parent) && parent.up() != null && parent.up().get() instanceof TypeDeclaration) {
+				job.typeParams = job.builderTypeParams = new TypeParameter[0];
+			} else {
+				job.typeParams = job.builderTypeParams = td.typeParameters;
+			}
 			buildMethodReturnType = job.createBuilderParentTypeReference();
 			buildMethodThrownExceptions = cd.thrownExceptions;
 			nameOfBuilderMethod = null;
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index d814c05..99e41de 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -301,8 +301,14 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 				handleConstructor.generateConstructor(parent, AccessLevel.PACKAGE, List.<JCAnnotation>nil(), allFields.toList(), false, null, SkipIfConstructorExists.I_AM_BUILDER, annotationNode);
 			}
 			
-			buildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, td.typarams);
-			job.typeParams = job.builderTypeParams = td.typarams;
+			if (isRecord(parent) && parent.up() != null && parent.up().get() instanceof JCClassDecl) {
+				// Nested record: do not inherit enclosing type parameters.
+				buildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, List.<JCTypeParameter>nil());
+				job.typeParams = job.builderTypeParams = List.<JCTypeParameter>nil();
+			} else {
+				buildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, td.typarams);
+				job.typeParams = job.builderTypeParams = td.typarams;
+			}
 			buildMethodThrownExceptions = List.nil();
 			nameOfBuilderMethod = null;
 			job.builderClassName = job.replaceBuilderClassName(td.name);
@@ -316,7 +322,11 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 			
 			job.parentType = parent.up();
 			JCClassDecl td = (JCClassDecl) job.parentType.get();
-			job.typeParams = job.builderTypeParams = td.typarams;
+			if (isRecord(parent) && parent.up() != null && parent.up().get() instanceof JCClassDecl) {
+				job.typeParams = job.builderTypeParams = List.<JCTypeParameter>nil();
+			} else {
+				job.typeParams = job.builderTypeParams = td.typarams;
+			}
 			buildMethodReturnType = job.createBuilderParentTypeReference();
 			buildMethodThrownExceptions = jmd.thrown;
 			nameOfBuilderMethod = null;
```
</details>

## Stage-3 Verification Attempts
| Verification Attempt | Feedback Mode | Applied | F2P | P2P | Resolved | Eval Latency |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `none (zero-oracle)` | ✅ Yes | 0/2 | 1/2 | ❌ No | 76.77s |
| 2 | `sanitized` | ✅ Yes | 0/2 | 1/2 | ❌ No | 77.67s |
| 3 | `sanitized` | ✅ Yes | 0/2 | 2/2 | ❌ No | 76.30s |

### Verification Attempt 1 (Failed)
- **Failure Reason:** Failed 2/2 FAIL_TO_PASS test(s)
<details>
<summary><b>Verification Attempt 1: Evaluated Patch</b></summary>

```diff
diff --git a/src/core/lombok/eclipse/handlers/HandleBuilder.java b/src/core/lombok/eclipse/handlers/HandleBuilder.java
index 0a6b344..7b8937b 100644
--- a/src/core/lombok/eclipse/handlers/HandleBuilder.java
+++ b/src/core/lombok/eclipse/handlers/HandleBuilder.java
@@ -360,7 +360,11 @@ public class HandleBuilder extends EclipseAnnotationHandler<Builder> {
 					Collections.<Annotation>emptyList(), annotationNode);
 			}
 			
-			job.typeParams = job.builderTypeParams = td.typeParameters;
+			if (isRecord(parent)) {
+				job.typeParams = job.builderTypeParams = new TypeParameter[0];
+			} else {
+				job.typeParams = job.builderTypeParams = td.typeParameters;
+			}
 			buildMethodReturnType = job.createBuilderParentTypeReference();
 			buildMethodThrownExceptions = null;
 			nameOfBuilderMethod = null;
@@ -375,7 +379,11 @@ public class HandleBuilder extends EclipseAnnotationHandler<Builder> {
 			
 			job.parentType = parent.up();
 			TypeDeclaration td = (TypeDeclaration) job.parentType.get();
-			job.typeParams = job.builderTypeParams = td.typeParameters;
+			if (isRecord(parent)) {
+				job.typeParams = job.builderTypeParams = new TypeParameter[0];
+			} else {
+				job.typeParams = job.builderTypeParams = td.typeParameters;
+			}
 			buildMethodReturnType = job.createBuilderParentTypeReference();
 			buildMethodThrownExceptions = cd.thrownExceptions;
 			nameOfBuilderMethod = null;
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index d814c05..c6f5f95 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -301,8 +301,13 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 				handleConstructor.generateConstructor(parent, AccessLevel.PACKAGE, List.<JCAnnotation>nil(), allFields.toList(), false, null, SkipIfConstructorExists.I_AM_BUILDER, annotationNode);
 			}
 			
-			buildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, td.typarams);
-			job.typeParams = job.builderTypeParams = td.typarams;
+			if (isRecord(parent)) {
+				buildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, List.<JCTypeParameter>nil());
+				job.typeParams = job.builderTypeParams = List.<JCTypeParameter>nil();
+			} else {
+				buildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, td.typarams);
+				job.typeParams = job.builderTypeParams = td.typarams;
+			}
 			buildMethodThrownExceptions = List.nil();
 			nameOfBuilderMethod = null;
 			job.builderClassName = job.replaceBuilderClassName(td.name);
@@ -316,7 +321,11 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 			
 			job.parentType = parent.up();
 			JCClassDecl td = (JCClassDecl) job.parentType.get();
-			job.typeParams = job.builderTypeParams = td.typarams;
+			if (isRecord(parent)) {
+				job.typeParams = job.builderTypeParams = List.<JCTypeParameter>nil();
+			} else {
+				job.typeParams = job.builderTypeParams = td.typarams;
+			}
 			buildMethodReturnType = job.createBuilderParentTypeReference();
 			buildMethodThrownExceptions = jmd.thrown;
 			nameOfBuilderMethod = null;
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
- PASS_TO_PASS: 1/2 passed
- Summary: Failed 2/2 FAIL_TO_PASS test(s)
- Failing FAIL_TO_PASS entries: javac-BuilderOnNestedRecord.java(lombok.transform.TestWithDelombok), javac-WithOnNestedRecord.java(lombok.transform.TestWithDelombok)
- Failing PASS_TO_PASS entries: javac-BuilderSimpleOnRecord.java(lombok.transform.TestWithDelombok)
```
</details>

<details>
<summary><b>Verification Attempt 2: Evaluated Patch</b></summary>

```diff
diff --git a/src/core/lombok/eclipse/handlers/HandleBuilder.java b/src/core/lombok/eclipse/handlers/HandleBuilder.java
index 0a6b344..44f533a 100644
--- a/src/core/lombok/eclipse/handlers/HandleBuilder.java
+++ b/src/core/lombok/eclipse/handlers/HandleBuilder.java
@@ -360,7 +360,11 @@ public class HandleBuilder extends EclipseAnnotationHandler<Builder> {
 					Collections.<Annotation>emptyList(), annotationNode);
 			}
 			
-			job.typeParams = job.builderTypeParams = td.typeParameters;
+			if (isRecord(parent)) {
+				job.typeParams = job.builderTypeParams = null;
+			} else {
+				job.typeParams = job.builderTypeParams = td.typeParameters;
+			}
 			buildMethodReturnType = job.createBuilderParentTypeReference();
 			buildMethodThrownExceptions = null;
 			nameOfBuilderMethod = null;
@@ -375,7 +379,11 @@ public class HandleBuilder extends EclipseAnnotationHandler<Builder> {
 			
 			job.parentType = parent.up();
 			TypeDeclaration td = (TypeDeclaration) job.parentType.get();
-			job.typeParams = job.builderTypeParams = td.typeParameters;
+			if (isRecord(parent)) {
+				job.typeParams = job.builderTypeParams = null;
+			} else {
+				job.typeParams = job.builderTypeParams = td.typeParameters;
+			}
 			buildMethodReturnType = job.createBuilderParentTypeReference();
 			buildMethodThrownExceptions = cd.thrownExceptions;
 			nameOfBuilderMethod = null;
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index d814c05..c6f5f95 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -301,8 +301,13 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 				handleConstructor.generateConstructor(parent, AccessLevel.PACKAGE, List.<JCAnnotation>nil(), allFields.toList(), false, null, SkipIfConstructorExists.I_AM_BUILDER, annotationNode);
 			}
 			
-			buildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, td.typarams);
-			job.typeParams = job.builderTypeParams = td.typarams;
+			if (isRecord(parent)) {
+				buildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, List.<JCTypeParameter>nil());
+				job.typeParams = job.builderTypeParams = List.<JCTypeParameter>nil();
+			} else {
+				buildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, td.typarams);
+				job.typeParams = job.builderTypeParams = td.typarams;
+			}
 			buildMethodThrownExceptions = List.nil();
 			nameOfBuilderMethod = null;
 			job.builderClassName = job.replaceBuilderClassName(td.name);
@@ -316,7 +321,11 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 			
 			job.parentType = parent.up();
 			JCClassDecl td = (JCClassDecl) job.parentType.get();
-			job.typeParams = job.builderTypeParams = td.typarams;
+			if (isRecord(parent)) {
+				job.typeParams = job.builderTypeParams = List.<JCTypeParameter>nil();
+			} else {
+				job.typeParams = job.builderTypeParams = td.typarams;
+			}
 			buildMethodReturnType = job.createBuilderParentTypeReference();
 			buildMethodThrownExceptions = jmd.thrown;
 			nameOfBuilderMethod = null;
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
- PASS_TO_PASS: 1/2 passed
- Summary: Failed 2/2 FAIL_TO_PASS test(s)
- Failing FAIL_TO_PASS entries: javac-BuilderOnNestedRecord.java(lombok.transform.TestWithDelombok), javac-WithOnNestedRecord.java(lombok.transform.TestWithDelombok)
- Failing PASS_TO_PASS entries: javac-BuilderSimpleOnRecord.java(lombok.transform.TestWithDelombok)
```
</details>

<details>
<summary><b>Verification Attempt 3: Evaluated Patch</b></summary>

```diff
diff --git a/src/core/lombok/eclipse/handlers/HandleBuilder.java b/src/core/lombok/eclipse/handlers/HandleBuilder.java
index 0a6b344..a4fb55e 100644
--- a/src/core/lombok/eclipse/handlers/HandleBuilder.java
+++ b/src/core/lombok/eclipse/handlers/HandleBuilder.java
@@ -360,7 +360,11 @@ public class HandleBuilder extends EclipseAnnotationHandler<Builder> {
 					Collections.<Annotation>emptyList(), annotationNode);
 			}
 			
-			job.typeParams = job.builderTypeParams = td.typeParameters;
+			if (isRecord(parent) && parent.up() != null && parent.up().get() instanceof TypeDeclaration) {
+				job.typeParams = job.builderTypeParams = new TypeParameter[0];
+			} else {
+				job.typeParams = job.builderTypeParams = td.typeParameters;
+			}
 			buildMethodReturnType = job.createBuilderParentTypeReference();
 			buildMethodThrownExceptions = null;
 			nameOfBuilderMethod = null;
@@ -375,7 +379,11 @@ public class HandleBuilder extends EclipseAnnotationHandler<Builder> {
 			
 			job.parentType = parent.up();
 			TypeDeclaration td = (TypeDeclaration) job.parentType.get();
-			job.typeParams = job.builderTypeParams = td.typeParameters;
+			if (isRecord(parent) && parent.up() != null && parent.up().get() instanceof TypeDeclaration) {
+				job.typeParams = job.builderTypeParams = new TypeParameter[0];
+			} else {
+				job.typeParams = job.builderTypeParams = td.typeParameters;
+			}
 			buildMethodReturnType = job.createBuilderParentTypeReference();
 			buildMethodThrownExceptions = cd.thrownExceptions;
 			nameOfBuilderMethod = null;
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index d814c05..99e41de 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -301,8 +301,14 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 				handleConstructor.generateConstructor(parent, AccessLevel.PACKAGE, List.<JCAnnotation>nil(), allFields.toList(), false, null, SkipIfConstructorExists.I_AM_BUILDER, annotationNode);
 			}
 			
-			buildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, td.typarams);
-			job.typeParams = job.builderTypeParams = td.typarams;
+			if (isRecord(parent) && parent.up() != null && parent.up().get() instanceof JCClassDecl) {
+				// Nested record: do not inherit enclosing type parameters.
+				buildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, List.<JCTypeParameter>nil());
+				job.typeParams = job.builderTypeParams = List.<JCTypeParameter>nil();
+			} else {
+				buildMethodReturnType = namePlusTypeParamsToTypeReference(parent.getTreeMaker(), parent, td.typarams);
+				job.typeParams = job.builderTypeParams = td.typarams;
+			}
 			buildMethodThrownExceptions = List.nil();
 			nameOfBuilderMethod = null;
 			job.builderClassName = job.replaceBuilderClassName(td.name);
@@ -316,7 +322,11 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 			
 			job.parentType = parent.up();
 			JCClassDecl td = (JCClassDecl) job.parentType.get();
-			job.typeParams = job.builderTypeParams = td.typarams;
+			if (isRecord(parent) && parent.up() != null && parent.up().get() instanceof JCClassDecl) {
+				job.typeParams = job.builderTypeParams = List.<JCTypeParameter>nil();
+			} else {
+				job.typeParams = job.builderTypeParams = td.typarams;
+			}
 			buildMethodReturnType = job.createBuilderParentTypeReference();
 			buildMethodThrownExceptions = jmd.thrown;
 			nameOfBuilderMethod = null;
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
### Base Commit: 55f3a02909957f97c2496ef25135857bf27cdd36
### Bytecode Analysis Scope: Pre-loaded in active SootUp MCP session (all application modules & dependencies ready; pass FQCN or simple class names directly)

### Problem Statement:
[BUG] @Builder requires nested record to be explicitly static when enclosing class is parametrized
**Describe the bug**

When a nested record is annotated with `@Builder`, and the enclosing class is parametrized with generics, compilation fails with `non-static type variable T cannot be referenced from a static context`. Apparently, generated builder is wrongly parametrized with enclosing class generics. 

Once the record is explicitly marked as `static`, issue is resolved and compilation succeeds.

**To Reproduce**
Can be reproduced on this minimal sample:
```
public class Reproducer<T> {

    @Builder
    record NestedRecord(String value) {

    }
}
```

**Expected behavior**
No need to explicitly mark records as static as they are such by the definition.

**Version info:**
 - 1.18.24
 - javac 17.0.4.1

**Additional context**
Similar to #3140, but we have this reproduced on `1.18.24`.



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
