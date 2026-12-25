# Fault Localization Report: `projectlombok__lombok-3350`

**Condition:** C  
**Model:** gpt-oss-120b  
**Target Commit:** `984cd1d5cf0af7263efaf167dc308ab59406cd68` ([trivial] code style) [Verified Faulty Base Commit]  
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
- **Gold Files (3):** `src/core/lombok/core/handlers/HandlerUtil.java, src/core/lombok/ConfigurationKeys.java, src/core/lombok/core/configuration/NullAnnotationLibrary.java`
- **Predicted Files (1):** `src/core/lombok/javac/handlers/HandleBuilder.java`
- **Matched Files (0):** `None`
- **Missed Files (3):** `src/core/lombok/core/handlers/HandlerUtil.java, src/core/lombok/ConfigurationKeys.java, src/core/lombok/core/configuration/NullAnnotationLibrary.java`
- **Spurious Files (1):** `src/core/lombok/javac/handlers/HandleBuilder.java`

## RQ2: Efficiency & Cost
| Metric | Value |
| :--- | :--- |
| Tool Calls Count | 19 (18 Source, 1 SootUp MCP) |
| Prompt Tokens | 333979 |
| Completion Tokens | 1727 |
| Total Tokens | 335706 |
| Execution Latency | 83.56s |

## RQ1b: Downstream Patch Synthesis & SWE-bench Verification
| Metric | Value |
| :--- | :--- |
| Patch Generated | ✅ Yes (6 attempt(s)) |
| Container Compile / Style Check | ✅ Passed |
| Baseline Smoke Test | ✅ Passed |
| Verification Attempts | 3 (feedback: `sanitized`) |
| Initial SWE-bench Resolved (Pass@1) | ❌ No (0/1 F2P) |
| Patch Applied cleanly | ✅ Yes |
| FAIL_TO_PASS | 0/1 |
| PASS_TO_PASS | 2/2 |
| SWE-bench Resolved | ❌ No |
| Resolution Notes | Failed 1/1 FAIL_TO_PASS test(s) |
| Repair Tokens | 56385 |
| Repair Latency | 388.63s |
| Verification Latency | 224.93s |

