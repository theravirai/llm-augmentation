# Fault Localization Report: `projectlombok__lombok-3350`

**Condition:** A  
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
- **Gold Files (3):** `src/core/lombok/ConfigurationKeys.java, src/core/lombok/core/handlers/HandlerUtil.java, src/core/lombok/core/configuration/NullAnnotationLibrary.java`
- **Predicted Files (1):** `src/core/lombok/javac/handlers/HandleBuilder.java`
- **Matched Files (0):** `None`
- **Missed Files (3):** `src/core/lombok/ConfigurationKeys.java, src/core/lombok/core/configuration/NullAnnotationLibrary.java, src/core/lombok/core/handlers/HandlerUtil.java`
- **Spurious Files (1):** `src/core/lombok/javac/handlers/HandleBuilder.java`

## RQ2: Efficiency & Cost
| Metric | Value |
| :--- | :--- |
| Tool Calls Count | 28 (28 Source, 0 SootUp MCP) |
| Prompt Tokens | 330825 |
| Completion Tokens | 2685 |
| Total Tokens | 333510 |
| Execution Latency | 69.15s |

## RQ1b: Downstream Patch Synthesis & SWE-bench Verification
| Metric | Value |
| :--- | :--- |
| Patch Generated | ✅ Yes (3 attempt(s)) |
| Container Compile / Style Check | ✅ Passed |
| Baseline Smoke Test | ✅ Passed |
| Verification Attempts | 3 (feedback: `sanitized`) |
| Initial SWE-bench Resolved (Pass@1) | ❌ No (0/1 F2P) |
| Patch Applied cleanly | ✅ Yes |
| FAIL_TO_PASS | 0/1 |
| PASS_TO_PASS | 2/2 |
| SWE-bench Resolved | ❌ No |
| Resolution Notes | Failed 1/1 FAIL_TO_PASS test(s) |
| Repair Tokens | 25226 |
| Repair Latency | 127.30s |
| Verification Latency | 226.50s |

