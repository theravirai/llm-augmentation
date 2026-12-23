# Fault Localization Report: `projectlombok__lombok-3486`

**Condition:** C  
**Model:** gpt-oss-120b  
**Target Commit:** `28e5ddb075b61525ba686f3ed6ecbf7f762fc558` ([#3314] Add line to changelog) [Verified Faulty Base Commit]  
**Compilation Status:** OK  
**Exact File Match:** ❌ No  
**All Files + Fault Region (Method or ≤25L):** ❌ No  

## RQ1: Localization Accuracy
| Metric | Value |
| :--- | :--- |
| File Recall | 25.0% |
| File Precision | 100.0% |
| File F1-Score | 40.0% |
| Method Hit | ✅ Yes (generateSimpleSetterMethodForBuilder, generateSimpleSetterMethodForBuilder) |
| Min Line Proximity | 0.0 lines |
| All Files + Fault Region (Method or ≤25L) | ❌ No |

### File Identification Details
- **Gold Files (6):** `src/core/lombok/javac/handlers/JavacHandlerUtil.java, src/core/lombok/eclipse/handlers/HandleBuilder.java, src/core/lombok/eclipse/handlers/EclipseHandlerUtil.java, src/core/lombok/javac/handlers/HandleSuperBuilder.java, src/core/lombok/javac/handlers/HandleBuilder.java, src/core/lombok/eclipse/handlers/HandleSuperBuilder.java`
- **Predicted Files (2):** `src/core/lombok/javac/handlers/HandleSuperBuilder.java, src/core/lombok/eclipse/handlers/HandleSuperBuilder.java`
- **Matched Files (1):** `src/core/lombok/eclipse/handlers/HandleSuperBuilder.java`
- **Missed Files (3):** `src/core/lombok/eclipse/handlers/EclipseHandlerUtil.java, src/core/lombok/javac/handlers/HandleBuilder.java, src/core/lombok/javac/handlers/JavacHandlerUtil.java`

## RQ2: Efficiency & Cost
| Metric | Value |
| :--- | :--- |
| Tool Calls Count | 25 (22 Source, 3 SootUp MCP) |
| Prompt Tokens | 302901 |
| Completion Tokens | 3065 |
| Total Tokens | 305966 |
| Execution Latency | 58.02s |

## RQ1b: Downstream Patch Synthesis & SWE-bench Verification
| Metric | Value |
| :--- | :--- |
| Patch Generated | ✅ Yes (1 attempt(s)) |
| Container Compile / Style Check | ✅ Passed |
| Verification Attempts | 1 (feedback: `sanitized`) |
| Initial SWE-bench Resolved (Pass@1) | ✅ Yes (1/1 F2P) |
| Patch Applied cleanly | ✅ Yes |
| FAIL_TO_PASS | 1/1 |
| PASS_TO_PASS | 328/328 |
| SWE-bench Resolved | ✅ Yes |
| Repair Tokens | 9471 |
| Repair Latency | 38.28s |
| Verification Latency | 77.59s |

## Step-by-Step Tool Execution Trace
| Step | Tool Type | Tool Name | Arguments | Output Preview |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Source Tool | `search_source_code` | `{"query": "@Builder", "path": "", "file_pattern": "*.java", "max_results": 20}` | === Search Results for '@Builder' (20 matches) === src/core/lombok/Builder.java:32: * that contai... |
| 2 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/experimental/SuperBuilder.java", "start_line":...` | === File: src/core/lombok/experimental/SuperBuilder.java (Lines 1-84 of 84) ===    1 \| /*    2 \... |
| 3 | Source Tool | `search_source_code` | `{"query": "builderMethodName()", "path": "", "file_pattern": "*.java", "max_r...` | === Search Results for 'builderMethodName()' (6 matches) === src/core/lombok/Builder.java:124: St... |
| 4 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "star...` | === File: src/core/lombok/javac/handlers/HandleSuperBuilder.java (Lines 1-200 of 1163) ===    1 \... |
| 5 | Source Tool | `search_source_code` | `{"query": "javadoc", "path": "src/core/lombok/javac/handlers", "file_pattern"...` | BLOCKED: 'search_source_code' is disabled on this turn because you have not called a cross-file S... |
| 6 | SootUp MCP | `sootup_hierarchy` | `{"target_class": "HandleBuilder"}` | === CLASS HIERARCHY FACT === Target: lombok.javac.handlers.HandleBuilder  Superclasses:  - lombok... |
| 7 | SootUp MCP | `sootup_find_invocations` | `{"target_class": "HandleBuilder", "target_method": "addJavadoc"}` | === INVOCATION SITE FACT === Target Method: HandleBuilder.addJavadoc No invocation sites found fo... |
| 8 | SootUp MCP | `sootup_hierarchy` | `{"target_class": "Javadoc"}` | === CLASS HIERARCHY FACT === Target: lombok.launch.PatchFixesHider$Javadoc  Superclasses:  - java... |
| 9 | Source Tool | `search_source_code` | `{"query": "Javadoc", "path": "src/core/lombok", "file_pattern": "*.java", "ma...` | === Search Results for 'Javadoc' (20 matches) === src/core/lombok/eclipse/EcjAugments.java:46: pu... |
| 10 | Source Tool | `search_source_code` | `{"query": "copyJavadoc", "path": "src/core/lombok/javac/handlers", "file_patt...` | === Search Results for 'copyJavadoc' (15 matches) === src/core/lombok/javac/handlers/HandleWithBy... |
| 11 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleBuilder.java", "start_lin...` | === File: src/core/lombok/javac/handlers/HandleBuilder.java (Lines 900-970 of 1033) ===  900 \| 	... |
| 12 | Source Tool | `search_source_code` | `{"query": "copyJavadoc", "path": "src/core/lombok/javac/handlers/HandleSuperB...` | No matches found for query 'copyJavadoc' under 'src/core/lombok/javac/handlers/HandleSuperBuilder... |
| 13 | Source Tool | `search_source_code` | `{"query": "makePrefixedSetterMethodForBuilder", "path": "src/core/lombok/java...` | No matches found for query 'makePrefixedSetterMethodForBuilder' under 'src/core/lombok/javac/hand... |
| 14 | Source Tool | `search_source_code` | `{"query": "makePrefixedSetterMethod", "path": "src/core/lombok/javac/handlers...` | No matches found for query 'makePrefixedSetterMethod' under 'src/core/lombok/javac/handlers/Handl... |
| 15 | Source Tool | `search_source_code` | `{"query": "copyJavadoc(", "path": "src/core/lombok/javac/handlers", "file_pat...` | === Search Results for 'copyJavadoc(' (8 matches) === src/core/lombok/javac/handlers/HandleWithBy... |
| 16 | Source Tool | `search_source_code` | `{"query": "makePrefixedSetterMethodForBuilder", "path": "", "file_pattern": "...` | === Search Results for 'makePrefixedSetterMethodForBuilder' (4 matches) === src/core/lombok/javac... |
| 17 | Source Tool | `search_source_code` | `{"query": "makePrefixedSetterMethod", "path": "", "file_pattern": "*.java", "...` | === Search Results for 'makePrefixedSetterMethod' (8 matches) === src/core/lombok/javac/handlers/... |
| 18 | Source Tool | `search_source_code` | `{"query": "makeSetter", "path": "src/core/lombok/javac/handlers/HandleSuperBu...` | No matches found for query 'makeSetter' under 'src/core/lombok/javac/handlers/HandleSuperBuilder.... |
| 19 | Source Tool | `search_source_code` | `{"query": "setter", "path": "src/core/lombok/javac/handlers/HandleSuperBuilde...` | === Search Results for 'setter' (20 matches) === src/core/lombok/javac/handlers/HandleSuperBuilde... |
| 20 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "star...` | === File: src/core/lombok/javac/handlers/HandleSuperBuilder.java (Lines 940-1000 of 1163) ===  94... |
| 21 | Source Tool | `search_source_code` | `{"query": "HandleSuperBuilder", "path": "src/core/lombok/eclipse/handlers", "...` | === Search Results for 'HandleSuperBuilder' (1 matches) === src/core/lombok/eclipse/handlers/Hand... |
| 22 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/eclipse/handlers/HandleSuperBuilder.java", "st...` | === File: src/core/lombok/eclipse/handlers/HandleSuperBuilder.java (Lines 900-1000 of 1232) ===  ... |
| 23 | Source Tool | `search_source_code` | `{"query": "copyJavadoc", "path": "src/core/lombok/eclipse/handlers/HandleSupe...` | No matches found for query 'copyJavadoc' under 'src/core/lombok/eclipse/handlers/HandleSuperBuild... |
| 24 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "star...` | Already read lines 960-970 of 'src/core/lombok/javac/handlers/HandleSuperBuilder.java' earlier in... |
| 25 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/eclipse/handlers/HandleSuperBuilder.java", "st...` | === File: src/core/lombok/eclipse/handlers/HandleSuperBuilder.java (Lines 990-1015 of 1232) ===  ... |

## LLM Model Final Diagnosis
```json
Missing copyJavadoc call similar to HandleBuilder.

Thus root cause identified.

Now produce JSON with localized files, classes, methods, lines.

Files:
- src/core/lombok/javac/handlers/HandleSuperBuilder.java
- src/core/lombok/eclipse/handlers/HandleSuperBuilder.java

Classes:
- lombok.javac.handlers.HandleSuperBuilder
- lombok.eclipse.handlers.HandleSuperBuilder

Methods:
- generateSimpleSetterMethodForBuilder (both)
- maybe generateSetterMethodsForBuilder also missing but primary is generateSimpleSetterMethodForBuilder.

Lines:
For javac file lines 965-969 (the missing copyJavadoc). Provide those line numbers: 965-969.

For eclipse file lines 1009-1013 (where method created). Provide 1009-1013.

Now produce JSON.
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
    "lombok.javac.handlers.HandleSuperBuilder.generateSimpleSetterMethodForBuilder",
    "lombok.eclipse.handlers.HandleSuperBuilder.generateSimpleSetterMethodForBuilder"
  ],
  "localized_lines": {
    "src/core/lombok/javac/handlers/HandleSuperBuilder.java": [965, 966, 967, 968, 969],
    "src/core/lombok/eclipse/handlers/HandleSuperBuilder.java": [1009, 1010, 1011, 1012, 1013]
  },
  "root_cause_explanation": "The @SuperBuilder handlers (both Javac and Eclipse) generate builder setter methods but never copy the original field's Javadoc into the generated methods. In HandleBuilder, after creating a setter method the code calls `copyJavadoc(..., CopyJavadoc.SETTER, true)` (or `copyJavadocFromParam` for method‑based builders) to preserve documentation. The corresponding `generateSimpleSetterMethodForBuilder` implementations in `HandleSuperBuilder` lack any `copyJavadoc` invocation, so the generated builder methods have no Javadoc attached. This omission causes the observed bug where Javadoc is generated for @Builder but not for @SuperBuilder."
}
```

## Stage-2 Repair Attempts
| Attempt | Verification Round | Status | Compile Check | Tokens | Latency |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 1 | `compile_passed` | ✅ Passed | 9471 | 38.28s |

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
[BUG] @SuperBuilder does not generate Javadoc.
When is use `@SuperBuilder` on the class the javadoc is no generated, with `@Builder` the javadoc is correctly generated.

Lombok version: 1.18.20



### Stage-1 Fault Localization (Condition C):
- Localized files: ['src/core/lombok/javac/handlers/HandleSuperBuilder.java', 'src/core/lombok/eclipse/handlers/HandleSuperBuilder.java']
- Localized methods: ['lombok.javac.handlers.HandleSuperBuilder.generateSimpleSetterMethodForBuilder', 'lombok.eclipse.handlers.HandleSuperBuilder.generateSimpleSetterMethodForBuilder']
- Diagnosis summary: The @SuperBuilder handlers (both Javac and Eclipse) generate builder setter methods but never copy the original field's Javadoc into the generated methods. In HandleBuilder, after creating a setter method the code calls `copyJavadoc(..., CopyJavadoc.SETTER, true)` (or `copyJavadocFromParam` for method‑based builders) to preserve documentation. The corresponding `generateSimpleSetterMethodForBuilder` implementations in `HandleSuperBuilder` lack any `copyJavadoc` invocation, so the generated builder methods have no Javadoc attached. This omission causes the observed bug where Javadoc is generated for @Builder but not for @SuperBuilder.

### Source Code (strictly scoped to localized files):
### File: `src/core/lombok/javac/handlers/HandleSuperBuilder.java` (localized lines: [965, 966, 967, 968, 969])
Localized line anchors:
- Line 965: `List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(originalFieldNode);` [in `private void generateSimpleSetterMethodForBuilder(SuperBuilderJob job, boolean deprecate, `]
- Line 966: `returnType = addCheckerFrameworkReturnsReceiver(returnType, maker, job.builderType, job.checkerFramework);` [in `private void generateSimpleSetterMethodForBuilder(SuperBuilderJob job, boolean deprecate, `]
- Line 967: `` [in `private void generateSimpleSetterMethodForBuilder(SuperBuilderJob job, boolean deprecate, `]
- Line 968: `JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);` [in `private void generateSimpleSetterMethodForBuilder(SuperBuilderJob job, boolean deprecate, `]
- Line 969: `injectMethod(job.builderType, newMethod);` [in `private void generateSimpleSetterMethodForBuilder(SuperBuilderJob job, boolean deprecate, `]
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

// --- Lines 855-1079 ---
		statements.append(maker.Return(call));
		
		JCBlock body = maker.Block(0, statements.toList());
		
		JCAnnotation overrideAnnotation = maker.Annotation(genJavaLangTypeRef(job.builderType, "Override"), List.<JCExpression>nil());
		List<JCAnnotation> annsOnMethod = List.of(overrideAnnotation);
		if (job.checkerFramework.generateSideEffectFree()) annsOnMethod = annsOnMethod.prepend(maker.Annotation(genTypeRef(job.builderType, CheckerFrameworkVersion.NAME__SIDE_EFFECT_FREE), List.<JCExpression>nil()));
		JCModifiers modifiers = maker.Modifiers(Flags.PUBLIC, annsOnMethod);
		
		JCVariableDecl recv = HandleBuilder.generateReceiver(job);
		JCMethodDecl methodDef;
		if (recv != null && maker.hasMethodDefWithRecvParam()) {
			methodDef = maker.MethodDefWithRecvParam(modifiers, job.toName(job.buildMethodName), cloneSelfType(job.parentType), List.<JCTypeParameter>nil(), recv, List.<JCVariableDecl>nil(), thrownExceptions, body, null);
		} else {
			methodDef = maker.MethodDef(modifiers, job.toName(job.buildMethodName), cloneSelfType(job.parentType), List.<JCTypeParameter>nil(), List.<JCVariableDecl>nil(), thrownExceptions, body, null);
		}
		createRelevantNonNullAnnotation(job.builderType, methodDef);
		return methodDef;
	}
	
	private JCMethodDecl generateCleanMethod(java.util.List<BuilderFieldData> builderFields, JavacNode type, JavacNode source) {
		JavacTreeMaker maker = type.getTreeMaker();
		ListBuffer<JCStatement> statements = new ListBuffer<JCStatement>();
		
		for (BuilderFieldData bfd : builderFields) {
			if (bfd.singularData != null && bfd.singularData.getSingularizer() != null) {
				bfd.singularData.getSingularizer().appendCleaningCode(bfd.singularData, type, source, statements);
			}
		}
		
		statements.append(maker.Exec(maker.Assign(maker.Select(maker.Ident(type.toName("this")), type.toName("$lombokUnclean")), maker.Literal(CTC_BOOLEAN, 0))));
		JCBlock body = maker.Block(0, statements.toList());
		return maker.MethodDef(maker.Modifiers(Flags.PUBLIC), type.toName("$lombokClean"), maker.Type(Javac.createVoidType(type.getSymbolTable(), CTC_VOID)), List.<JCTypeParameter>nil(), List.<JCVariableDecl>nil(), List.<JCExpression>nil(), body, null);
	}
	
	private void generateBuilderFields(JavacNode builderType, java.util.List<BuilderFieldData> builderFields, JavacNode source) {
		int len = builderFields.size();
		java.util.List<JavacNode> existing = new ArrayList<JavacNode>();
		for (JavacNode child : builderType.down()) {
			if (child.getKind() == Kind.FIELD) existing.add(child);
		}
		
		java.util.List<JCVariableDecl> generated = new ArrayList<JCVariableDecl>();
		
		for (int i = len - 1; i >= 0; i--) {
			BuilderFieldData bfd = builderFields.get(i);
			if (bfd.singularData != null && bfd.singularData.getSingularizer() != null) {
				java.util.List<JavacNode> fields = bfd.singularData.getSingularizer().generateFields(bfd.singularData, builderType, source);
				for (JavacNode field : fields) {
					generated.add((JCVariableDecl) field.get());
				}
				bfd.createdFields.addAll(fields);
			} else {
				JavacNode field = null, setFlag = null;
				for (JavacNode exists : existing) {
					Name n = ((JCVariableDecl) exists.get()).name;
					if (n.equals(bfd.builderFieldName)) field = exists;
					if (n.equals(bfd.nameOfSetFlag)) setFlag = exists;
				}
				JavacTreeMaker maker = builderType.getTreeMaker();
				if (field == null) {
					JCModifiers mods = maker.Modifiers(Flags.PRIVATE);
					JCVariableDecl newField = maker.VarDef(mods, bfd.builderFieldName, cloneType(maker, bfd.type, source), null);
					field = injectFieldAndMarkGenerated(builderType, newField);
					generated.add(newField);
				}
				if (setFlag == null && bfd.nameOfSetFlag != null) {
					JCModifiers mods = maker.Modifiers(Flags.PRIVATE);
					JCVariableDecl newField = maker.VarDef(mods, bfd.nameOfSetFlag, maker.TypeIdent(CTC_BOOLEAN), null);
					injectFieldAndMarkGenerated(builderType, newField);
					generated.add(newField);
				}
				bfd.createdFields.add(field);
			}
		}
		for (JCVariableDecl gen : generated)  recursiveSetGeneratedBy(gen, source);
	}
	
	private void generateSetterMethodsForBuilder(final SuperBuilderJob job, BuilderFieldData fieldNode, final String builderGenericName, String setterPrefix) {
		boolean deprecate = isFieldDeprecated(fieldNode.originalFieldNode);
		final JavacTreeMaker maker = job.getTreeMaker();
		ExpressionMaker returnTypeMaker = new ExpressionMaker() { @Override public JCExpression make() {
			return maker.Ident(job.toName(builderGenericName));
		}};
		
		StatementMaker returnStatementMaker = new StatementMaker() { @Override public JCStatement make() {
			return maker.Return(maker.Apply(List.<JCExpression>nil(), maker.Ident(job.toName(SELF_METHOD)), List.<JCExpression>nil()));
		}};
		
		if (fieldNode.singularData == null || fieldNode.singularData.getSingularizer() == null) {
			generateSimpleSetterMethodForBuilder(job, deprecate, fieldNode.createdFields.get(0), fieldNode.name, fieldNode.nameOfSetFlag, returnTypeMaker.make(), returnStatementMaker.make(), fieldNode.annotations, fieldNode.originalFieldNode, setterPrefix);
		} else {
			fieldNode.singularData.getSingularizer().generateMethods(job.checkerFramework, fieldNode.singularData, deprecate, job.builderType,
				job.sourceNode, true, returnTypeMaker, returnStatementMaker, AccessLevel.PUBLIC);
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
		
		// 4. Add extends and implements clauses.
		addFirstToken(usedNames, Javac.getExtendsClause(td));
		for (JCExpression impl : td.getImplementsClause()) {
			addFirstToken(usedNames, impl);
		}
		
		return usedNames;
	}
	
	private void addFirstToken(java.util.Set<String> usedNames, JCTree type) {
		if (type == null) 
			return;
		if (type instanceof JCTypeApply) {
			type = ((JCTypeApply)type).clazz;
		}
		while (type instanceof JCFieldAccess && ((JCFieldAccess)type).selected != null) {
			// Add the first token, because only that can collide.
			type = ((JCFieldAccess)type).selected;
		}
		usedNames.add(type.toString());
	}
	
	private String generateNonclashingNameFor(String classGenericName, java.util.HashSet<String> typeParamStrings) {
		if (!typeParamStrings.contains(classGenericName)) return classGenericName;
```

### File: `src/core/lombok/eclipse/handlers/HandleSuperBuilder.java` (localized lines: [1009, 1010, 1011, 1012, 1013])
Localized line anchors:
- Line 1009: `List<Annotation> methodAnnsList = Arrays.asList(EclipseHandlerUtil.findCopyableToSetterAnnotations(originalFieldNode));` [in `private void generateSimpleSetterMethodForBuilder(BuilderJob job, boolean deprecate, Eclip`]
- Line 1010: `addCheckerFrameworkReturnsReceiver(returnType, job.source, job.checkerFramework);` [in `private void generateSimpleSetterMethodForBuilder(BuilderJob job, boolean deprecate, Eclip`]
- Line 1011: `MethodDeclaration setter = HandleSetter.createSetter(td, deprecate, fieldNode, setterName, paramName, nameOfSetFlag, returnType, returnStatement, ClassFileConstants.AccPublic,` [in `private void generateSimpleSetterMethodForBuilder(BuilderJob job, boolean deprecate, Eclip`]
- Line 1012: `job.sourceNode, methodAnnsList, annosOnParam != null ? Arrays.asList(copyAnnotations(job.source, annosOnParam)) : Collections.<Annotation>emptyList());` [in `private void generateSimpleSetterMethodForBuilder(BuilderJob job, boolean deprecate, Eclip`]
- Line 1013: `injectMethod(job.builderType, setter);` [in `private void generateSimpleSetterMethodForBuilder(BuilderJob job, boolean deprecate, Eclip`]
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

// --- Lines 899-1123 ---
		// Use a constructor that only has this builder as parameter.
		allocationStatement.arguments = new Expression[] {new ThisReference(0, 0)};
		statements.add(new ReturnStatement(allocationStatement, 0, 0));
		out.statements = statements.isEmpty() ? null : statements.toArray(new Statement[0]);
		out.receiver = HandleBuilder.generateBuildReceiver(job);
		createRelevantNonNullAnnotation(job.builderType, out);
		out.traverse(new SetGeneratedByVisitor(job.source), (ClassScope) null);
		return out;
	}
	
	private MethodDeclaration generateCleanMethod(BuilderJob job) {
		List<Statement> statements = new ArrayList<Statement>();
		
		for (BuilderFieldData bfd : job.builderFields) {
			if (bfd.singularData != null && bfd.singularData.getSingularizer() != null) {
				bfd.singularData.getSingularizer().appendCleaningCode(bfd.singularData, job.builderType, statements);
			}
		}
		
		FieldReference thisUnclean = new FieldReference(CLEAN_FIELD_NAME, 0);
		thisUnclean.receiver = new ThisReference(0, 0);
		statements.add(new Assignment(thisUnclean, new FalseLiteral(0, 0), 0));
		MethodDeclaration decl = job.createNewMethodDeclaration();
		//new MethodDeclaration(((CompilationUnitDeclaration) builderType.top().get()).compilationResult);
		decl.selector = CLEAN_METHOD_NAME;
		decl.modifiers = ClassFileConstants.AccPrivate;
		decl.bits |= ECLIPSE_DO_NOT_TOUCH_FLAG;
		decl.returnType = TypeReference.baseTypeReference(TypeIds.T_void, 0);
		decl.statements = statements.toArray(new Statement[0]);
		decl.traverse(new SetGeneratedByVisitor(job.source), (ClassScope) null);
		return decl;
	}
	
	private void generateBuilderFields(BuilderJob job) {
		List<EclipseNode> existing = new ArrayList<EclipseNode>();
		for (EclipseNode child : job.builderType.down()) {
			if (child.getKind() == Kind.FIELD) existing.add(child);
		}
		
		for (BuilderFieldData bfd : job.builderFields) {
			if (bfd.singularData != null && bfd.singularData.getSingularizer() != null) {
				bfd.createdFields.addAll(bfd.singularData.getSingularizer().generateFields(bfd.singularData, job.builderType));
			} else {
				EclipseNode field = null, setFlag = null;
				for (EclipseNode exists : existing) {
					char[] n = ((FieldDeclaration) exists.get()).name;
					if (Arrays.equals(n, bfd.builderFieldName)) field = exists;
					if (bfd.nameOfSetFlag != null && Arrays.equals(n, bfd.nameOfSetFlag)) setFlag = exists;
				}
				
				if (field == null) {
					FieldDeclaration fd = new FieldDeclaration(bfd.builderFieldName.clone(), 0, 0);
					fd.bits |= Eclipse.ECLIPSE_DO_NOT_TOUCH_FLAG;
					fd.modifiers = ClassFileConstants.AccPrivate;
					fd.type = copyType(bfd.type);
					fd.traverse(new SetGeneratedByVisitor(job.source), (MethodScope) null);
					field = injectFieldAndMarkGenerated(job.builderType, fd);
				}
				if (setFlag == null && bfd.nameOfSetFlag != null) {
					FieldDeclaration fd = new FieldDeclaration(bfd.nameOfSetFlag, 0, 0);
					fd.bits |= Eclipse.ECLIPSE_DO_NOT_TOUCH_FLAG;
					fd.modifiers = ClassFileConstants.AccPrivate;
					fd.type = TypeReference.baseTypeReference(TypeIds.T_boolean, 0);
					fd.traverse(new SetGeneratedByVisitor(job.source), (MethodScope) null);
					injectFieldAndMarkGenerated(job.builderType, fd);
				}
				bfd.createdFields.add(field);
			}
		}
	}
	
	private void generateSetterMethodsForBuilder(BuilderJob job, BuilderFieldData bfd, final String builderGenericName, String setterPrefix) {
		boolean deprecate = isFieldDeprecated(bfd.originalFieldNode);
		
		TypeReferenceMaker returnTypeMaker = new TypeReferenceMaker() {
			@Override public TypeReference make() {
				return new SingleTypeReference(builderGenericName.toCharArray(), 0);
			}
		};
		
		StatementMaker returnStatementMaker = new StatementMaker() {
			@Override public ReturnStatement make() {
				MessageSend returnCall = new MessageSend();
				returnCall.receiver = ThisReference.implicitThis();
				returnCall.selector = SELF_METHOD_NAME;
				return new ReturnStatement(returnCall, 0, 0);
			}
		};
		
		if (bfd.singularData == null || bfd.singularData.getSingularizer() == null) {
			generateSimpleSetterMethodForBuilder(job, deprecate, bfd.createdFields.get(0), bfd.name, bfd.nameOfSetFlag, returnTypeMaker.make(), returnStatementMaker.make(), bfd.annotations, bfd.originalFieldNode, setterPrefix);
		} else {
			bfd.singularData.getSingularizer().generateMethods(job.checkerFramework, bfd.singularData, deprecate, job.builderType, true, returnTypeMaker, returnStatementMaker, AccessLevel.PUBLIC);
		}
	}
	
	private void generateSimpleSetterMethodForBuilder(BuilderJob job, boolean deprecate, EclipseNode fieldNode, char[] paramName, char[] nameOfSetFlag, TypeReference returnType, Statement returnStatement, Annotation[] annosOnParam, EclipseNode originalFieldNode, String setterPrefix) {
		TypeDeclaration td = (TypeDeclaration) job.builderType.get();
		AbstractMethodDeclaration[] existing = td.methods;
		if (existing == null) existing = EMPTY_METHODS;
		int len = existing.length;
		
		String setterName = HandlerUtil.buildAccessorName(job.sourceNode, setterPrefix, new String(paramName));
		
		for (int i = 0; i < len; i++) {
			if (!(existing[i] instanceof MethodDeclaration)) continue;
			char[] existingName = existing[i].selector;
			if (Arrays.equals(setterName.toCharArray(), existingName) && !isTolerate(fieldNode, existing[i])) return;
		}
		
		List<Annotation> methodAnnsList = Arrays.asList(EclipseHandlerUtil.findCopyableToSetterAnnotations(originalFieldNode));
		addCheckerFrameworkReturnsReceiver(returnType, job.source, job.checkerFramework);
		MethodDeclaration setter = HandleSetter.createSetter(td, deprecate, fieldNode, setterName, paramName, nameOfSetFlag, returnType, returnStatement, ClassFileConstants.AccPublic,
			job.sourceNode, methodAnnsList, annosOnParam != null ? Arrays.asList(copyAnnotations(job.source, annosOnParam)) : Collections.<Annotation>emptyList());
		injectMethod(job.builderType, setter);
	}
	
	private void addObtainVia(BuilderFieldData bfd, EclipseNode node) {
		for (EclipseNode child : node.down()) {
			if (!annotationTypeMatches(ObtainVia.class, child)) continue;
			AnnotationValues<ObtainVia> ann = createAnnotation(ObtainVia.class, child);
			bfd.obtainVia = ann.getInstance();
			bfd.obtainViaNode = child;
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
	private SingularData getSingularData(EclipseNode node, ASTNode source, String setterPrefix) {
		for (EclipseNode child : node.down()) {
			if (!annotationTypeMatches(Singular.class, child)) continue;
			
			char[] pluralName = node.getKind() == Kind.FIELD ? removePrefixFromField(node) : ((AbstractVariableDeclaration) node.get()).name;
			AnnotationValues<Singular> ann = createAnnotation(Singular.class, child);
			Singular singularInstance = ann.getInstance();
			String explicitSingular = singularInstance.value();
			if (explicitSingular.isEmpty()) {
				if (Boolean.FALSE.equals(node.getAst().readConfiguration(ConfigurationKeys.SINGULAR_AUTO))) {
					node.addError("The singular must be specified explicitly (e.g. @Singular(\"task\")) because auto singularization is disabled.");
					explicitSingular = new String(pluralName);
				} else {
					explicitSingular = autoSingularize(new String(pluralName));
					if (explicitSingular == null) {
						node.addError("Can't singularize this name; please specify the singular explicitly (i.e. @Singular(\"sheep\"))");
						explicitSingular = new String(pluralName);
					}
				}
			}
			char[] singularName = explicitSingular.toCharArray();
			
			TypeReference type = ((AbstractVariableDeclaration) node.get()).type;
			TypeReference[] typeArgs = null;
			String typeName;
			if (type instanceof ParameterizedSingleTypeReference) {
				typeArgs = ((ParameterizedSingleTypeReference) type).typeArguments;
				typeName = new String(((ParameterizedSingleTypeReference) type).token);
			} else if (type instanceof ParameterizedQualifiedTypeReference) {
				TypeReference[][] tr = ((ParameterizedQualifiedTypeReference) type).typeArguments;
				if (tr != null) typeArgs = tr[tr.length - 1];
				char[][] tokens = ((ParameterizedQualifiedTypeReference) type).tokens;
				StringBuilder sb = new StringBuilder();
				for (int i = 0; i < tokens.length; i++) {
					if (i > 0) sb.append(".");
					sb.append(tokens[i]);
				}
				typeName = sb.toString();
			} else {
				typeName = type.toString();
			}
			
			String targetFqn = EclipseSingularsRecipes.get().toQualified(typeName);
			EclipseSingularizer singularizer = EclipseSingularsRecipes.get().getSingularizer(targetFqn);
			if (singularizer == null) {
				node.addError("Lombok does not know how to create the singular-form builder methods for type '" + typeName + "'; they won't be generated.");
				return null;
			}
			
			return new SingularData(child, singularName, pluralName, typeArgs == null ? Collections.<TypeReference>emptyList() : Arrays.asList(typeArgs), targetFqn, singularizer, source, singularInstance.ignoreNullCollections(), setterPrefix.toCharArray());
		}
		
		return null;
	}
	
	private java.util.Set<String> gatherUsedTypeNames(TypeParameter[] typeParams, TypeDeclaration td) {
		java.util.HashSet<String> usedNames = new HashSet<String>();
		
		// 1. Add type parameter names.
		for (TypeParameter typeParam : typeParams)
			usedNames.add(typeParam.toString());
		
		// 2. Add class name.
		usedNames.add(String.valueOf(td.name));
		
		// 3. Add used type names.
		if (td.fields != null) {
			for (FieldDeclaration field : td.fields) {
				if (field instanceof Initializer) continue; 
				addFirstToken(usedNames, field.type);
			}
		}
		
		// 4. Add extends and implements clauses.
		addFirstToken(usedNames, td.superclass);
		if (td.superInterfaces != null) {
			for (TypeReference typeReference : td.superInterfaces) {
				addFirstToken(usedNames, typeReference);
			}
		}
		
		return usedNames;
	}

	private void addFirstToken(java.util.Set<String> usedNames, TypeReference type) {
		if (type == null) 
			return;
		// Add the first token, because only that can collide.
		char[][] typeName = type.getTypeName();
		if (typeName != null && typeName.length >= 1)
			usedNames.add(String.valueOf(typeName[0]));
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
      "search": "JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);\ninjectMethod(job.builderType, newMethod);",
      "replace": "JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);\ncopyJavadoc(originalFieldNode, newMethod, CopyJavadoc.SETTER, true);\ninjectMethod(job.builderType, newMethod);"
    },
    {
      "file": "src/core/lombok/eclipse/handlers/HandleSuperBuilder.java",
      "search": "MethodDeclaration setter = HandleSetter.createSetter(td, deprecate, fieldNode, setterName, paramName, nameOfSetFlag, returnType, returnStatement, ClassFileConstants.AccPublic,\n\t\t\tjob.sourceNode, methodAnnsList, annosOnParam != null ? Arrays.asList(copyAnnotations(job.source, annosOnParam)) : Collections.<Annotation>emptyList());\ninjectMethod(job.builderType, setter);",
      "replace": "MethodDeclaration setter = HandleSetter.createSetter(td, deprecate, fieldNode, setterName, paramName, nameOfSetFlag, returnType, returnStatement, ClassFileConstants.AccPublic,\n\t\t\tjob.sourceNode, methodAnnsList, annosOnParam != null ? Arrays.asList(copyAnnotations(job.source, annosOnParam)) : Collections.<Annotation>emptyList());\ncopyJavadoc(originalFieldNode, setter, CopyJavadoc.SETTER, true);\ninjectMethod(job.builderType, setter);"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 1: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java b/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java
index e91478e..fd76dea 100644
--- a/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java
@@ -1008,9 +1008,10 @@ public class HandleSuperBuilder extends EclipseAnnotationHandler<SuperBuilder> {
 		
 		List<Annotation> methodAnnsList = Arrays.asList(EclipseHandlerUtil.findCopyableToSetterAnnotations(originalFieldNode));
 		addCheckerFrameworkReturnsReceiver(returnType, job.source, job.checkerFramework);
-		MethodDeclaration setter = HandleSetter.createSetter(td, deprecate, fieldNode, setterName, paramName, nameOfSetFlag, returnType, returnStatement, ClassFileConstants.AccPublic,
+MethodDeclaration setter = HandleSetter.createSetter(td, deprecate, fieldNode, setterName, paramName, nameOfSetFlag, returnType, returnStatement, ClassFileConstants.AccPublic,
 			job.sourceNode, methodAnnsList, annosOnParam != null ? Arrays.asList(copyAnnotations(job.source, annosOnParam)) : Collections.<Annotation>emptyList());
-		injectMethod(job.builderType, setter);
+copyJavadoc(originalFieldNode, setter, CopyJavadoc.SETTER, true);
+injectMethod(job.builderType, setter);
 	}
 	
 	private void addObtainVia(BuilderFieldData bfd, EclipseNode node) {
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 1ebbccc..1b5da6f 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -965,8 +965,9 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(originalFieldNode);
 		returnType = addCheckerFrameworkReturnsReceiver(returnType, maker, job.builderType, job.checkerFramework);
 
-		JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);
-		injectMethod(job.builderType, newMethod);
+JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);
+copyJavadoc(originalFieldNode, newMethod, CopyJavadoc.SETTER, true);
+injectMethod(job.builderType, newMethod);
 	}
 	
 	private void addObtainVia(BuilderFieldData bfd, JavacNode node) {
```
</details>

## Stage-3 Verification Attempts
| Verification Attempt | Feedback Mode | Applied | F2P | P2P | Resolved | Eval Latency |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `none (zero-oracle)` | ✅ Yes | 1/1 | 328/328 | ✅ Yes | 77.59s |

### Verification Attempt 1 (Resolved)
<details>
<summary><b>Verification Attempt 1: Evaluated Patch</b></summary>

```diff
diff --git a/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java b/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java
index e91478e..fd76dea 100644
--- a/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/eclipse/handlers/HandleSuperBuilder.java
@@ -1008,9 +1008,10 @@ public class HandleSuperBuilder extends EclipseAnnotationHandler<SuperBuilder> {
 		
 		List<Annotation> methodAnnsList = Arrays.asList(EclipseHandlerUtil.findCopyableToSetterAnnotations(originalFieldNode));
 		addCheckerFrameworkReturnsReceiver(returnType, job.source, job.checkerFramework);
-		MethodDeclaration setter = HandleSetter.createSetter(td, deprecate, fieldNode, setterName, paramName, nameOfSetFlag, returnType, returnStatement, ClassFileConstants.AccPublic,
+MethodDeclaration setter = HandleSetter.createSetter(td, deprecate, fieldNode, setterName, paramName, nameOfSetFlag, returnType, returnStatement, ClassFileConstants.AccPublic,
 			job.sourceNode, methodAnnsList, annosOnParam != null ? Arrays.asList(copyAnnotations(job.source, annosOnParam)) : Collections.<Annotation>emptyList());
-		injectMethod(job.builderType, setter);
+copyJavadoc(originalFieldNode, setter, CopyJavadoc.SETTER, true);
+injectMethod(job.builderType, setter);
 	}
 	
 	private void addObtainVia(BuilderFieldData bfd, EclipseNode node) {
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 1ebbccc..1b5da6f 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -965,8 +965,9 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(originalFieldNode);
 		returnType = addCheckerFrameworkReturnsReceiver(returnType, maker, job.builderType, job.checkerFramework);
 
-		JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);
-		injectMethod(job.builderType, newMethod);
+JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);
+copyJavadoc(originalFieldNode, newMethod, CopyJavadoc.SETTER, true);
+injectMethod(job.builderType, newMethod);
 	}
 	
 	private void addObtainVia(BuilderFieldData bfd, JavacNode node) {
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
### Base Commit: 28e5ddb075b61525ba686f3ed6ecbf7f762fc558
### Bytecode Analysis Scope: Pre-loaded in active SootUp MCP session (all application modules & dependencies ready; pass FQCN or simple class names directly)

### Problem Statement:
[BUG] @SuperBuilder does not generate Javadoc.
When is use `@SuperBuilder` on the class the javadoc is no generated, with `@Builder` the javadoc is correctly generated.

Lombok version: 1.18.20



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