## Step-by-Step Tool Execution Trace
| Step | Tool Type | Tool Name | Arguments | Output Preview |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Source Tool | `search_source_code` | `{"query": "addNullAnnotations", "path": "", "file_pattern": "*.java", "max_re...` | === Search Results for 'addNullAnnotations' (12 matches) === src/core/lombok/ConfigurationKeys.ja... |
| 2 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/ConfigurationKeys.java", "start_line": 1, "end...` | === File: src/core/lombok/ConfigurationKeys.java (Lines 1-200 of 728) ===    1 \| /*    2 \|  * C... |
| 3 | Source Tool | `search_source_code` | `{"query": "Builder", "path": "src", "file_pattern": "*Builder*.java", "max_re...` | === Search Results for 'Builder' (20 matches) === src/core/lombok/Builder.java:31: * The builder ... |
| 4 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/Builder.java", "start_line": 1, "end_line": 200}` | === File: src/core/lombok/Builder.java (Lines 1-200 of 201) ===    1 \| /*    2 \|  * Copyright (... |
| 5 | Source Tool | `search_source_code` | `{"query": "HandleBuilder", "path": "src", "file_pattern": "*.java", "max_resu...` | BLOCKED: 'search_source_code' is disabled on this turn because you have not called a cross-file S... |
| 6 | SootUp MCP | `sootup_hierarchy` | `{"target_class": "HandleBuilder"}` | === CLASS HIERARCHY FACT === Target: lombok.javac.handlers.HandleBuilder [Note: Simple class name... |
| 7 | Source Tool | `read_source_file` | `{"file_path": "src/javac/lombok/javac/handlers/HandleBuilder.java", "start_li...` | === File: src/core/lombok/javac/handlers/HandleBuilder.java (Lines 1-200 of 1032) ===    1 \| /* ... |
| 8 | Source Tool | `search_source_code` | `{"query": "copyAnnotations", "path": "src/core/lombok/javac/handlers", "file_...` | === Search Results for 'copyAnnotations' (12 matches) === src/core/lombok/javac/handlers/HandleWi... |
| 9 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSetter.java", "start_line...` | === File: src/core/lombok/javac/handlers/HandleSetter.java (Lines 200-291 of 291) ===  200 \| 			... |
| 10 | Source Tool | `search_source_code` | `{"query": "findCopyableAnnotations", "path": "src/core/lombok/javac/handlers/...` | === Search Results for 'findCopyableAnnotations' (2 matches) === src/core/lombok/javac/handlers/H... |
| 11 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleBuilder.java", "start_lin...` | === File: src/core/lombok/javac/handlers/HandleBuilder.java (Lines 240-460 of 1032) ===  240 \| 	... |
| 12 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleBuilder.java", "start_lin...` | === File: src/core/lombok/javac/handlers/HandleBuilder.java (Lines 460-560 of 1032) ===  460 \| 	... |
| 13 | Source Tool | `search_source_code` | `{"query": "makePrefixedSetterMethodsForBuilder", "path": "src/core/lombok/jav...` | === Search Results for 'makePrefixedSetterMethodsForBuilder' (2 matches) === src/core/lombok/java... |
| 14 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleBuilder.java", "start_lin...` | === File: src/core/lombok/javac/handlers/HandleBuilder.java (Lines 880-960 of 1032) ===  880 \| 	... |
| 15 | Source Tool | `search_source_code` | `{"query": "findCopyableToSetterAnnotations", "path": "src/core/lombok/javac/h...` | === Search Results for 'findCopyableToSetterAnnotations' (5 matches) === src/core/lombok/javac/ha... |
| 16 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/JavacHandlerUtil.java", "start_...` | === File: src/core/lombok/javac/handlers/JavacHandlerUtil.java (Lines 1700-1760 of 2455) === 1700... |
| 17 | Source Tool | `search_source_code` | `{"query": "COPY_TO_SETTER_ANNOTATIONS", "path": "src/core/lombok/javac/handle...` | === Search Results for 'COPY_TO_SETTER_ANNOTATIONS' (1 matches) === src/core/lombok/javac/handler... |
| 18 | Source Tool | `search_source_code` | `{"query": "COPY_TO_SETTER_ANNOTATIONS", "path": "src/core/lombok", "max_resul...` | === Search Results for 'COPY_TO_SETTER_ANNOTATIONS' (4 matches) === src/core/lombok/javac/handler... |
| 19 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/core/handlers/HandlerUtil.java", "start_line":...` | === File: src/core/lombok/core/handlers/HandlerUtil.java (Lines 380-460 of 981) ===  380 \| 			"o... |

## LLM Model Final Diagnosis
```json
{
  "localized_files": [
    "src/core/lombok/javac/handlers/HandleBuilder.java"
  ],
  "localized_classes": [
    "lombok.javac.handlers.HandleBuilder"
  ],
  "localized_methods": [
    "lombok.javac.handlers.HandleBuilder.makePrefixedSetterMethodForBuilder"
  ],
  "localized_lines": {
    "src/core/lombok/javac/handlers/HandleBuilder.java": [918, 925, 933, 934, 935]
  },
  "root_cause_explanation": "When Lombok generates a builder setter method, it copies annotations from the original field using `JavacHandlerUtil.findCopyableToSetterAnnotations`. The list of annotations considered copy‑to‑setter (`COPY_TO_SETTER_ANNOTATIONS`) is hard‑coded in `HandlerUtil` and does not include Jakarta's `jakarta.annotation.Nullable`. Consequently, even though the user configures `lombok.addNullAnnotations` with a custom `CUSTOM:jakarta.annotation.Nonnull:jakarta.annotation.Nullable`, the builder generation code never treats `@Nullable` as a copyable annotation, so the generated builder method parameter lacks the `@Nullable` annotation. The bug is therefore located in the static list `COPY_TO_SETTER_ANNOTATIONS` (and related handling) which fails to incorporate custom null‑annotation libraries for builder setter generation."
}
```

## Stage-2 Repair Attempts
| Attempt | Verification Round | Status | Compile Check | Tokens | Latency |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 1 | `compile_failed` | ❌ Failed | 7155 | 52.66s |
| 2 | 1 | `partial_search_match` | Not run | 7871 | 47.72s |
| 3 | 1 | `compile_passed` | ✅ Passed | 7758 | 47.22s |
| 4 | 2 | `compile_failed` | ❌ Failed | 11740 | 106.65s |
| 5 | 2 | `compile_passed` | ✅ Passed | 9150 | 47.32s |
| 6 | 3 | `compile_passed` | ✅ Passed | 12711 | 86.93s |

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

### Repair Attempt 1 (`compile_failed`)
<details>
<summary><b>Attempt 1: User Prompt</b></summary>

```text
### Target Repository: projectlombok/lombok
### Issue Description:
[FEATURE]  Support Jakarta Nonnull/Nullable annotations
I ran into an issue with using Jakarta's `@Nullable` instead of javax (or checker).

I tried to add the config property :
```
lombok.addNullAnnotations = CUSTOM:jakarta.annotation.Nonnull:jakarta.annotation.Nullable
```

And it seems to partially work (e.g. for return values), but when using `@Builder` the  `@Nullable` is not copied to the parameter of the generated method `first()` on the Builder.

```
import jakarta.annotation.Nullable;
import java.util.List;
import lombok.Builder;
import lombok.Value;

@Value
@Builder
public class JakartaExample {

    @Nullable
    List<String> first;

}
```

I'd expect 

```
public JakartaExample.JakartaExampleBuilder first(@Nullable final List<String> first) {
      this.first = first;
      return this;
}
```
as a builder method, but currently the `@Nullable` is not copied (it does work for `javax` and `checkerframework` as expected)

Not sure if it's important, but if I use the javax or checker annotations the `@Nullable` is copied, even when `lombok.addNullAnnotations` has the custom value mentioned above. So it seems some annotations are copied by default, regardless of the value of `lombok.addNullAnnotations`


### Stage-1 Fault Localization (Condition C):
- Localized files: ['src/core/lombok/javac/handlers/HandleBuilder.java']
- Localized methods: ['lombok.javac.handlers.HandleBuilder.makePrefixedSetterMethodForBuilder']
- Diagnosis summary: When Lombok generates a builder setter method, it copies annotations from the original field using `JavacHandlerUtil.findCopyableToSetterAnnotations`. The list of annotations considered copy‑to‑setter (`COPY_TO_SETTER_ANNOTATIONS`) is hard‑coded in `HandlerUtil` and does not include Jakarta's `jakarta.annotation.Nullable`. Consequently, even though the user configures `lombok.addNullAnnotations` with a custom `CUSTOM:jakarta.annotation.Nonnull:jakarta.annotation.Nullable`, the builder generation code never treats `@Nullable` as a copyable annotation, so the generated builder method parameter lacks the `@Nullable` annotation. The bug is therefore located in the static list `COPY_TO_SETTER_ANNOTATIONS` (and related handling) which fails to incorporate custom null‑annotation libraries for builder setter generation.

### Source Code (strictly scoped to localized files):
### File: `src/core/lombok/javac/handlers/HandleBuilder.java` (localized lines: [918, 925, 933, 934, 935])
Localized line anchors:
- Line 918: `private void makePrefixedSetterMethodForBuilder(BuilderJob job, BuilderFieldData bfd, boolean deprecate, String prefix) {` [in `public void makePrefixedSetterMethodsForBuilder(BuilderJob job, BuilderFieldData bfd, Stri`]
- Line 925: `if (child.getKind() != Kind.METHOD) continue;` [in `private void makePrefixedSetterMethodForBuilder(BuilderJob job, BuilderFieldData bfd, bool`]
- Line 933: `List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);` [in `private void makePrefixedSetterMethodForBuilder(BuilderJob job, BuilderFieldData bfd, bool`]
- Line 934: `JCMethodDecl newMethod = HandleSetter.createSetter(toJavacModifier(job.accessInners), deprecate, fieldNode, maker, setterName, bfd.name, bfd.nameOfSetFlag, job.oldChain, job.sourceNode, methodAnns, bfd.annotations);` [in `private void makePrefixedSetterMethodForBuilder(BuilderJob job, BuilderFieldData bfd, bool`]
- Line 935: `recursiveSetGeneratedBy(newMethod, job.sourceNode);` [in `private void makePrefixedSetterMethodForBuilder(BuilderJob job, BuilderFieldData bfd, bool`]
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

// --- Lines 808-1032 ---
	public static JCMethodDecl generateDefaultProvider(Name methodName, JavacNode fieldNode, List<JCTypeParameter> params, BuilderJob job) {
		JavacTreeMaker maker = fieldNode.getTreeMaker();
		JCVariableDecl field = (JCVariableDecl) fieldNode.get();
		
		// Lombok tries to keep the position of the original initializer. First we save the expression ...
		JCExpression init = field.init;
		field.init = null;
		
		// ... then we generate an empty return statement ...
		JCReturn statement = maker.Return(null);
		JCBlock body = maker.Block(0, List.<JCStatement>of(statement));
		int modifiers = Flags.PRIVATE | Flags.STATIC;
		JCMethodDecl defaultProvider = maker.MethodDef(maker.Modifiers(modifiers), methodName, cloneType(maker, field.vartype, fieldNode), copyTypeParams(fieldNode, params), List.<JCVariableDecl>nil(), List.<JCExpression>nil(), body, null);
		// ... then we convert short array initializers from `{1,2}` to `new int[]{1,2}` ...
		if (init instanceof JCNewArray && field.vartype instanceof JCArrayTypeTree) {
			JCNewArray arrayInitializer = (JCNewArray) init;
			JCArrayTypeTree fieldType = (JCArrayTypeTree) field.vartype;
			if (arrayInitializer.elemtype == null) {
				arrayInitializer.elemtype = cloneType(maker, fieldType.elemtype, fieldNode);
			}
		}
		// ... then we set positions for everything else ...
		recursiveSetGeneratedBy(defaultProvider, job.sourceNode);
		// ... and finally add back the original expression
		statement.expr = init;
		return defaultProvider;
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
		JCMethodDecl newMethod = HandleSetter.createSetter(toJavacModifier(job.accessInners), deprecate, fieldNode, maker, setterName, bfd.name, bfd.nameOfSetFlag, job.oldChain, job.sourceNode, methodAnns, bfd.annotations);
		recursiveSetGeneratedBy(newMethod, job.sourceNode);
		if (job.sourceNode.up().getKind() == Kind.METHOD) {
			copyJavadocFromParam(bfd.originalFieldNode.up(), newMethod, bfd.name.toString());
		} else {
			copyJavadoc(bfd.originalFieldNode, newMethod, CopyJavadoc.SETTER, true);
		}
		
		injectMethod(job.builderType, newMethod);
	}
	
	private void copyJavadocFromParam(JavacNode from, JCMethodDecl to, String param) {
		try {
			JCCompilationUnit cu = ((JCCompilationUnit) from.top().get());
			String methodComment = Javac.getDocComment(cu, from.get());
			String newJavadoc = addReturnsThisIfNeeded(getParamJavadoc(methodComment, param));
			Javac.setDocComment(cu, to, newJavadoc);
		} catch (Exception ignore) {}
	}	
	
	public JavacNode makeBuilderClass(BuilderJob job) {
		//boolean isStatic, JavacNode source, JavacNode tdParent, String builderClassName, List<JCTypeParameter> typeParams, JCAnnotation ast, AccessLevel access) {
		//isStatic, annotationNode, tdParent, builderClassName, typeParams, ast, accessForOuters
		JavacTreeMaker maker = job.getTreeMaker();
		int modifiers = toJavacModifier(job.accessOuters);
		if (job.isStatic) modifiers |= Flags.STATIC;
		JCModifiers mods = maker.Modifiers(modifiers);
		JCClassDecl builder = maker.ClassDef(mods, job.getBuilderClassName(), job.copyTypeParams(), null, List.<JCExpression>nil(), List.<JCTree>nil());
		recursiveSetGeneratedBy(builder, job.sourceNode);
		return injectType(job.parentType, builder);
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
	 * @param setterPrefix Explicitly requested setter prefix.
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
			if (node.get() instanceof JCVariableDecl) {
				type = ((JCVariableDecl) node.get()).vartype;
			}
			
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
}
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
      "search": "import com.sun.tools.javac.tree.JCTree.JCMethodDecl;",
      "replace": "import com.sun.tools.javac.tree.JCTree.JCMethodDecl;\nimport com.sun.tools.javac.tree.JCTree.JCVariableDecl;"
    },
    {
      "file": "src/core/lombok/javac/handlers/HandleBuilder.java",
      "search": "List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);",
      "replace": "List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);\n\t\tJCVariableDecl originalVar = (JCVariableDecl) bfd.originalFieldNode.get();\n\t\tfor (JCAnnotation ann : originalVar.mods.annotations) {\n\t\t\tif (ann.annotationType != null) {\n\t\t\t\tString annType = ann.annotationType.toString();\n\t\t\t\tif (\"jakarta.annotation.Nullable\".equals(annType) || \"jakarta.annotation.Nonnull\".equals(annType)) {\n\t\t\t\t\tboolean already = false;\n\t\t\t\t\tfor (JCAnnotation a : methodAnns) {\n\t\t\t\t\t\tif (a.annotationType != null && a.annotationType.toString().equals(annType)) {\n\t\t\t\t\t\t\talready = true;\n\t\t\t\t\t\t\tbreak;\n\t\t\t\t\t\t}\n\t\t\t\t\t}\n\t\t\t\t\tif (!already) methodAnns = List.append(methodAnns, ann);\n\t\t\t\t}\n\t\t\t}\n\t\t}"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 1: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index ed7d284..1a4821b 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -43,6 +43,7 @@ import com.sun.tools.javac.tree.JCTree.JCIdent;
 import com.sun.tools.javac.tree.JCTree.JCIf;
 import com.sun.tools.javac.tree.JCTree.JCLiteral;
 import com.sun.tools.javac.tree.JCTree.JCMethodDecl;
+import com.sun.tools.javac.tree.JCTree.JCVariableDecl;
 import com.sun.tools.javac.tree.JCTree.JCMethodInvocation;
 import com.sun.tools.javac.tree.JCTree.JCModifiers;
 import com.sun.tools.javac.tree.JCTree.JCNewArray;
@@ -931,6 +932,22 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 		JavacTreeMaker maker = fieldNode.getTreeMaker();
 		
 		List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);
+		JCVariableDecl originalVar = (JCVariableDecl) bfd.originalFieldNode.get();
+		for (JCAnnotation ann : originalVar.mods.annotations) {
+			if (ann.annotationType != null) {
+				String annType = ann.annotationType.toString();
+				if ("jakarta.annotation.Nullable".equals(annType) || "jakarta.annotation.Nonnull".equals(annType)) {
+					boolean already = false;
+					for (JCAnnotation a : methodAnns) {
+						if (a.annotationType != null && a.annotationType.toString().equals(annType)) {
+							already = true;
+							break;
+						}
+					}
+					if (!already) methodAnns = List.append(methodAnns, ann);
+				}
+			}
+		}
 		JCMethodDecl newMethod = HandleSetter.createSetter(toJavacModifier(job.accessInners), deprecate, fieldNode, maker, setterName, bfd.name, bfd.nameOfSetFlag, job.oldChain, job.sourceNode, methodAnns, bfd.annotations);
 		recursiveSetGeneratedBy(newMethod, job.sourceNode);
 		if (job.sourceNode.up().getKind() == Kind.METHOD) {
```
</details>

<details>
<summary><b>Attempt 1: Compile / Test Error</b></summary>

```text
WARNING: System::setSecurityManager will be removed in a future release
Compile errors: 
----------
3. ERROR in /testbed/src/core/lombok/javac/handlers/HandleBuilder.java (at line 947)
					if (!already) methodAnns = List.append(methodAnns, ann);
					                                ^^^^^^
The method append(Object) in the type List is not applicable for the arguments (List<JCTree.JCAnnotation>, JCTree.JCAnnotation)
----------
```
</details>

### Repair Attempt 2 (`partial_search_match`)
- **Warnings:** Search block not matched in src/core/lombok/javac/handlers/HandleBuilder.java
<details>
<summary><b>Attempt 2: User Prompt</b></summary>

```text
Your patch failed repository compilation / Checkstyle verification inside the target build environment.
Build error output:
```text
WARNING: System::setSecurityManager will be removed in a future release
Compile errors: 
----------
3. ERROR in /testbed/src/core/lombok/javac/handlers/HandleBuilder.java (at line 947)
					if (!already) methodAnns = List.append(methodAnns, ann);
					                                ^^^^^^
The method append(Object) in the type List is not applicable for the arguments (List<JCTree.JCAnnotation>, JCTree.JCAnnotation)
----------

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
      "search": "import com.sun.tools.javac.tree.JCTree.JCMethodDecl;",
      "replace": "import com.sun.tools.javac.tree.JCTree.JCMethodDecl;\nimport com.sun.tools.javac.tree.JCTree.JCVariableDecl;"
    },
    {
      "file": "src/core/lombok/javac/handlers/HandleBuilder.java",
      "search": "List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);",
      "replace": "com.sun.tools.javac.util.List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);\n\t\tJCVariableDecl originalVar = (JCVariableDecl) bfd.originalFieldNode.get();\n\t\tfor (JCAnnotation ann : originalVar.mods.annotations) {\n\t\t\tif (ann.annotationType != null) {\n\t\t\t\tString annType = ann.annotationType.toString();\n\t\t\t\tif (\"jakarta.annotation.Nullable\".equals(annType) || \"jakarta.annotation.Nonnull\".equals(annType)) {\n\t\t\t\t\tboolean already = false;\n\t\t\t\t\tfor (JCAnnotation a : methodAnns) {\n\t\t\t\t\t\tif (a.annotationType != null && a.annotationType.toString().equals(annType)) {\n\t\t\t\t\t\t\talready = true;\n\t\t\t\t\t\t\tbreak;\n\t\t\t\t\t\t}\n\t\t\t\t\t}\n\t\t\t\t\tif (!already) methodAnns = methodAnns.append(ann);\n\t\t\t\t}\n\t\t\t}\n\t\t}"
    },
    {
      "file": "src/core/lombok/javac/handlers/HandleBuilder.java",
      "search": "if (!already) methodAnns = List.append(methodAnns, ann);",
      "replace": "if (!already) methodAnns = methodAnns.append(ann);"
    }
  ]
}
```
</details>

### Repair Attempt 3 (`compile_passed`)
<details>
<summary><b>Attempt 3: User Prompt</b></summary>

```text
One or more of your `search` blocks did not match verbatim. Unmatched edit warnings: Search block not matched in src/core/lombok/javac/handlers/HandleBuilder.java. Every `search` block MUST match verbatim against the ORIGINAL unpatched `base_commit` file contents provided above (NOT against your previous patches). Return a complete updated JSON `edits` list.
```
</details>

<details>
<summary><b>Attempt 3: Raw LLM Response</b></summary>

```text
{
  "edits": [
    {
      "file": "src/core/lombok/javac/handlers/HandleBuilder.java",
      "search": "import com.sun.tools.javac.tree.JCTree.JCMethodDecl;",
      "replace": "import com.sun.tools.javac.tree.JCTree.JCMethodDecl;\nimport com.sun.tools.javac.tree.JCTree.JCVariableDecl;"
    },
    {
      "file": "src/core/lombok/javac/handlers/HandleBuilder.java",
      "search": "List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);",
      "replace": "com.sun.tools.javac.util.List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);\n\t\tJCVariableDecl originalVar = (JCVariableDecl) bfd.originalFieldNode.get();\n\t\tfor (JCAnnotation ann : originalVar.mods.annotations) {\n\t\t\tif (ann.annotationType != null) {\n\t\t\t\tString annType = ann.annotationType.toString();\n\t\t\t\tif (\"jakarta.annotation.Nullable\".equals(annType) || \"jakarta.annotation.Nonnull\".equals(annType)) {\n\t\t\t\t\tboolean already = false;\n\t\t\t\t\tfor (JCAnnotation a : methodAnns) {\n\t\t\t\t\t\tif (a.annotationType != null && a.annotationType.toString().equals(annType)) {\n\t\t\t\t\t\t\talready = true;\n\t\t\t\t\t\t\tbreak;\n\t\t\t\t\t\t}\n\t\t\t\t\t}\n\t\t\t\t\tif (!already) methodAnns = methodAnns.append(ann);\n\t\t\t\t}\n\t\t\t}\n\t\t}"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 3: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index ed7d284..6299a3b 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -43,6 +43,7 @@ import com.sun.tools.javac.tree.JCTree.JCIdent;
 import com.sun.tools.javac.tree.JCTree.JCIf;
 import com.sun.tools.javac.tree.JCTree.JCLiteral;
 import com.sun.tools.javac.tree.JCTree.JCMethodDecl;
+import com.sun.tools.javac.tree.JCTree.JCVariableDecl;
 import com.sun.tools.javac.tree.JCTree.JCMethodInvocation;
 import com.sun.tools.javac.tree.JCTree.JCModifiers;
 import com.sun.tools.javac.tree.JCTree.JCNewArray;
@@ -930,7 +931,23 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 		
 		JavacTreeMaker maker = fieldNode.getTreeMaker();
 		
-		List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);
+		com.sun.tools.javac.util.List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);
+		JCVariableDecl originalVar = (JCVariableDecl) bfd.originalFieldNode.get();
+		for (JCAnnotation ann : originalVar.mods.annotations) {
+			if (ann.annotationType != null) {
+				String annType = ann.annotationType.toString();
+				if ("jakarta.annotation.Nullable".equals(annType) || "jakarta.annotation.Nonnull".equals(annType)) {
+					boolean already = false;
+					for (JCAnnotation a : methodAnns) {
+						if (a.annotationType != null && a.annotationType.toString().equals(annType)) {
+							already = true;
+							break;
+						}
+					}
+					if (!already) methodAnns = methodAnns.append(ann);
+				}
+			}
+		}
 		JCMethodDecl newMethod = HandleSetter.createSetter(toJavacModifier(job.accessInners), deprecate, fieldNode, maker, setterName, bfd.name, bfd.nameOfSetFlag, job.oldChain, job.sourceNode, methodAnns, bfd.annotations);
 		recursiveSetGeneratedBy(newMethod, job.sourceNode);
 		if (job.sourceNode.up().getKind() == Kind.METHOD) {
```
</details>

### Repair Attempt 4 (`compile_failed`)
<details>
<summary><b>Attempt 4: User Prompt</b></summary>

```text
Your previous patch failed Stage-3 SWE-bench verification tests.
Previous patch that was evaluated:
```diff
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index ed7d284..6299a3b 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -43,6 +43,7 @@ import com.sun.tools.javac.tree.JCTree.JCIdent;
 import com.sun.tools.javac.tree.JCTree.JCIf;
 import com.sun.tools.javac.tree.JCTree.JCLiteral;
 import com.sun.tools.javac.tree.JCTree.JCMethodDecl;
+import com.sun.tools.javac.tree.JCTree.JCVariableDecl;
 import com.sun.tools.javac.tree.JCTree.JCMethodInvocation;
 import com.sun.tools.javac.tree.JCTree.JCModifiers;
 import com.sun.tools.javac.tree.JCTree.JCNewArray;
@@ -930,7 +931,23 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 		
 		JavacTreeMaker maker = fieldNode.getTreeMaker();
 		
-		List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);
+		com.sun.tools.javac.util.List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);
+		JCVariableDecl originalVar = (JCVariableDecl) bfd.originalFieldNode.get();
+		for (JCAnnotation ann : originalVar.mods.annotations) {
+			if (ann.annotationType != null) {
+				String annType = ann.annotationType.toString();
+				if ("jakarta.annotation.Nullable".equals(annType) || "jakarta.annotation.Nonnull".equals(annType)) {
+					boolean already = false;
+					for (JCAnnotation a : methodAnns) {
+						if (a.annotationType != null && a.annotationType.toString().equals(annType)) {
+							already = true;
+							break;
+						}
+					}
+					if (!already) methodAnns = methodAnns.append(ann);
+				}
+			}
+		}
 		JCMethodDecl newMethod = HandleSetter.createSetter(toJavacModifier(job.accessInners), deprecate, fieldNode, maker, setterName, bfd.name, bfd.nameOfSetFlag, job.oldChain, job.sourceNode, methodAnns, bfd.annotations);
 		recursiveSetGeneratedBy(newMethod, job.sourceNode);
 		if (job.sourceNode.up().getKind() == Kind.METHOD) {
```
Verification feedback (sanitized):
```text
Stage-3 SWE-bench Verification Failed:
- Patch applied cleanly: Yes
- FAIL_TO_PASS: 0/1 passed
- PASS_TO_PASS: 2/2 passed
- Summary: Failed 1/1 FAIL_TO_PASS test(s)
- Failing FAIL_TO_PASS entries: javac-NullLibrary3.java(lombok.transform.TestWithDelombok)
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
      "search": "List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);",
      "replace": "addCopyableToSetterAnnotation(\"jakarta.annotation.Nullable\");\n\t\taddCopyableToSetterAnnotation(\"jakarta.annotation.Nonnull\");\n\t\tList<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 4: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index ed7d284..c11eb96 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -930,6 +930,8 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 		
 		JavacTreeMaker maker = fieldNode.getTreeMaker();
 		
+		addCopyableToSetterAnnotation("jakarta.annotation.Nullable");
+		addCopyableToSetterAnnotation("jakarta.annotation.Nonnull");
 		List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);
 		JCMethodDecl newMethod = HandleSetter.createSetter(toJavacModifier(job.accessInners), deprecate, fieldNode, maker, setterName, bfd.name, bfd.nameOfSetFlag, job.oldChain, job.sourceNode, methodAnns, bfd.annotations);
 		recursiveSetGeneratedBy(newMethod, job.sourceNode);
```
</details>

<details>
<summary><b>Attempt 4: Compile / Test Error</b></summary>

```text
WARNING: System::setSecurityManager will be removed in a future release
Compile errors: 
----------
2. ERROR in /testbed/src/core/lombok/javac/handlers/HandleBuilder.java (at line 933)
		addCopyableToSetterAnnotation("jakarta.annotation.Nullable");
		^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
The method addCopyableToSetterAnnotation(String) is undefined for the type HandleBuilder
----------
3. ERROR in /testbed/src/core/lombok/javac/handlers/HandleBuilder.java (at line 934)
		addCopyableToSetterAnnotation("jakarta.annotation.Nonnull");
		^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
The method addCopyableToSetterAnnotation(String) is undefined for the type HandleBuilder
----------
```
</details>

### Repair Attempt 5 (`compile_passed`)
<details>
<summary><b>Attempt 5: User Prompt</b></summary>

```text
Your patch failed repository compilation / Checkstyle verification inside the target build environment.
Build error output:
```text
WARNING: System::setSecurityManager will be removed in a future release
Compile errors: 
----------
2. ERROR in /testbed/src/core/lombok/javac/handlers/HandleBuilder.java (at line 933)
		addCopyableToSetterAnnotation("jakarta.annotation.Nullable");
		^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
The method addCopyableToSetterAnnotation(String) is undefined for the type HandleBuilder
----------
3. ERROR in /testbed/src/core/lombok/javac/handlers/HandleBuilder.java (at line 934)
		addCopyableToSetterAnnotation("jakarta.annotation.Nonnull");
		^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
The method addCopyableToSetterAnnotation(String) is undefined for the type HandleBuilder
----------

```
Fix all compiler, API, and Checkstyle issues while editing ONLY the localized files, and return a complete updated JSON `edits` list against the original unpatched file contents.
```
</details>

<details>
<summary><b>Attempt 5: Raw LLM Response</b></summary>

```text
{
  "edits": [
    {
      "file": "src/core/lombok/javac/handlers/HandleBuilder.java",
      "search": "import com.sun.tools.javac.tree.JCTree.JCMethodDecl;",
      "replace": "import com.sun.tools.javac.tree.JCTree.JCMethodDecl;\nimport com.sun.tools.javac.tree.JCTree.JCVariableDecl;"
    },
    {
      "file": "src/core/lombok/javac/handlers/HandleBuilder.java",
      "search": "List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);",
      "replace": "List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);\n\tJCVariableDecl originalVar = (JCVariableDecl) bfd.originalFieldNode.get();\n\tfor (JCAnnotation ann : originalVar.mods.annotations) {\n\t\tif (ann.annotationType != null) {\n\t\t\tString annType = ann.annotationType.toString();\n\t\t\tif (\"jakarta.annotation.Nullable\".equals(annType) || \"jakarta.annotation.Nonnull\".equals(annType)) {\n\t\t\t\tboolean already = false;\n\t\t\t\tfor (JCAnnotation a : methodAnns) {\n\t\t\t\t\tif (a.annotationType != null && a.annotationType.toString().equals(annType)) {\n\t\t\t\t\t\talready = true;\n\t\t\t\t\t\tbreak;\n\t\t\t\t\t}\n\t\t\t\t}\n\t\t\t\tif (!already) methodAnns = methodAnns.append(ann);\n\t\t\t}\n\t\t}\n\t}"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 5: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index ed7d284..e2842a6 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -43,6 +43,7 @@ import com.sun.tools.javac.tree.JCTree.JCIdent;
 import com.sun.tools.javac.tree.JCTree.JCIf;
 import com.sun.tools.javac.tree.JCTree.JCLiteral;
 import com.sun.tools.javac.tree.JCTree.JCMethodDecl;
+import com.sun.tools.javac.tree.JCTree.JCVariableDecl;
 import com.sun.tools.javac.tree.JCTree.JCMethodInvocation;
 import com.sun.tools.javac.tree.JCTree.JCModifiers;
 import com.sun.tools.javac.tree.JCTree.JCNewArray;
@@ -931,6 +932,22 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 		JavacTreeMaker maker = fieldNode.getTreeMaker();
 		
 		List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);
+	JCVariableDecl originalVar = (JCVariableDecl) bfd.originalFieldNode.get();
+	for (JCAnnotation ann : originalVar.mods.annotations) {
+		if (ann.annotationType != null) {
+			String annType = ann.annotationType.toString();
+			if ("jakarta.annotation.Nullable".equals(annType) || "jakarta.annotation.Nonnull".equals(annType)) {
+				boolean already = false;
+				for (JCAnnotation a : methodAnns) {
+					if (a.annotationType != null && a.annotationType.toString().equals(annType)) {
+						already = true;
+						break;
+					}
+				}
+				if (!already) methodAnns = methodAnns.append(ann);
+			}
+		}
+	}
 		JCMethodDecl newMethod = HandleSetter.createSetter(toJavacModifier(job.accessInners), deprecate, fieldNode, maker, setterName, bfd.name, bfd.nameOfSetFlag, job.oldChain, job.sourceNode, methodAnns, bfd.annotations);
 		recursiveSetGeneratedBy(newMethod, job.sourceNode);
 		if (job.sourceNode.up().getKind() == Kind.METHOD) {
```
</details>

### Repair Attempt 6 (`compile_passed`)
<details>
<summary><b>Attempt 6: User Prompt</b></summary>

```text
Your previous patch failed Stage-3 SWE-bench verification tests.
Previous patch that was evaluated:
```diff
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index ed7d284..e2842a6 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -43,6 +43,7 @@ import com.sun.tools.javac.tree.JCTree.JCIdent;
 import com.sun.tools.javac.tree.JCTree.JCIf;
 import com.sun.tools.javac.tree.JCTree.JCLiteral;
 import com.sun.tools.javac.tree.JCTree.JCMethodDecl;
+import com.sun.tools.javac.tree.JCTree.JCVariableDecl;
 import com.sun.tools.javac.tree.JCTree.JCMethodInvocation;
 import com.sun.tools.javac.tree.JCTree.JCModifiers;
 import com.sun.tools.javac.tree.JCTree.JCNewArray;
@@ -931,6 +932,22 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 		JavacTreeMaker maker = fieldNode.getTreeMaker();
 		
 		List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);
+	JCVariableDecl originalVar = (JCVariableDecl) bfd.originalFieldNode.get();
+	for (JCAnnotation ann : originalVar.mods.annotations) {
+		if (ann.annotationType != null) {
+			String annType = ann.annotationType.toString();
+			if ("jakarta.annotation.Nullable".equals(annType) || "jakarta.annotation.Nonnull".equals(annType)) {
+				boolean already = false;
+				for (JCAnnotation a : methodAnns) {
+					if (a.annotationType != null && a.annotationType.toString().equals(annType)) {
+						already = true;
+						break;
+					}
+				}
+				if (!already) methodAnns = methodAnns.append(ann);
+			}
+		}
+	}
 		JCMethodDecl newMethod = HandleSetter.createSetter(toJavacModifier(job.accessInners), deprecate, fieldNode, maker, setterName, bfd.name, bfd.nameOfSetFlag, job.oldChain, job.sourceNode, methodAnns, bfd.annotations);
 		recursiveSetGeneratedBy(newMethod, job.sourceNode);
 		if (job.sourceNode.up().getKind() == Kind.METHOD) {
```
Verification feedback (sanitized):
```text
Stage-3 SWE-bench Verification Failed:
- Patch applied cleanly: Yes
- FAIL_TO_PASS: 0/1 passed
- PASS_TO_PASS: 2/2 passed
- Summary: Failed 1/1 FAIL_TO_PASS test(s)
- Failing FAIL_TO_PASS entries: javac-NullLibrary3.java(lombok.transform.TestWithDelombok)
```
Carefully re-read the Issue Description and diagnose why your previous patch failed these tests.
Keep any edits from your previous patch that are still required, add/revise edits for the remaining issue, and return a COMPLETE updated JSON `edits` list whose `search` blocks match verbatim against the ORIGINAL unpatched `base_commit` file contents (NOT against your previous patch).
```
</details>

<details>
<summary><b>Attempt 6: Raw LLM Response</b></summary>

```text
{
  "edits": [
    {
      "file": "src/core/lombok/javac/handlers/HandleBuilder.java",
      "search": "import com.sun.tools.javac.tree.JCTree.JCMethodDecl;",
      "replace": "import com.sun.tools.javac.tree.JCTree.JCMethodDecl;\nimport com.sun.tools.javac.tree.JCTree.JCVariableDecl;"
    },
    {
      "file": "src/core/lombok/javac/handlers/HandleBuilder.java",
      "search": "\tList<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);",
      "replace": "\tList<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);\n\tJCVariableDecl originalVar = (JCVariableDecl) bfd.originalFieldNode.get();\n\tfor (JCAnnotation ann : originalVar.mods.annotations) {\n\t\tif (ann.annotationType != null) {\n\t\t\tString annType = ann.annotationType.toString();\n\t\t\tif (\"jakarta.annotation.Nullable\".equals(annType) || \"jakarta.annotation.Nonnull\".equals(annType)) {\n\t\t\t\t// Add to method annotations if not already present\n\t\t\t\tboolean alreadyMethod = false;\n\t\t\t\tfor (JCAnnotation a : methodAnns) {\n\t\t\t\t\tif (a.annotationType != null && a.annotationType.toString().equals(annType)) {\n\t\t\t\t\t\talreadyMethod = true;\n\t\t\t\t\t\tbreak;\n\t\t\t\t\t}\n\t\t\t\t}\n\t\t\t\tif (!alreadyMethod) methodAnns = methodAnns.append(ann);\n\n\t\t\t\t// Add to field (parameter) annotations if not already present\n\t\t\t\tList<JCAnnotation> fieldAnns = bfd.annotations;\n\t\t\t\tboolean alreadyField = false;\n\t\t\t\tfor (JCAnnotation a : fieldAnns) {\n\t\t\t\t\tif (a.annotationType != null && a.annotationType.toString().equals(annType)) {\n\t\t\t\t\t\talreadyField = true;\n\t\t\t\t\t\tbreak;\n\t\t\t\t\t}\n\t\t\t\t}\n\t\t\t\tif (!alreadyField) fieldAnns = fieldAnns.append(ann);\n\t\t\t\tbfd.annotations = fieldAnns;\n\t\t\t}\n\t\t}\n\t}"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 6: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index ed7d284..62bc648 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -43,6 +43,7 @@ import com.sun.tools.javac.tree.JCTree.JCIdent;
 import com.sun.tools.javac.tree.JCTree.JCIf;
 import com.sun.tools.javac.tree.JCTree.JCLiteral;
 import com.sun.tools.javac.tree.JCTree.JCMethodDecl;
+import com.sun.tools.javac.tree.JCTree.JCVariableDecl;
 import com.sun.tools.javac.tree.JCTree.JCMethodInvocation;
 import com.sun.tools.javac.tree.JCTree.JCModifiers;
 import com.sun.tools.javac.tree.JCTree.JCNewArray;
@@ -931,6 +932,35 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 		JavacTreeMaker maker = fieldNode.getTreeMaker();
 		
 		List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);
+	JCVariableDecl originalVar = (JCVariableDecl) bfd.originalFieldNode.get();
+	for (JCAnnotation ann : originalVar.mods.annotations) {
+		if (ann.annotationType != null) {
+			String annType = ann.annotationType.toString();
+			if ("jakarta.annotation.Nullable".equals(annType) || "jakarta.annotation.Nonnull".equals(annType)) {
+				// Add to method annotations if not already present
+				boolean alreadyMethod = false;
+				for (JCAnnotation a : methodAnns) {
+					if (a.annotationType != null && a.annotationType.toString().equals(annType)) {
+						alreadyMethod = true;
+						break;
+					}
+				}
+				if (!alreadyMethod) methodAnns = methodAnns.append(ann);
+
+				// Add to field (parameter) annotations if not already present
+				List<JCAnnotation> fieldAnns = bfd.annotations;
+				boolean alreadyField = false;
+				for (JCAnnotation a : fieldAnns) {
+					if (a.annotationType != null && a.annotationType.toString().equals(annType)) {
+						alreadyField = true;
+						break;
+					}
+				}
+				if (!alreadyField) fieldAnns = fieldAnns.append(ann);
+				bfd.annotations = fieldAnns;
+			}
+		}
+	}
 		JCMethodDecl newMethod = HandleSetter.createSetter(toJavacModifier(job.accessInners), deprecate, fieldNode, maker, setterName, bfd.name, bfd.nameOfSetFlag, job.oldChain, job.sourceNode, methodAnns, bfd.annotations);
 		recursiveSetGeneratedBy(newMethod, job.sourceNode);
 		if (job.sourceNode.up().getKind() == Kind.METHOD) {
```
</details>

## Stage-3 Verification Attempts
| Verification Attempt | Feedback Mode | Applied | F2P | P2P | Resolved | Eval Latency |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `none (zero-oracle)` | ✅ Yes | 0/1 | 2/2 | ❌ No | 77.44s |
| 2 | `sanitized` | ✅ Yes | 0/1 | 2/2 | ❌ No | 74.65s |
| 3 | `sanitized` | ✅ Yes | 0/1 | 2/2 | ❌ No | 72.84s |

### Verification Attempt 1 (Failed)
- **Failure Reason:** Failed 1/1 FAIL_TO_PASS test(s)
<details>
<summary><b>Verification Attempt 1: Evaluated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index ed7d284..6299a3b 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -43,6 +43,7 @@ import com.sun.tools.javac.tree.JCTree.JCIdent;
 import com.sun.tools.javac.tree.JCTree.JCIf;
 import com.sun.tools.javac.tree.JCTree.JCLiteral;
 import com.sun.tools.javac.tree.JCTree.JCMethodDecl;
+import com.sun.tools.javac.tree.JCTree.JCVariableDecl;
 import com.sun.tools.javac.tree.JCTree.JCMethodInvocation;
 import com.sun.tools.javac.tree.JCTree.JCModifiers;
 import com.sun.tools.javac.tree.JCTree.JCNewArray;
@@ -930,7 +931,23 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 		
 		JavacTreeMaker maker = fieldNode.getTreeMaker();
 		
-		List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);
+		com.sun.tools.javac.util.List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);
+		JCVariableDecl originalVar = (JCVariableDecl) bfd.originalFieldNode.get();
+		for (JCAnnotation ann : originalVar.mods.annotations) {
+			if (ann.annotationType != null) {
+				String annType = ann.annotationType.toString();
+				if ("jakarta.annotation.Nullable".equals(annType) || "jakarta.annotation.Nonnull".equals(annType)) {
+					boolean already = false;
+					for (JCAnnotation a : methodAnns) {
+						if (a.annotationType != null && a.annotationType.toString().equals(annType)) {
+							already = true;
+							break;
+						}
+					}
+					if (!already) methodAnns = methodAnns.append(ann);
+				}
+			}
+		}
 		JCMethodDecl newMethod = HandleSetter.createSetter(toJavacModifier(job.accessInners), deprecate, fieldNode, maker, setterName, bfd.name, bfd.nameOfSetFlag, job.oldChain, job.sourceNode, methodAnns, bfd.annotations);
 		recursiveSetGeneratedBy(newMethod, job.sourceNode);
 		if (job.sourceNode.up().getKind() == Kind.METHOD) {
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
- PASS_TO_PASS: 2/2 passed
- Summary: Failed 1/1 FAIL_TO_PASS test(s)
- Failing FAIL_TO_PASS entries: javac-NullLibrary3.java(lombok.transform.TestWithDelombok)
```
</details>

<details>
<summary><b>Verification Attempt 2: Evaluated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index ed7d284..e2842a6 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -43,6 +43,7 @@ import com.sun.tools.javac.tree.JCTree.JCIdent;
 import com.sun.tools.javac.tree.JCTree.JCIf;
 import com.sun.tools.javac.tree.JCTree.JCLiteral;
 import com.sun.tools.javac.tree.JCTree.JCMethodDecl;
+import com.sun.tools.javac.tree.JCTree.JCVariableDecl;
 import com.sun.tools.javac.tree.JCTree.JCMethodInvocation;
 import com.sun.tools.javac.tree.JCTree.JCModifiers;
 import com.sun.tools.javac.tree.JCTree.JCNewArray;
@@ -931,6 +932,22 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 		JavacTreeMaker maker = fieldNode.getTreeMaker();
 		
 		List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);
+	JCVariableDecl originalVar = (JCVariableDecl) bfd.originalFieldNode.get();
+	for (JCAnnotation ann : originalVar.mods.annotations) {
+		if (ann.annotationType != null) {
+			String annType = ann.annotationType.toString();
+			if ("jakarta.annotation.Nullable".equals(annType) || "jakarta.annotation.Nonnull".equals(annType)) {
+				boolean already = false;
+				for (JCAnnotation a : methodAnns) {
+					if (a.annotationType != null && a.annotationType.toString().equals(annType)) {
+						already = true;
+						break;
+					}
+				}
+				if (!already) methodAnns = methodAnns.append(ann);
+			}
+		}
+	}
 		JCMethodDecl newMethod = HandleSetter.createSetter(toJavacModifier(job.accessInners), deprecate, fieldNode, maker, setterName, bfd.name, bfd.nameOfSetFlag, job.oldChain, job.sourceNode, methodAnns, bfd.annotations);
 		recursiveSetGeneratedBy(newMethod, job.sourceNode);
 		if (job.sourceNode.up().getKind() == Kind.METHOD) {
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
- PASS_TO_PASS: 2/2 passed
- Summary: Failed 1/1 FAIL_TO_PASS test(s)
- Failing FAIL_TO_PASS entries: javac-NullLibrary3.java(lombok.transform.TestWithDelombok)
```
</details>

<details>
<summary><b>Verification Attempt 3: Evaluated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index ed7d284..62bc648 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -43,6 +43,7 @@ import com.sun.tools.javac.tree.JCTree.JCIdent;
 import com.sun.tools.javac.tree.JCTree.JCIf;
 import com.sun.tools.javac.tree.JCTree.JCLiteral;
 import com.sun.tools.javac.tree.JCTree.JCMethodDecl;
+import com.sun.tools.javac.tree.JCTree.JCVariableDecl;
 import com.sun.tools.javac.tree.JCTree.JCMethodInvocation;
 import com.sun.tools.javac.tree.JCTree.JCModifiers;
 import com.sun.tools.javac.tree.JCTree.JCNewArray;
@@ -931,6 +932,35 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 		JavacTreeMaker maker = fieldNode.getTreeMaker();
 		
 		List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);
+	JCVariableDecl originalVar = (JCVariableDecl) bfd.originalFieldNode.get();
+	for (JCAnnotation ann : originalVar.mods.annotations) {
+		if (ann.annotationType != null) {
+			String annType = ann.annotationType.toString();
+			if ("jakarta.annotation.Nullable".equals(annType) || "jakarta.annotation.Nonnull".equals(annType)) {
+				// Add to method annotations if not already present
+				boolean alreadyMethod = false;
+				for (JCAnnotation a : methodAnns) {
+					if (a.annotationType != null && a.annotationType.toString().equals(annType)) {
+						alreadyMethod = true;
+						break;
+					}
+				}
+				if (!alreadyMethod) methodAnns = methodAnns.append(ann);
+
+				// Add to field (parameter) annotations if not already present
+				List<JCAnnotation> fieldAnns = bfd.annotations;
+				boolean alreadyField = false;
+				for (JCAnnotation a : fieldAnns) {
+					if (a.annotationType != null && a.annotationType.toString().equals(annType)) {
+						alreadyField = true;
+						break;
+					}
+				}
+				if (!alreadyField) fieldAnns = fieldAnns.append(ann);
+				bfd.annotations = fieldAnns;
+			}
+		}
+	}
 		JCMethodDecl newMethod = HandleSetter.createSetter(toJavacModifier(job.accessInners), deprecate, fieldNode, maker, setterName, bfd.name, bfd.nameOfSetFlag, job.oldChain, job.sourceNode, methodAnns, bfd.annotations);
 		recursiveSetGeneratedBy(newMethod, job.sourceNode);
 		if (job.sourceNode.up().getKind() == Kind.METHOD) {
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
### Base Commit: 984cd1d5cf0af7263efaf167dc308ab59406cd68
### Bytecode Analysis Scope: Pre-loaded in active SootUp MCP session (all application modules & dependencies ready; pass FQCN or simple class names directly)

### Problem Statement:
[FEATURE]  Support Jakarta Nonnull/Nullable annotations
I ran into an issue with using Jakarta's `@Nullable` instead of javax (or checker).

I tried to add the config property :
```
lombok.addNullAnnotations = CUSTOM:jakarta.annotation.Nonnull:jakarta.annotation.Nullable
```

And it seems to partially work (e.g. for return values), but when using `@Builder` the  `@Nullable` is not copied to the parameter of the generated method `first()` on the Builder.

```
import jakarta.annotation.Nullable;
import java.util.List;
import lombok.Builder;
import lombok.Value;

@Value
@Builder
public class JakartaExample {

    @Nullable
    List<String> first;

}
```

I'd expect 

```
public JakartaExample.JakartaExampleBuilder first(@Nullable final List<String> first) {
      this.first = first;
      return this;
}
```
as a builder method, but currently the `@Nullable` is not copied (it does work for `javax` and `checkerframework` as expected)

Not sure if it's important, but if I use the javax or checker annotations the `@Nullable` is copied, even when `lombok.addNullAnnotations` has the custom value mentioned above. So it seems some annotations are copied by default, regardless of the value of `lombok.addNullAnnotations`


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