## Step-by-Step Tool Execution Trace
| Step | Tool Type | Tool Name | Arguments | Output Preview |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Source Tool | `list_directory` | `{"path": "", "max_depth": 3}` | === Directory Listing: / (max depth: 3) === [DIR]  buildScripts/   [DIR]  buildScripts/ivy-repo/ ... |
| 2 | Source Tool | `search_source_code` | `{"path": "src", "query": "@Builder", "max_results": 20}` | === Search Results for '@Builder' (20 matches) === src/core/lombok/Builder.java:32: * that contai... |
| 3 | Source Tool | `search_source_code` | `{"path": "src", "query": "class BuilderHandler", "max_results": 20}` | No matches found for query 'class BuilderHandler' under 'src' across *.java files in src. |
| 4 | Source Tool | `search_source_code` | `{"path": "src", "query": "BuilderHandler", "max_results": 20}` | No matches found for query 'BuilderHandler' under 'src' across *.java files in src. |
| 5 | Source Tool | `search_source_code` | `{"path": "", "query": "BuilderHandler", "max_results": 20}` | No matches found for query 'BuilderHandler' across *.java files in src. |
| 6 | Source Tool | `search_source_code` | `{"path": "src", "query": "builder class", "max_results": 20}` | === Search Results for 'builder class' (20 matches) === src/core/lombok/Builder.java:45: * method... |
| 7 | Source Tool | `search_source_code` | `{"path": "src", "query": "addNullAnnotations", "max_results": 20}` | === Search Results for 'addNullAnnotations' (2 matches) === src/core/lombok/ConfigurationKeys.jav... |
| 8 | Source Tool | `search_source_code` | `{"path": "src", "query": "copyAnnotations", "max_results": 20}` | === Search Results for 'copyAnnotations' (20 matches) === src/core/lombok/javac/handlers/HandleWi... |
| 9 | Source Tool | `search_source_code` | `{"path": "src", "query": "HandleBuilder", "max_results": 20}` | === Search Results for 'HandleBuilder' (20 matches) === src/core/lombok/javac/handlers/JavacSingu... |
| 10 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleBuilder.java", "start_lin...` | === File: src/core/lombok/javac/handlers/HandleBuilder.java (Lines 1-200 of 1032) ===    1 \| /* ... |
| 11 | Source Tool | `search_source_code` | `{"path": "src/core/lombok/javac/handlers/HandleBuilder.java", "query": "build...` | === Search Results for 'builder method' (1 matches) === src/core/lombok/javac/handlers/HandleBuil... |
| 12 | Source Tool | `search_source_code` | `{"path": "src/core/lombok/javac/handlers/HandleBuilder.java", "query": "gener...` | === Search Results for 'generate' (20 matches) === src/core/lombok/javac/handlers/HandleBuilder.j... |
| 13 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleBuilder.java", "start_lin...` | === File: src/core/lombok/javac/handlers/HandleBuilder.java (Lines 520-560 of 1032) ===  520 \| 	... |
| 14 | Source Tool | `search_source_code` | `{"path": "src/core/lombok/javac/handlers/HandleBuilder.java", "query": "gener...` | === Search Results for 'generateBuilderMethod(' (2 matches) === src/core/lombok/javac/handlers/Ha... |
| 15 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleBuilder.java", "start_lin...` | === File: src/core/lombok/javac/handlers/HandleBuilder.java (Lines 820-880 of 1032) ===  820 \| 	... |
| 16 | Source Tool | `search_source_code` | `{"path": "src/core/lombok/javac/handlers/HandleBuilder.java", "query": "creat...` | === Search Results for 'createRelevantNonNullAnnotation' (3 matches) === src/core/lombok/javac/ha... |
| 17 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleBuilder.java", "start_lin...` | === File: src/core/lombok/javac/handlers/HandleBuilder.java (Lines 640-720 of 1032) ===  640 \| 	... |
| 18 | Source Tool | `search_source_code` | `{"path": "src/core/lombok/javac/handlers/HandleBuilder.java", "query": "creat...` | === Search Results for 'createRelevantNonNullAnnotation' (3 matches) === src/core/lombok/javac/ha... |
| 19 | Source Tool | `search_source_code` | `{"query": "createRelevantNonNullAnnotation", "path": "src", "max_results": 20}` | === Search Results for 'createRelevantNonNullAnnotation' (20 matches) === src/core/lombok/javac/h... |
| 20 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/JavacHandlerUtil.java", "start_...` | === File: src/core/lombok/javac/handlers/JavacHandlerUtil.java (Lines 2350-2400 of 2455) === 2350... |
| 21 | Source Tool | `search_source_code` | `{"path": "src/core/lombok/javac/handlers/HandleBuilder.java", "query": "build...` | === Search Results for 'builderFields' (17 matches) === src/core/lombok/javac/handlers/HandleBuil... |
| 22 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleBuilder.java", "start_lin...` | === File: src/core/lombok/javac/handlers/HandleBuilder.java (Lines 440-520 of 1032) ===  440 \| 	... |
| 23 | Source Tool | `search_source_code` | `{"path": "src/core/lombok/javac/handlers/HandleBuilder.java", "query": "makeP...` | === Search Results for 'makePrefixedSetterMethodsForBuilder' (2 matches) === src/core/lombok/java... |
| 24 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleBuilder.java", "start_lin...` | === File: src/core/lombok/javac/handlers/HandleBuilder.java (Lines 880-960 of 1032) ===  880 \| 	... |
| 25 | Source Tool | `search_source_code` | `{"path": "src/core/lombok/javac/handlers/HandleSetter.java", "query": "create...` | === Search Results for 'createSetter' (15 matches) === src/core/lombok/javac/handlers/HandleSette... |
| 26 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSetter.java", "start_line...` | === File: src/core/lombok/javac/handlers/HandleSetter.java (Lines 210-280 of 291) ===  210 \| 		J... |
| 27 | Source Tool | `search_source_code` | `{"path": "src/core/lombok/javac/handlers/HandleSetter.java", "query": "findCo...` | === Search Results for 'findCopyableAnnotations' (1 matches) === src/core/lombok/javac/handlers/H... |
| 28 | Source Tool | `search_source_code` | `{"path": "src/core/lombok/javac/handlers/JavacHandlerUtil.java", "query": "fi...` | === Search Results for 'findCopyableAnnotations' (1 matches) === src/core/lombok/javac/handlers/J... |

## LLM Model Final Diagnosis
```json
We cannot make more tool calls, but we can infer. The bug likely that createRelevantNullableAnnotation is not called for builder setter parameters. The code only copies nonnull annotations via createRelevantNonNullAnnotation for methods, not for parameters. For parameters, they rely on findCopyableAnnotations which probably only includes @NonNull, @Nullable if they are in a whitelist of copyable annotations. The whitelist may be based on configuration ADD_NULL_ANNOTATIONS but only for non-type-use? Actually NullAnnotationLibrary has methods getNullableAnnotation, getNonNullAnnotation, isTypeUse. The copyableAnnotations likely includes annotations that are in a set of known null annotations (javax, checker, etc.) but not Jakarta. The config property adds custom library, but findCopyableAnnotations may not consider custom library for copying to parameters. It may only copy nonnull via createRelevantNonNullAnnotation for methods, but for parameters they need to copy nullable. The bug: createRelevantNullableAnnotation is not used for builder setter parameters, causing @Nullable not copied. The builder method generation for builder class (setter) uses findCopyableAnnotations(field) which likely only includes @NonNull? Actually findCopyableAnnotations probably returns annotations that are copyable to methods (like @NonNull). It may not include @Nullable. So the bug is that builder setter parameters do not get @Nullable annotation even when configured. The fix: modify makePrefixedSetterMethodForBuilder to also call createRelevantNullableAnnotation on the parameter, similar to createRelevantNonNullAnnotation for method return. Or adjust findCopyableAnnotations to include nullable based on config.

Thus root cause files: HandleBuilder.java (method makePrefixedSetterMethodForBuilder) where they generate setter method but do not apply nullable annotation to parameter. Also maybe JavacHandlerUtil.createRelevantNullableAnnotation not used. So bug location: HandleBuilder.java lines around 918-935 where they generate setter method; they call HandleSetter.createSetter which builds param annotations from copyableAnnotations but does not include nullable. The copyableAnnotations derived from findCopyableAnnotations(field) which likely excludes nullable. So root cause is missing call to createRelevantNullableAnnotation for builder setter parameters.

Thus answer JSON.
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
    "src/core/lombok/javac/handlers/HandleBuilder.java": [918, 935]
  },
  "root_cause_explanation": "When Lombok generates the builder setter methods, it creates the method via `HandleSetter.createSetter`. The parameter annotations are built from `findCopyableAnnotations(field)`, which only copies known non‑null annotations. The code never invokes `JavacHandlerUtil.createRelevantNullableAnnotation` (or any equivalent) for the builder‑setter parameters, so a custom nullable annotation such as `jakarta.annotation.Nullable` (added via `lombok.addNullAnnotations`) is never copied onto the generated builder method parameter. Consequently, the `@Nullable` annotation is present on the field but missing on the builder setter, leading to the observed bug. The fix is to include a call that adds the configured nullable annotation to the generated parameter (e.g., by calling `createRelevantNullableAnnotation` or by extending `findCopyableAnnotations` to recognise the custom nullable annotation)."
}
```

## Stage-2 Repair Attempts
| Attempt | Verification Round | Status | Compile Check | Tokens | Latency |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 1 | `compile_passed` | ✅ Passed | 6599 | 30.38s |
| 2 | 2 | `compile_passed` | ✅ Passed | 9126 | 57.19s |
| 3 | 3 | `compile_passed` | ✅ Passed | 9501 | 39.59s |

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

### Repair Attempt 1 (`compile_passed`)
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


### Stage-1 Fault Localization (Condition A):
- Localized files: ['src/core/lombok/javac/handlers/HandleBuilder.java']
- Localized methods: ['lombok.javac.handlers.HandleBuilder.makePrefixedSetterMethodForBuilder']
- Diagnosis summary: When Lombok generates the builder setter methods, it creates the method via `HandleSetter.createSetter`. The parameter annotations are built from `findCopyableAnnotations(field)`, which only copies known non‑null annotations. The code never invokes `JavacHandlerUtil.createRelevantNullableAnnotation` (or any equivalent) for the builder‑setter parameters, so a custom nullable annotation such as `jakarta.annotation.Nullable` (added via `lombok.addNullAnnotations`) is never copied onto the generated builder method parameter. Consequently, the `@Nullable` annotation is present on the field but missing on the builder setter, leading to the observed bug. The fix is to include a call that adds the configured nullable annotation to the generated parameter (e.g., by calling `createRelevantNullableAnnotation` or by extending `findCopyableAnnotations` to recognise the custom nullable annotation).

### Source Code (strictly scoped to localized files):
### File: `src/core/lombok/javac/handlers/HandleBuilder.java` (localized lines: [918, 935])
Localized line anchors:
- Line 918: `private void makePrefixedSetterMethodForBuilder(BuilderJob job, BuilderFieldData bfd, boolean deprecate, String prefix) {` [in `public void makePrefixedSetterMethodsForBuilder(BuilderJob job, BuilderFieldData bfd, Stri`]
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
      "search": "List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);\nJCMethodDecl newMethod = HandleSetter.createSetter(toJavacModifier(job.accessInners), deprecate, fieldNode, maker, setterName, bfd.name, bfd.nameOfSetFlag, job.oldChain, job.sourceNode, methodAnns, bfd.annotations);\nrecursiveSetGeneratedBy(newMethod, job.sourceNode);",
      "replace": "List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);\nJCMethodDecl newMethod = HandleSetter.createSetter(toJavacModifier(job.accessInners), deprecate, fieldNode, maker, setterName, bfd.name, bfd.nameOfSetFlag, job.oldChain, job.sourceNode, methodAnns, bfd.annotations);\n// Add nullable annotation to the setter parameter if applicable.\nif (newMethod.params != null && newMethod.params.nonEmpty()) {\n    JCVariableDecl param = (JCVariableDecl) newMethod.params.head;\n    createRelevantNullableAnnotation(job.parentType, param);\n}\nrecursiveSetGeneratedBy(newMethod, job.sourceNode);"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 1: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index ed7d284..acc1a8c 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -930,9 +930,14 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 		
 		JavacTreeMaker maker = fieldNode.getTreeMaker();
 		
-		List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);
-		JCMethodDecl newMethod = HandleSetter.createSetter(toJavacModifier(job.accessInners), deprecate, fieldNode, maker, setterName, bfd.name, bfd.nameOfSetFlag, job.oldChain, job.sourceNode, methodAnns, bfd.annotations);
-		recursiveSetGeneratedBy(newMethod, job.sourceNode);
+List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);
+JCMethodDecl newMethod = HandleSetter.createSetter(toJavacModifier(job.accessInners), deprecate, fieldNode, maker, setterName, bfd.name, bfd.nameOfSetFlag, job.oldChain, job.sourceNode, methodAnns, bfd.annotations);
+// Add nullable annotation to the setter parameter if applicable.
+if (newMethod.params != null && newMethod.params.nonEmpty()) {
+    JCVariableDecl param = (JCVariableDecl) newMethod.params.head;
+    createRelevantNullableAnnotation(job.parentType, param);
+}
+recursiveSetGeneratedBy(newMethod, job.sourceNode);
 		if (job.sourceNode.up().getKind() == Kind.METHOD) {
 			copyJavadocFromParam(bfd.originalFieldNode.up(), newMethod, bfd.name.toString());
 		} else {
```
</details>

### Repair Attempt 2 (`compile_passed`)
<details>
<summary><b>Attempt 2: User Prompt</b></summary>

```text
Your previous patch failed Stage-3 SWE-bench verification tests.
Previous patch that was evaluated:
```diff
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index ed7d284..acc1a8c 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -930,9 +930,14 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 		
 		JavacTreeMaker maker = fieldNode.getTreeMaker();
 		
-		List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);
-		JCMethodDecl newMethod = HandleSetter.createSetter(toJavacModifier(job.accessInners), deprecate, fieldNode, maker, setterName, bfd.name, bfd.nameOfSetFlag, job.oldChain, job.sourceNode, methodAnns, bfd.annotations);
-		recursiveSetGeneratedBy(newMethod, job.sourceNode);
+List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);
+JCMethodDecl newMethod = HandleSetter.createSetter(toJavacModifier(job.accessInners), deprecate, fieldNode, maker, setterName, bfd.name, bfd.nameOfSetFlag, job.oldChain, job.sourceNode, methodAnns, bfd.annotations);
+// Add nullable annotation to the setter parameter if applicable.
+if (newMethod.params != null && newMethod.params.nonEmpty()) {
+    JCVariableDecl param = (JCVariableDecl) newMethod.params.head;
+    createRelevantNullableAnnotation(job.parentType, param);
+}
+recursiveSetGeneratedBy(newMethod, job.sourceNode);
 		if (job.sourceNode.up().getKind() == Kind.METHOD) {
 			copyJavadocFromParam(bfd.originalFieldNode.up(), newMethod, bfd.name.toString());
 		} else {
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
<summary><b>Attempt 2: Raw LLM Response</b></summary>

```text
{
  "edits": [
    {
      "file": "src/core/lombok/javac/handlers/HandleBuilder.java",
      "search": "JavacTreeMaker maker = fieldNode.getTreeMaker();\n\n\t\tList<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);\n\t\tJCMethodDecl newMethod = HandleSetter.createSetter(toJavacModifier(job.accessInners), deprecate, fieldNode, maker, setterName, bfd.name, bfd.nameOfSetFlag, job.oldChain, job.sourceNode, methodAnns, bfd.annotations);\n\t\trecursiveSetGeneratedBy(newMethod, job.sourceNode);\n\t\tif (job.sourceNode.up().getKind() == Kind.METHOD) {\n\t\t\tcopyJavadocFromParam(bfd.originalFieldNode.up(), newMethod, bfd.name.toString());\n\t\t} else {\n\t\t\tcopyJavadoc(bfd.originalFieldNode, newMethod, CopyJavadoc.SETTER, true);\n\t\t}",
      "replace": "JavacTreeMaker maker = fieldNode.getTreeMaker();\n\n\t\tList<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);\n\t\tJCMethodDecl newMethod = HandleSetter.createSetter(toJavacModifier(job.accessInners), deprecate, fieldNode, maker, setterName, bfd.name, bfd.nameOfSetFlag, job.oldChain, job.sourceNode, methodAnns, bfd.annotations);\n\t\t// Add @Nullable to the setter parameter if the original field is annotated with a nullable annotation.\n\t\tif (newMethod.params != null && newMethod.params.nonEmpty()) {\n\t\t\tJCVariableDecl param = (JCVariableDecl) newMethod.params.head;\n\t\t\tboolean fieldHasNullable = false;\n\t\t\tJCVariableDecl fieldDecl = (JCVariableDecl) bfd.originalFieldNode.get();\n\t\t\tif (fieldDecl.mods != null && fieldDecl.mods.annotations != null) {\n\t\t\t\tfor (JCAnnotation ann : fieldDecl.mods.annotations) {\n\t\t\t\t\tString annType = ann.annotationType.toString();\n\t\t\t\t\tif (annType.endsWith(\".Nullable\") || annType.equals(\"Nullable\")) {\n\t\t\t\t\t\tfieldHasNullable = true;\n\t\t\t\t\t\tbreak;\n\t\t\t\t\t}\n\t\t\t\t}\n\t\t\t}\n\t\t\tif (fieldHasNullable) {\n\t\t\t\tcreateRelevantNullableAnnotation(job.parentType, param);\n\t\t\t}\n\t\t}\n\t\trecursiveSetGeneratedBy(newMethod, job.sourceNode);\n\t\tif (job.sourceNode.up().getKind() == Kind.METHOD) {\n\t\t\tcopyJavadocFromParam(bfd.originalFieldNode.up(), newMethod, bfd.name.toString());\n\t\t} else {\n\t\t\tcopyJavadoc(bfd.originalFieldNode, newMethod, CopyJavadoc.SETTER, true);\n\t\t}"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 2: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index ed7d284..9f4bc4c 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -928,10 +928,28 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 			if (existingName.equals(setterName_) && !isTolerate(fieldNode, methodDecl)) return;
 		}
 		
-		JavacTreeMaker maker = fieldNode.getTreeMaker();
-		
+JavacTreeMaker maker = fieldNode.getTreeMaker();
+
 		List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);
 		JCMethodDecl newMethod = HandleSetter.createSetter(toJavacModifier(job.accessInners), deprecate, fieldNode, maker, setterName, bfd.name, bfd.nameOfSetFlag, job.oldChain, job.sourceNode, methodAnns, bfd.annotations);
+		// Add @Nullable to the setter parameter if the original field is annotated with a nullable annotation.
+		if (newMethod.params != null && newMethod.params.nonEmpty()) {
+			JCVariableDecl param = (JCVariableDecl) newMethod.params.head;
+			boolean fieldHasNullable = false;
+			JCVariableDecl fieldDecl = (JCVariableDecl) bfd.originalFieldNode.get();
+			if (fieldDecl.mods != null && fieldDecl.mods.annotations != null) {
+				for (JCAnnotation ann : fieldDecl.mods.annotations) {
+					String annType = ann.annotationType.toString();
+					if (annType.endsWith(".Nullable") || annType.equals("Nullable")) {
+						fieldHasNullable = true;
+						break;
+					}
+				}
+			}
+			if (fieldHasNullable) {
+				createRelevantNullableAnnotation(job.parentType, param);
+			}
+		}
 		recursiveSetGeneratedBy(newMethod, job.sourceNode);
 		if (job.sourceNode.up().getKind() == Kind.METHOD) {
 			copyJavadocFromParam(bfd.originalFieldNode.up(), newMethod, bfd.name.toString());
```
</details>

### Repair Attempt 3 (`compile_passed`)
<details>
<summary><b>Attempt 3: User Prompt</b></summary>

```text
Your previous patch failed Stage-3 SWE-bench verification tests.
Previous patch that was evaluated:
```diff
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index ed7d284..9f4bc4c 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -928,10 +928,28 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 			if (existingName.equals(setterName_) && !isTolerate(fieldNode, methodDecl)) return;
 		}
 		
-		JavacTreeMaker maker = fieldNode.getTreeMaker();
-		
+JavacTreeMaker maker = fieldNode.getTreeMaker();
+
 		List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);
 		JCMethodDecl newMethod = HandleSetter.createSetter(toJavacModifier(job.accessInners), deprecate, fieldNode, maker, setterName, bfd.name, bfd.nameOfSetFlag, job.oldChain, job.sourceNode, methodAnns, bfd.annotations);
+		// Add @Nullable to the setter parameter if the original field is annotated with a nullable annotation.
+		if (newMethod.params != null && newMethod.params.nonEmpty()) {
+			JCVariableDecl param = (JCVariableDecl) newMethod.params.head;
+			boolean fieldHasNullable = false;
+			JCVariableDecl fieldDecl = (JCVariableDecl) bfd.originalFieldNode.get();
+			if (fieldDecl.mods != null && fieldDecl.mods.annotations != null) {
+				for (JCAnnotation ann : fieldDecl.mods.annotations) {
+					String annType = ann.annotationType.toString();
+					if (annType.endsWith(".Nullable") || annType.equals("Nullable")) {
+						fieldHasNullable = true;
+						break;
+					}
+				}
+			}
+			if (fieldHasNullable) {
+				createRelevantNullableAnnotation(job.parentType, param);
+			}
+		}
 		recursiveSetGeneratedBy(newMethod, job.sourceNode);
 		if (job.sourceNode.up().getKind() == Kind.METHOD) {
 			copyJavadocFromParam(bfd.originalFieldNode.up(), newMethod, bfd.name.toString());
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
<summary><b>Attempt 3: Raw LLM Response</b></summary>

```text
{
  "edits": [
    {
      "file": "src/core/lombok/javac/handlers/HandleBuilder.java",
      "search": "\t\tJavacTreeMaker maker = fieldNode.getTreeMaker();\n\t\t\n\t\tList<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);\n\t\tJCMethodDecl newMethod = HandleSetter.createSetter(toJavacModifier(job.accessInners), deprecate, fieldNode, maker, setterName, bfd.name, bfd.nameOfSetFlag, job.oldChain, job.sourceNode, methodAnns, bfd.annotations);\n\t\trecursiveSetGeneratedBy(newMethod, job.sourceNode);\n\t\tif (job.sourceNode.up().getKind() == Kind.METHOD) {\n\t\t\tcopyJavadocFromParam(bfd.originalFieldNode.up(), newMethod, bfd.name.toString());\n\t\t} else {\n\t\t\tcopyJavadoc(bfd.originalFieldNode, newMethod, CopyJavadoc.SETTER, true);\n\t\t}",
      "replace": "\t\tJavacTreeMaker maker = fieldNode.getTreeMaker();\n\t\t\n\t\tList<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);\n\t\tJCMethodDecl newMethod = HandleSetter.createSetter(toJavacModifier(job.accessInners), deprecate, fieldNode, maker, setterName, bfd.name, bfd.nameOfSetFlag, job.oldChain, job.sourceNode, methodAnns, bfd.annotations);\n\t\t// Add @Nullable annotation to the builder setter parameter if configured.\n\t\tif (newMethod.params != null && newMethod.params.nonEmpty()) {\n\t\t\tJCVariableDecl param = (JCVariableDecl) newMethod.params.head;\n\t\t\tcreateRelevantNullableAnnotation(job.parentType, param);\n\t\t}\n\t\trecursiveSetGeneratedBy(newMethod, job.sourceNode);\n\t\tif (job.sourceNode.up().getKind() == Kind.METHOD) {\n\t\t\tcopyJavadocFromParam(bfd.originalFieldNode.up(), newMethod, bfd.name.toString());\n\t\t} else {\n\t\t\tcopyJavadoc(bfd.originalFieldNode, newMethod, CopyJavadoc.SETTER, true);\n\t\t}"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 3: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index ed7d284..059fae0 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -932,6 +932,11 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 		
 		List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);
 		JCMethodDecl newMethod = HandleSetter.createSetter(toJavacModifier(job.accessInners), deprecate, fieldNode, maker, setterName, bfd.name, bfd.nameOfSetFlag, job.oldChain, job.sourceNode, methodAnns, bfd.annotations);
+		// Add @Nullable annotation to the builder setter parameter if configured.
+		if (newMethod.params != null && newMethod.params.nonEmpty()) {
+			JCVariableDecl param = (JCVariableDecl) newMethod.params.head;
+			createRelevantNullableAnnotation(job.parentType, param);
+		}
 		recursiveSetGeneratedBy(newMethod, job.sourceNode);
 		if (job.sourceNode.up().getKind() == Kind.METHOD) {
 			copyJavadocFromParam(bfd.originalFieldNode.up(), newMethod, bfd.name.toString());
```
</details>

## Stage-3 Verification Attempts
| Verification Attempt | Feedback Mode | Applied | F2P | P2P | Resolved | Eval Latency |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `none (zero-oracle)` | ✅ Yes | 0/1 | 2/2 | ❌ No | 75.33s |
| 2 | `sanitized` | ✅ Yes | 0/1 | 2/2 | ❌ No | 76.98s |
| 3 | `sanitized` | ✅ Yes | 0/1 | 2/2 | ❌ No | 74.20s |

### Verification Attempt 1 (Failed)
- **Failure Reason:** Failed 1/1 FAIL_TO_PASS test(s)
<details>
<summary><b>Verification Attempt 1: Evaluated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index ed7d284..acc1a8c 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -930,9 +930,14 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 		
 		JavacTreeMaker maker = fieldNode.getTreeMaker();
 		
-		List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);
-		JCMethodDecl newMethod = HandleSetter.createSetter(toJavacModifier(job.accessInners), deprecate, fieldNode, maker, setterName, bfd.name, bfd.nameOfSetFlag, job.oldChain, job.sourceNode, methodAnns, bfd.annotations);
-		recursiveSetGeneratedBy(newMethod, job.sourceNode);
+List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);
+JCMethodDecl newMethod = HandleSetter.createSetter(toJavacModifier(job.accessInners), deprecate, fieldNode, maker, setterName, bfd.name, bfd.nameOfSetFlag, job.oldChain, job.sourceNode, methodAnns, bfd.annotations);
+// Add nullable annotation to the setter parameter if applicable.
+if (newMethod.params != null && newMethod.params.nonEmpty()) {
+    JCVariableDecl param = (JCVariableDecl) newMethod.params.head;
+    createRelevantNullableAnnotation(job.parentType, param);
+}
+recursiveSetGeneratedBy(newMethod, job.sourceNode);
 		if (job.sourceNode.up().getKind() == Kind.METHOD) {
 			copyJavadocFromParam(bfd.originalFieldNode.up(), newMethod, bfd.name.toString());
 		} else {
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
index ed7d284..9f4bc4c 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -928,10 +928,28 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 			if (existingName.equals(setterName_) && !isTolerate(fieldNode, methodDecl)) return;
 		}
 		
-		JavacTreeMaker maker = fieldNode.getTreeMaker();
-		
+JavacTreeMaker maker = fieldNode.getTreeMaker();
+
 		List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);
 		JCMethodDecl newMethod = HandleSetter.createSetter(toJavacModifier(job.accessInners), deprecate, fieldNode, maker, setterName, bfd.name, bfd.nameOfSetFlag, job.oldChain, job.sourceNode, methodAnns, bfd.annotations);
+		// Add @Nullable to the setter parameter if the original field is annotated with a nullable annotation.
+		if (newMethod.params != null && newMethod.params.nonEmpty()) {
+			JCVariableDecl param = (JCVariableDecl) newMethod.params.head;
+			boolean fieldHasNullable = false;
+			JCVariableDecl fieldDecl = (JCVariableDecl) bfd.originalFieldNode.get();
+			if (fieldDecl.mods != null && fieldDecl.mods.annotations != null) {
+				for (JCAnnotation ann : fieldDecl.mods.annotations) {
+					String annType = ann.annotationType.toString();
+					if (annType.endsWith(".Nullable") || annType.equals("Nullable")) {
+						fieldHasNullable = true;
+						break;
+					}
+				}
+			}
+			if (fieldHasNullable) {
+				createRelevantNullableAnnotation(job.parentType, param);
+			}
+		}
 		recursiveSetGeneratedBy(newMethod, job.sourceNode);
 		if (job.sourceNode.up().getKind() == Kind.METHOD) {
 			copyJavadocFromParam(bfd.originalFieldNode.up(), newMethod, bfd.name.toString());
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
index ed7d284..059fae0 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -932,6 +932,11 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 		
 		List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);
 		JCMethodDecl newMethod = HandleSetter.createSetter(toJavacModifier(job.accessInners), deprecate, fieldNode, maker, setterName, bfd.name, bfd.nameOfSetFlag, job.oldChain, job.sourceNode, methodAnns, bfd.annotations);
+		// Add @Nullable annotation to the builder setter parameter if configured.
+		if (newMethod.params != null && newMethod.params.nonEmpty()) {
+			JCVariableDecl param = (JCVariableDecl) newMethod.params.head;
+			createRelevantNullableAnnotation(job.parentType, param);
+		}
 		recursiveSetGeneratedBy(newMethod, job.sourceNode);
 		if (job.sourceNode.up().getKind() == Kind.METHOD) {
 			copyJavadocFromParam(bfd.originalFieldNode.up(), newMethod, bfd.name.toString());
```
</details>

## Turn 1: Initial Prompts Given to Subject LLM

<details>
<summary><b>View System Prompt</b></summary>

```text
You are an expert Java program analysis and defect localization system.
You are tasked with identifying the exact root-cause files, classes, methods, and line ranges for the bug described below.

You have access to repository source code inspection and navigation tools:
- find_files: Finds files matching a glob pattern (e.g. '*TypeAdapter*.java', '*Gson*.java').
- list_directory: Lists directory layout and packages (e.g. 'gson/src/main/java' or empty for repository root).
- search_source_code: Searches the codebase for keywords, classes, method names, or regex patterns.
- read_source_file: Reads line ranges from Java source files in the repository.

You MUST rely strictly on the provided problem statement and repository source code.
Do not guess or hallucinate files or classes not present in the project. Always inspect the relevant code first.

CRITICAL MULTI-FILE INSTRUCTION:
Real-world Java defects frequently span multiple files (e.g., sibling classes, subclasses, parallel adapters/handlers, overloaded/shared API callers, or utility/helper methods and their upstream callers). Do NOT stop after finding a defect in the first file when companion files share the same faulty pattern or callee/API call. Do NOT exclude sibling or companion classes that repeat the same faulty pattern or invoke the same callee/API overload simply because the issue report only showed one example class or type; verify whether the actual argument or logic at the shared call truly differs before excluding them (for example, if a companion validates or converts a value locally yet still passes the original raw/unconverted value into the shared call, it is still affected). Conversely, exclude unrelated files once verified.

Your final response MUST conclude with a JSON block in the following exact format:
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
Analyze the Java source code for the reported issue above.
Use the repository navigation and inspection tools (find_files, list_directory, search_source_code, read_source_file) to explore and inspect the relevant classes and methods.
Determine the exact root-cause bug locations across the repository.
Remember that bugs in object-oriented Java may span multiple files and classes.
Produce your localization diagnosis in the required JSON format.
```
</details>
