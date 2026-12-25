# Fault Localization Report: `projectlombok__lombok-3486`

**Condition:** B  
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
| Method Hit | ✅ Yes (generateSimpleSetterMethodForBuilder) |
| Min Line Proximity | 0.0 lines |
| All Files + Fault Region (Method or ≤25L) | ❌ No |

### File Identification Details
- **Gold Files (6):** `src/core/lombok/eclipse/handlers/HandleSuperBuilder.java, src/core/lombok/eclipse/handlers/EclipseHandlerUtil.java, src/core/lombok/javac/handlers/HandleSuperBuilder.java, src/core/lombok/javac/handlers/HandleBuilder.java, src/core/lombok/javac/handlers/JavacHandlerUtil.java, src/core/lombok/eclipse/handlers/HandleBuilder.java`
- **Predicted Files (1):** `src/core/lombok/javac/handlers/HandleSuperBuilder.java`
- **Matched Files (1):** `src/core/lombok/javac/handlers/HandleSuperBuilder.java`
- **Missed Files (3):** `src/core/lombok/eclipse/handlers/HandleBuilder.java, src/core/lombok/eclipse/handlers/EclipseHandlerUtil.java, src/core/lombok/javac/handlers/JavacHandlerUtil.java`

## RQ2: Efficiency & Cost
| Metric | Value |
| :--- | :--- |
| Tool Calls Count | 22 (22 Source, 0 SootUp MCP) |
| Prompt Tokens | 255132 |
| Completion Tokens | 2532 |
| Total Tokens | 257664 |
| Execution Latency | 78.08s |

## RQ1b: Downstream Patch Synthesis & SWE-bench Verification
| Metric | Value |
| :--- | :--- |
| Patch Generated | ✅ Yes (9 attempt(s)) |
| Container Compile / Style Check | ❌ Failed |
| Verification Attempts | 3 (feedback: `sanitized`) |
| Initial SWE-bench Resolved (Pass@1) | ❌ No (0/0 F2P) |
| Patch Applied cleanly | ❌ No |
| FAIL_TO_PASS | 0/0 |
| PASS_TO_PASS | 0/0 (none in task) |
| SWE-bench Resolved | ❌ No |
| Resolution Notes | Patch failed to apply cleanly |
| Repair Tokens | 75156 |
| Repair Latency | 407.04s |
| Verification Latency | 118.75s |

## Step-by-Step Tool Execution Trace
| Step | Tool Type | Tool Name | Arguments | Output Preview |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Source Tool | `search_source_code` | `{"query": "SuperBuilder", "path": "", "file_pattern": "*.java", "max_results"...` | === Search Results for 'SuperBuilder' (20 matches) === src/core/lombok/ConfigurationKeys.java:677... |
| 2 | Source Tool | `search_source_code` | `{"query": "class HandleSuperBuilder", "path": "", "file_pattern": "*.java", "...` | === Search Results for 'class HandleSuperBuilder' (3 matches) === src/core/lombok/javac/handlers/... |
| 3 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "star...` | === File: src/core/lombok/javac/handlers/HandleSuperBuilder.java (Lines 1-200 of 1163) ===    1 \... |
| 4 | Source Tool | `search_source_code` | `{"query": "addJavadoc", "path": "src/core/lombok/javac/handlers", "max_result...` | No matches found for query 'addJavadoc' under 'src/core/lombok/javac/handlers' across *.java file... |
| 5 | Source Tool | `search_source_file` | `{"query": "Javadoc", "path": "src/core/lombok/javac/handlers", "max_results":...` | Unknown source tool: search_source_file |
| 6 | Source Tool | `search_source_code` | `{"query": "Javadoc", "path": "src/core/lombok/javac/handlers", "max_results":...` | === Search Results for 'Javadoc' (20 matches) === src/core/lombok/javac/handlers/HandleWithBy.jav... |
| 7 | Source Tool | `search_source_code` | `{"query": "copyJavadoc", "path": "src/core/lombok/javac/handlers", "max_resul...` | === Search Results for 'copyJavadoc' (15 matches) === src/core/lombok/javac/handlers/HandleWithBy... |
| 8 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleBuilder.java", "start_lin...` | === File: src/core/lombok/javac/handlers/HandleBuilder.java (Lines 850-1000 of 1033) ===  850 \| ... |
| 9 | Source Tool | `search_source_code` | `{"query": "copyJavadoc", "path": "src/core/lombok/javac/handlers/HandleBuilde...` | === Search Results for 'copyJavadoc' (4 matches) === src/core/lombok/javac/handlers/HandleBuilder... |
| 10 | Source Tool | `search_source_code` | `{"query": "getDocComment", "path": "src/core/lombok/javac/handlers/HandleBuil...` | === Search Results for 'getDocComment' (1 matches) === src/core/lombok/javac/handlers/HandleBuild... |
| 11 | Source Tool | `search_source_code` | `{"query": "builderMethodName", "path": "src/core/lombok/javac/handlers/Handle...` | === Search Results for 'builderMethodName' (6 matches) === src/core/lombok/javac/handlers/HandleS... |
| 12 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "star...` | === File: src/core/lombok/javac/handlers/HandleSuperBuilder.java (Lines 560-660 of 1163) ===  560... |
| 13 | Source Tool | `search_source_code` | `{"query": "generateBuilderMethod", "path": "src/core/lombok/javac/handlers/Ha...` | === Search Results for 'generateBuilderMethod' (8 matches) === src/core/lombok/javac/handlers/Han... |
| 14 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleBuilder.java", "start_lin...` | === File: src/core/lombok/javac/handlers/HandleBuilder.java (Lines 820-860 of 1033) ===  820 \| 	... |
| 15 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleBuilder.java", "start_lin...` | === File: src/core/lombok/javac/handlers/HandleBuilder.java (Lines 860-910 of 1033) ===  860 \| 	... |
| 16 | Source Tool | `search_source_code` | `{"query": "copyJavadoc(", "path": "src/core/lombok/javac/handlers/HandleBuild...` | === Search Results for 'copyJavadoc(' (1 matches) === src/core/lombok/javac/handlers/HandleBuilde... |
| 17 | Source Tool | `search_source_code` | `{"query": "makePrefixedSetterMethodForBuilder", "path": "src/core/lombok/java...` | No matches found for query 'makePrefixedSetterMethodForBuilder' under 'src/core/lombok/javac/hand... |
| 18 | Source Tool | `search_source_code` | `{"query": "makePrefixedSetterMethodForBuilder", "path": "", "max_results": 20}` | === Search Results for 'makePrefixedSetterMethodForBuilder' (4 matches) === src/core/lombok/javac... |
| 19 | Source Tool | `search_source_code` | `{"query": "generateBuilderFields", "path": "src/core/lombok/javac/handlers/Ha...` | === Search Results for 'generateBuilderFields' (2 matches) === src/core/lombok/javac/handlers/Han... |
| 20 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "star...` | === File: src/core/lombok/javac/handlers/HandleSuperBuilder.java (Lines 860-940 of 1163) ===  860... |
| 21 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "star...` | === File: src/core/lombok/javac/handlers/HandleSuperBuilder.java (Lines 930-1000 of 1163) ===  93... |
| 22 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "star...` | === File: src/core/lombok/javac/handlers/HandleSuperBuilder.java (Lines 940-980 of 1163) ===  940... |

## LLM Model Final Diagnosis
```json
Thus missing copyJavadoc after creating newMethod. Should add copyJavadoc(originalFieldNode, newMethod, CopyJavadoc.SETTER, true) similar to HandleBuilder.

Thus bug location: generateSimpleSetterMethodForBuilder method lines 965-970.

Also need import for CopyJavadoc? Already imported at top: import lombok.javac.handlers.JavacHandlerUtil.CopyJavadoc; Yes at line 80 earlier.

Thus answer JSON with file path, class name lombok.javac.handlers.HandleSuperBuilder, method name generateSimpleSetterMethodForBuilder, lines 952-970 (or 965-970). Provide range.

Let's produce JSON.
{
  "localized_files": ["src/core/lombok/javac/handlers/HandleSuperBuilder.java"],
  "localized_classes": ["lombok.javac.handlers.HandleSuperBuilder"],
  "localized_methods": ["lombok.javac.handlers.HandleSuperBuilder.generateSimpleSetterMethodForBuilder"],
  "localized_lines": {
    "src/core/lombok/javac/handlers/HandleSuperBuilder.java": [952, 970]
  },
  "root_cause_explanation": "The SuperBuilder handler generates setter methods for the builder via `generateSimpleSetterMethodForBuilder`. Unlike the regular @Builder implementation, this method creates the setter (`HandleSetter.createSetter`) but never copies the original field's Javadoc to the generated method. The regular builder (`HandleBuilder`) calls `copyJavadoc` (or `copyJavadocFromParam`) after creating a setter, ensuring Javadoc is present. The missing `copyJavadoc` call in `HandleSuperBuilder.generateSimpleSetterMethodForBuilder` results in the generated builder methods lacking Javadoc, causing the observed bug where @SuperBuilder does not generate Javadoc."
}
```

## Stage-2 Repair Attempts
| Attempt | Verification Round | Status | Compile Check | Tokens | Latency |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 1 | `compile_failed` | ❌ Failed | 5072 | 22.93s |
| 2 | 1 | `compile_failed` | ❌ Failed | 7800 | 68.00s |
| 3 | 1 | `compile_failed` | ❌ Failed | 7973 | 60.12s |
| 4 | 2 | `compile_failed` | ❌ Failed | 8637 | 61.87s |
| 5 | 2 | `compile_failed` | ❌ Failed | 8921 | 55.62s |
| 6 | 2 | `compile_failed` | ❌ Failed | 8656 | 41.48s |
| 7 | 3 | `compile_failed` | ❌ Failed | 8838 | 31.64s |
| 8 | 3 | `compile_failed` | ❌ Failed | 9084 | 23.71s |
| 9 | 3 | `compile_failed` | ❌ Failed | 10175 | 41.52s |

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
[BUG] @SuperBuilder does not generate Javadoc.
When is use `@SuperBuilder` on the class the javadoc is no generated, with `@Builder` the javadoc is correctly generated.

Lombok version: 1.18.20



### Stage-1 Fault Localization (Condition B):
- Localized files: ['src/core/lombok/javac/handlers/HandleSuperBuilder.java']
- Localized methods: ['lombok.javac.handlers.HandleSuperBuilder.generateSimpleSetterMethodForBuilder']
- Diagnosis summary: The SuperBuilder handler generates setter methods for the builder via `generateSimpleSetterMethodForBuilder`. Unlike the regular @Builder implementation, this method creates the setter (`HandleSetter.createSetter`) but never copies the original field's Javadoc to the generated method. The regular builder (`HandleBuilder`) calls `copyJavadoc` (or `copyJavadocFromParam`) after creating a setter, ensuring Javadoc is present. The missing `copyJavadoc` call in `HandleSuperBuilder.generateSimpleSetterMethodForBuilder` results in the generated builder methods lacking Javadoc, causing the observed bug where @SuperBuilder does not generate Javadoc.

### Source Code (strictly scoped to localized files):
### File: `src/core/lombok/javac/handlers/HandleSuperBuilder.java` (localized lines: [952, 970])
Localized line anchors:
- Line 952: `private void generateSimpleSetterMethodForBuilder(SuperBuilderJob job, boolean deprecate, JavacNode fieldNode, Name paramName, Name nameOfSetFlag, JCExpression returnType, JCStatement returnStatement, List<JCAnnotation> annosOnParam, JavacNode originalFieldNode, String setterPrefix) {` [in `StatementMaker returnStatementMaker = new StatementMaker() { @Override public JCStatement `]
- Line 970: `}` [in `private void generateSimpleSetterMethodForBuilder(SuperBuilderJob job, boolean deprecate, `]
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

// --- Lines 842-1080 ---
		}
		return methodDef;
	}
	
	private JCMethodDecl generateBuildMethod(SuperBuilderJob job, List<JCExpression> thrownExceptions) {
		JavacTreeMaker maker = job.getTreeMaker();
		
		JCExpression call;
		ListBuffer<JCStatement> statements = new ListBuffer<JCStatement>();
		
		// Use a constructor that only has this builder as parameter.
		List<JCExpression> builderArg = List.<JCExpression>of(maker.Ident(job.toName("this")));
		call = maker.NewClass(null, List.<JCExpression>nil(), cloneSelfType(job.parentType), builderArg, null);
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
		int counter = 2;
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
      "search": "JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);\n\t\tinjectMethod(job.builderType, newMethod);",
      "replace": "JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);\n\t\tinjectMethod(job.builderType, newMethod);\n\t\tcopyJavadoc(newMethod, originalFieldNode);"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 1: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 1ebbccc..9ac6de7 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -967,6 +967,7 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 
 		JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);
 		injectMethod(job.builderType, newMethod);
+		copyJavadoc(newMethod, originalFieldNode);
 	}
 	
 	private void addObtainVia(BuilderFieldData bfd, JavacNode node) {
```
</details>

<details>
<summary><b>Attempt 1: Compile / Test Error</b></summary>

```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 970)
		copyJavadoc(newMethod, originalFieldNode);
		^^^^^^^^^^^
The method copyJavadoc(JavacNode, JCTree, JavacHandlerUtil.CopyJavadoc) in the type JavacHandlerUtil is not applicable for the arguments (JCTree.JCMethodDecl, JavacNode)
----------
```
</details>

### Repair Attempt 2 (`compile_failed`)
<details>
<summary><b>Attempt 2: User Prompt</b></summary>

```text
Your patch failed repository compilation / Checkstyle verification inside the target build environment.
Build error output:
```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 970)
		copyJavadoc(newMethod, originalFieldNode);
		^^^^^^^^^^^
The method copyJavadoc(JavacNode, JCTree, JavacHandlerUtil.CopyJavadoc) in the type JavacHandlerUtil is not applicable for the arguments (JCTree.JCMethodDecl, JavacNode)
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
      "file": "src/core/lombok/javac/handlers/HandleSuperBuilder.java",
      "search": "JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);\n\t\tinjectMethod(job.builderType, newMethod);",
      "replace": "JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);\n\t\tJavacNode methodNode = injectMethod(job.builderType, newMethod);\n\t\tcopyJavadoc(methodNode, originalFieldNode.get(), JavacHandlerUtil.CopyJavadoc.COPY_JAVADOC);"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 2: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 1ebbccc..f718f31 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -966,7 +966,8 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		returnType = addCheckerFrameworkReturnsReceiver(returnType, maker, job.builderType, job.checkerFramework);
 
 		JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);
-		injectMethod(job.builderType, newMethod);
+		JavacNode methodNode = injectMethod(job.builderType, newMethod);
+		copyJavadoc(methodNode, originalFieldNode.get(), JavacHandlerUtil.CopyJavadoc.COPY_JAVADOC);
 	}
 	
 	private void addObtainVia(BuilderFieldData bfd, JavacNode node) {
```
</details>

<details>
<summary><b>Attempt 2: Compile / Test Error</b></summary>

```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 969)
		JavacNode methodNode = injectMethod(job.builderType, newMethod);
		                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Type mismatch: cannot convert from void to JavacNode
----------
2. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 970)
		copyJavadoc(methodNode, originalFieldNode.get(), JavacHandlerUtil.CopyJavadoc.COPY_JAVADOC);
		                                                                              ^^^^^^^^^^^^
COPY_JAVADOC cannot be resolved or is not a field
----------
```
</details>

### Repair Attempt 3 (`compile_failed`)
<details>
<summary><b>Attempt 3: User Prompt</b></summary>

```text
Your patch failed repository compilation / Checkstyle verification inside the target build environment.
Build error output:
```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 969)
		JavacNode methodNode = injectMethod(job.builderType, newMethod);
		                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Type mismatch: cannot convert from void to JavacNode
----------
2. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 970)
		copyJavadoc(methodNode, originalFieldNode.get(), JavacHandlerUtil.CopyJavadoc.COPY_JAVADOC);
		                                                                              ^^^^^^^^^^^^
COPY_JAVADOC cannot be resolved or is not a field
----------

```
Fix all compiler, API, and Checkstyle issues while editing ONLY the localized files, and return a complete updated JSON `edits` list against the original unpatched file contents.
```
</details>

<details>
<summary><b>Attempt 3: Raw LLM Response</b></summary>

```text
{
  "edits": [
    {
      "file": "src/core/lombok/javac/handlers/HandleSuperBuilder.java",
      "search": "JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);\n\t\tinjectMethod(job.builderType, newMethod);",
      "replace": "JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);\n\t\tinjectMethod(job.builderType, newMethod);\n\t\tJavacNode methodNode = new JavacNode(job.builderType, newMethod, Kind.METHOD);\n\t\tcopyJavadoc(methodNode, originalFieldNode.get(), JavacHandlerUtil.CopyJavadoc.COPY_JAVADOC);"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 3: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 1ebbccc..9f39077 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -967,6 +967,8 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 
 		JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);
 		injectMethod(job.builderType, newMethod);
+		JavacNode methodNode = new JavacNode(job.builderType, newMethod, Kind.METHOD);
+		copyJavadoc(methodNode, originalFieldNode.get(), JavacHandlerUtil.CopyJavadoc.COPY_JAVADOC);
 	}
 	
 	private void addObtainVia(BuilderFieldData bfd, JavacNode node) {
```
</details>

<details>
<summary><b>Attempt 3: Compile / Test Error</b></summary>

```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 970)
		JavacNode methodNode = new JavacNode(job.builderType, newMethod, Kind.METHOD);
		                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
The constructor JavacNode(JavacNode, JCTree.JCMethodDecl, AST.Kind) is undefined
----------
2. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 971)
		copyJavadoc(methodNode, originalFieldNode.get(), JavacHandlerUtil.CopyJavadoc.COPY_JAVADOC);
		                                                                              ^^^^^^^^^^^^
COPY_JAVADOC cannot be resolved or is not a field
----------
```
</details>

### Repair Attempt 4 (`compile_failed`)
<details>
<summary><b>Attempt 4: User Prompt</b></summary>

```text
Your previous patch failed Stage-3 SWE-bench verification tests.
Previous patch that was evaluated:
```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 1ebbccc..9f39077 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -967,6 +967,8 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 
 		JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);
 		injectMethod(job.builderType, newMethod);
+		JavacNode methodNode = new JavacNode(job.builderType, newMethod, Kind.METHOD);
+		copyJavadoc(methodNode, originalFieldNode.get(), JavacHandlerUtil.CopyJavadoc.COPY_JAVADOC);
 	}
 	
 	private void addObtainVia(BuilderFieldData bfd, JavacNode node) {
```
Verification feedback (sanitized):
```text
Stage-3 SWE-bench Verification Failed:
- Patch applied cleanly: No
- FAIL_TO_PASS: 0/0 passed
- PASS_TO_PASS: 0/0 passed
- Summary: Patch failed to apply cleanly
- Sanitized failure diagnostics:
  1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 970)
  2. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 971)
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
      "search": "JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);\n\t\tinjectMethod(job.builderType, newMethod);",
      "replace": "JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);\n\t\tinjectMethod(job.builderType, newMethod);\n\t\tJavacNode methodNode = new JavacNode(job.builderType, newMethod, Kind.METHOD);\n\t\tcopyJavadoc(methodNode, originalFieldNode);"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 4: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 1ebbccc..d9aa4ba 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -967,6 +967,8 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 
 		JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);
 		injectMethod(job.builderType, newMethod);
+		JavacNode methodNode = new JavacNode(job.builderType, newMethod, Kind.METHOD);
+		copyJavadoc(methodNode, originalFieldNode);
 	}
 	
 	private void addObtainVia(BuilderFieldData bfd, JavacNode node) {
```
</details>

<details>
<summary><b>Attempt 4: Compile / Test Error</b></summary>

```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 970)
		JavacNode methodNode = new JavacNode(job.builderType, newMethod, Kind.METHOD);
		                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
The constructor JavacNode(JavacNode, JCTree.JCMethodDecl, AST.Kind) is undefined
----------
2. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 971)
		copyJavadoc(methodNode, originalFieldNode);
		^^^^^^^^^^^
The method copyJavadoc(JavacNode, JCTree, JavacHandlerUtil.CopyJavadoc) in the type JavacHandlerUtil is not applicable for the arguments (JavacNode, JavacNode)
----------
```
</details>

### Repair Attempt 5 (`compile_failed`)
<details>
<summary><b>Attempt 5: User Prompt</b></summary>

```text
Your patch failed repository compilation / Checkstyle verification inside the target build environment.
Build error output:
```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 970)
		JavacNode methodNode = new JavacNode(job.builderType, newMethod, Kind.METHOD);
		                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
The constructor JavacNode(JavacNode, JCTree.JCMethodDecl, AST.Kind) is undefined
----------
2. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 971)
		copyJavadoc(methodNode, originalFieldNode);
		^^^^^^^^^^^
The method copyJavadoc(JavacNode, JCTree, JavacHandlerUtil.CopyJavadoc) in the type JavacHandlerUtil is not applicable for the arguments (JavacNode, JavacNode)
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
      "file": "src/core/lombok/javac/handlers/HandleSuperBuilder.java",
      "search": "JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);\n\t\tinjectMethod(job.builderType, newMethod);",
      "replace": "JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);\n\t\tinjectMethod(job.builderType, newMethod);\n\t\tJavacNode methodNode = new JavacNode(job.builderType, newMethod, JavacNode.Kind.METHOD);\n\t\tcopyJavadoc(methodNode, originalFieldNode.get(), CopyJavadoc.COPY_JAVADOC);"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 5: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 1ebbccc..c295181 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -967,6 +967,8 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 
 		JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);
 		injectMethod(job.builderType, newMethod);
+		JavacNode methodNode = new JavacNode(job.builderType, newMethod, JavacNode.Kind.METHOD);
+		copyJavadoc(methodNode, originalFieldNode.get(), CopyJavadoc.COPY_JAVADOC);
 	}
 	
 	private void addObtainVia(BuilderFieldData bfd, JavacNode node) {
```
</details>

<details>
<summary><b>Attempt 5: Compile / Test Error</b></summary>

```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 970)
		JavacNode methodNode = new JavacNode(job.builderType, newMethod, JavacNode.Kind.METHOD);
		                                                                           ^^^^
Kind cannot be resolved or is not a field
----------
2. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 971)
		copyJavadoc(methodNode, originalFieldNode.get(), CopyJavadoc.COPY_JAVADOC);
		                                                             ^^^^^^^^^^^^
COPY_JAVADOC cannot be resolved or is not a field
----------
```
</details>

### Repair Attempt 6 (`compile_failed`)
<details>
<summary><b>Attempt 6: User Prompt</b></summary>

```text
Your patch failed repository compilation / Checkstyle verification inside the target build environment.
Build error output:
```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 970)
		JavacNode methodNode = new JavacNode(job.builderType, newMethod, JavacNode.Kind.METHOD);
		                                                                           ^^^^
Kind cannot be resolved or is not a field
----------
2. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 971)
		copyJavadoc(methodNode, originalFieldNode.get(), CopyJavadoc.COPY_JAVADOC);
		                                                             ^^^^^^^^^^^^
COPY_JAVADOC cannot be resolved or is not a field
----------

```
Fix all compiler, API, and Checkstyle issues while editing ONLY the localized files, and return a complete updated JSON `edits` list against the original unpatched file contents.
```
</details>

<details>
<summary><b>Attempt 6: Raw LLM Response</b></summary>

```text
{
  "edits": [
    {
      "file": "src/core/lombok/javac/handlers/HandleSuperBuilder.java",
      "search": "JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);\n\t\tinjectMethod(job.builderType, newMethod);",
      "replace": "JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);\n\t\tinjectMethod(job.builderType, newMethod);\n\t\tJavacNode methodNode = new JavacNode(job.builderType, newMethod, Kind.METHOD);\n\t\tcopyJavadoc(methodNode, originalFieldNode.get(), JavacHandlerUtil.CopyJavadoc.COPY_JAVADOC);"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 6: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 1ebbccc..9f39077 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -967,6 +967,8 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 
 		JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);
 		injectMethod(job.builderType, newMethod);
+		JavacNode methodNode = new JavacNode(job.builderType, newMethod, Kind.METHOD);
+		copyJavadoc(methodNode, originalFieldNode.get(), JavacHandlerUtil.CopyJavadoc.COPY_JAVADOC);
 	}
 	
 	private void addObtainVia(BuilderFieldData bfd, JavacNode node) {
```
</details>

<details>
<summary><b>Attempt 6: Compile / Test Error</b></summary>

```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 970)
		JavacNode methodNode = new JavacNode(job.builderType, newMethod, Kind.METHOD);
		                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
The constructor JavacNode(JavacNode, JCTree.JCMethodDecl, AST.Kind) is undefined
----------
2. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 971)
		copyJavadoc(methodNode, originalFieldNode.get(), JavacHandlerUtil.CopyJavadoc.COPY_JAVADOC);
		                                                                              ^^^^^^^^^^^^
COPY_JAVADOC cannot be resolved or is not a field
----------
```
</details>

### Repair Attempt 7 (`compile_failed`)
<details>
<summary><b>Attempt 7: User Prompt</b></summary>

```text
Your previous patch failed Stage-3 SWE-bench verification tests.
Previous patch that was evaluated:
```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 1ebbccc..9f39077 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -967,6 +967,8 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 
 		JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);
 		injectMethod(job.builderType, newMethod);
+		JavacNode methodNode = new JavacNode(job.builderType, newMethod, Kind.METHOD);
+		copyJavadoc(methodNode, originalFieldNode.get(), JavacHandlerUtil.CopyJavadoc.COPY_JAVADOC);
 	}
 	
 	private void addObtainVia(BuilderFieldData bfd, JavacNode node) {
```
Verification feedback (sanitized):
```text
Stage-3 SWE-bench Verification Failed:
- Patch applied cleanly: No
- FAIL_TO_PASS: 0/0 passed
- PASS_TO_PASS: 0/0 passed
- Summary: Patch failed to apply cleanly
- Sanitized failure diagnostics:
  1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 970)
  2. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 971)
```
Carefully re-read the Issue Description and diagnose why your previous patch failed these tests.
Keep any edits from your previous patch that are still required, add/revise edits for the remaining issue, and return a COMPLETE updated JSON `edits` list whose `search` blocks match verbatim against the ORIGINAL unpatched `base_commit` file contents (NOT against your previous patch).
```
</details>

<details>
<summary><b>Attempt 7: Raw LLM Response</b></summary>

```text
{
  "edits": [
    {
      "file": "src/core/lombok/javac/handlers/HandleSuperBuilder.java",
      "search": "JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);\n\t\tinjectMethod(job.builderType, newMethod);",
      "replace": "JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);\n\t\tJavacNode methodNode = injectMethod(job.builderType, newMethod);\n\t\tcopyJavadoc(methodNode, originalFieldNode);"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 7: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 1ebbccc..beaa865 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -966,7 +966,8 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		returnType = addCheckerFrameworkReturnsReceiver(returnType, maker, job.builderType, job.checkerFramework);
 
 		JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);
-		injectMethod(job.builderType, newMethod);
+		JavacNode methodNode = injectMethod(job.builderType, newMethod);
+		copyJavadoc(methodNode, originalFieldNode);
 	}
 	
 	private void addObtainVia(BuilderFieldData bfd, JavacNode node) {
```
</details>

<details>
<summary><b>Attempt 7: Compile / Test Error</b></summary>

```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 969)
		JavacNode methodNode = injectMethod(job.builderType, newMethod);
		                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Type mismatch: cannot convert from void to JavacNode
----------
2. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 970)
		copyJavadoc(methodNode, originalFieldNode);
		^^^^^^^^^^^
The method copyJavadoc(JavacNode, JCTree, JavacHandlerUtil.CopyJavadoc) in the type JavacHandlerUtil is not applicable for the arguments (JavacNode, JavacNode)
----------
```
</details>

### Repair Attempt 8 (`compile_failed`)
<details>
<summary><b>Attempt 8: User Prompt</b></summary>

```text
Your patch failed repository compilation / Checkstyle verification inside the target build environment.
Build error output:
```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 969)
		JavacNode methodNode = injectMethod(job.builderType, newMethod);
		                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Type mismatch: cannot convert from void to JavacNode
----------
2. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 970)
		copyJavadoc(methodNode, originalFieldNode);
		^^^^^^^^^^^
The method copyJavadoc(JavacNode, JCTree, JavacHandlerUtil.CopyJavadoc) in the type JavacHandlerUtil is not applicable for the arguments (JavacNode, JavacNode)
----------

```
Fix all compiler, API, and Checkstyle issues while editing ONLY the localized files, and return a complete updated JSON `edits` list against the original unpatched file contents.
```
</details>

<details>
<summary><b>Attempt 8: Raw LLM Response</b></summary>

```text
{
  "edits": [
    {
      "file": "src/core/lombok/javac/handlers/HandleSuperBuilder.java",
      "search": "JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);\n\t\tinjectMethod(job.builderType, newMethod);",
      "replace": "JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);\n\t\tinjectMethod(job.builderType, newMethod);\n\t\tcopyJavadoc(newMethod, originalFieldNode.get());"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 8: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 1ebbccc..653d536 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -967,6 +967,7 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 
 		JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);
 		injectMethod(job.builderType, newMethod);
+		copyJavadoc(newMethod, originalFieldNode.get());
 	}
 	
 	private void addObtainVia(BuilderFieldData bfd, JavacNode node) {
```
</details>

<details>
<summary><b>Attempt 8: Compile / Test Error</b></summary>

```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 970)
		copyJavadoc(newMethod, originalFieldNode.get());
		^^^^^^^^^^^
The method copyJavadoc(JavacNode, JCTree, JavacHandlerUtil.CopyJavadoc) in the type JavacHandlerUtil is not applicable for the arguments (JCTree.JCMethodDecl, JCTree)
----------
```
</details>

### Repair Attempt 9 (`compile_failed`)
<details>
<summary><b>Attempt 9: User Prompt</b></summary>

```text
Your patch failed repository compilation / Checkstyle verification inside the target build environment.
Build error output:
```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 970)
		copyJavadoc(newMethod, originalFieldNode.get());
		^^^^^^^^^^^
The method copyJavadoc(JavacNode, JCTree, JavacHandlerUtil.CopyJavadoc) in the type JavacHandlerUtil is not applicable for the arguments (JCTree.JCMethodDecl, JCTree)
----------

```
Fix all compiler, API, and Checkstyle issues while editing ONLY the localized files, and return a complete updated JSON `edits` list against the original unpatched file contents.
```
</details>

<details>
<summary><b>Attempt 9: Raw LLM Response</b></summary>

```text
{
  "edits": [
    {
      "file": "src/core/lombok/javac/handlers/HandleSuperBuilder.java",
      "search": "import java.util.HashSet;\n\nimport javax.lang.model.element.Modifier;",
      "replace": "import java.util.HashSet;\n\nimport javax.lang.model.element.Modifier;\nimport lombok.javac.JavacNode;"
    },
    {
      "file": "src/core/lombok/javac/handlers/HandleSuperBuilder.java",
      "search": "JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);\n\t\tinjectMethod(job.builderType, newMethod);",
      "replace": "JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);\n\t\tinjectMethod(job.builderType, newMethod);\n\t\tJavacNode methodNode = new JavacNode(job.builderType, newMethod, JavacNode.Kind.METHOD);\n\t\tcopyJavadoc(methodNode, originalFieldNode);"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 9: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 1ebbccc..749f256 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -31,6 +31,7 @@ import java.util.Collections;
 import java.util.HashSet;
 
 import javax.lang.model.element.Modifier;
+import lombok.javac.JavacNode;
 
 import com.sun.tools.javac.code.BoundKind;
 import com.sun.tools.javac.code.Flags;
@@ -967,6 +968,8 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 
 		JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);
 		injectMethod(job.builderType, newMethod);
+		JavacNode methodNode = new JavacNode(job.builderType, newMethod, JavacNode.Kind.METHOD);
+		copyJavadoc(methodNode, originalFieldNode);
 	}
 	
 	private void addObtainVia(BuilderFieldData bfd, JavacNode node) {
```
</details>

<details>
<summary><b>Attempt 9: Compile / Test Error</b></summary>

```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
2. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 971)
		JavacNode methodNode = new JavacNode(job.builderType, newMethod, JavacNode.Kind.METHOD);
		                                                                           ^^^^
Kind cannot be resolved or is not a field
----------
3. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 972)
		copyJavadoc(methodNode, originalFieldNode);
		^^^^^^^^^^^
The method copyJavadoc(JavacNode, JCTree, JavacHandlerUtil.CopyJavadoc) in the type JavacHandlerUtil is not applicable for the arguments (JavacNode, JavacNode)
----------
```
</details>

## Stage-3 Verification Attempts
| Verification Attempt | Feedback Mode | Applied | F2P | P2P | Resolved | Eval Latency |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `none (zero-oracle)` | ❌ No | 0/0 | 0/0 | ❌ No | 39.73s |
| 2 | `sanitized` | ❌ No | 0/0 | 0/0 | ❌ No | 39.43s |
| 3 | `sanitized` | ❌ No | 0/0 | 0/0 | ❌ No | 39.60s |

### Verification Attempt 1 (Failed)
- **Failure Reason:** Patch failed to apply cleanly
<details>
<summary><b>Verification Attempt 1: Evaluated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 1ebbccc..9f39077 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -967,6 +967,8 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 
 		JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);
 		injectMethod(job.builderType, newMethod);
+		JavacNode methodNode = new JavacNode(job.builderType, newMethod, Kind.METHOD);
+		copyJavadoc(methodNode, originalFieldNode.get(), JavacHandlerUtil.CopyJavadoc.COPY_JAVADOC);
 	}
 	
 	private void addObtainVia(BuilderFieldData bfd, JavacNode node) {
```
</details>

### Verification Attempt 2 (Failed)
- **Failure Reason:** Patch failed to apply cleanly
<details>
<summary><b>Verification Attempt 2: Feedback Sent to LLM</b></summary>

```text
Stage-3 SWE-bench Verification Failed:
- Patch applied cleanly: No
- FAIL_TO_PASS: 0/0 passed
- PASS_TO_PASS: 0/0 passed
- Summary: Patch failed to apply cleanly
- Sanitized failure diagnostics:
  1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 970)
  2. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 971)
```
</details>

<details>
<summary><b>Verification Attempt 2: Evaluated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 1ebbccc..9f39077 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -967,6 +967,8 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 
 		JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);
 		injectMethod(job.builderType, newMethod);
+		JavacNode methodNode = new JavacNode(job.builderType, newMethod, Kind.METHOD);
+		copyJavadoc(methodNode, originalFieldNode.get(), JavacHandlerUtil.CopyJavadoc.COPY_JAVADOC);
 	}
 	
 	private void addObtainVia(BuilderFieldData bfd, JavacNode node) {
```
</details>

### Verification Attempt 3 (Failed)
- **Failure Reason:** Patch failed to apply cleanly
<details>
<summary><b>Verification Attempt 3: Feedback Sent to LLM</b></summary>

```text
Stage-3 SWE-bench Verification Failed:
- Patch applied cleanly: No
- FAIL_TO_PASS: 0/0 passed
- PASS_TO_PASS: 0/0 passed
- Summary: Patch failed to apply cleanly
- Sanitized failure diagnostics:
  1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 970)
  2. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 971)
```
</details>

<details>
<summary><b>Verification Attempt 3: Evaluated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 1ebbccc..749f256 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -31,6 +31,7 @@ import java.util.Collections;
 import java.util.HashSet;
 
 import javax.lang.model.element.Modifier;
+import lombok.javac.JavacNode;
 
 import com.sun.tools.javac.code.BoundKind;
 import com.sun.tools.javac.code.Flags;
@@ -967,6 +968,8 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 
 		JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);
 		injectMethod(job.builderType, newMethod);
+		JavacNode methodNode = new JavacNode(job.builderType, newMethod, JavacNode.Kind.METHOD);
+		copyJavadoc(methodNode, originalFieldNode);
 	}
 	
 	private void addObtainVia(BuilderFieldData bfd, JavacNode node) {
```
</details>

## Turn 1: Initial Prompts Given to Subject LLM

<details>
<summary><b>View System Prompt</b></summary>

```text
You are an expert Java program analysis and defect localization system.
You are provided with a real-world bug description AND deterministic static analysis facts extracted from the compiled Java bytecode using the SootUp framework.

You have access to repository source code inspection and navigation tools:
- find_files: Finds files matching a glob pattern (e.g. '*Handler*.java', '*Adapter*.java').
- list_directory: Lists directory layout and packages (e.g. 'src/main/java' or empty for repository root).
- search_source_code: Searches the codebase for keywords, classes, method names, or regex patterns.
- read_source_file: Reads line ranges from Java source files in the repository.

Pay close attention to the bytecode static analysis facts (e.g., class hierarchies, overriding subclasses across outer files, invocation containers, and allocation sites).
Do not ignore static evidence. Use the source code inspection tools to verify the exact faulty lines and methods.

CRITICAL MULTI-FILE INSTRUCTION:
Real-world Java defects frequently span multiple files (e.g., companion subclasses, overloaded/shared API callers, utility/helper methods and their upstream callers, or factory methods instantiating inner/anonymous classes in separate outer classes).
When the static bytecode facts list subclasses/implementations or matching invocation/allocation sites in OTHER declaring outer files/containers (`Declaring outer files/classes:`, `Containers summary:`, or `Container sites overview:`, including inner/anonymous helpers annotated `(via ...)`), you MUST inspect ALL relevant companion containers using `read_source_file` before concluding. Also inspect companion production files returned by your own `search_source_code` calls when searching for a shared helper/method invoked by the faulty code. Do NOT stop after finding a defect in the first file when companion containers share the same callee/API pattern. Do NOT exclude sibling or companion classes that repeat the same faulty pattern or invoke the same callee/API overload simply because the issue report only showed one example class or type; verify whether the actual argument or logic at the shared call truly differs before excluding them (for example, if a companion validates or converts a value locally yet still passes the original raw/unconverted value into the shared call, it is still affected). Conversely, exclude unrelated files once verified.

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
### Base Commit: 28e5ddb075b61525ba686f3ed6ecbf7f762fc558

### Problem Statement:
[BUG] @SuperBuilder does not generate Javadoc.
When is use `@SuperBuilder` on the class the javadoc is no generated, with `@Builder` the javadoc is correctly generated.

Lombok version: 1.18.20



### Deterministic Static Analysis Facts (SootUp Bytecode Extractor):
=== CLASS HIERARCHY FACT ===
Target: lombok.javac.JavacAnnotationHandler

Superclasses:
 - java.lang.Object

Subclasses:
 (Found 40 subclasses across 30 declaring files/containers):
 Declaring outer files/classes: lombok.javac.handlers.HandleAccessors, lombok.javac.handlers.HandleBuilder, lombok.javac.handlers.HandleBuilderDefault, lombok.javac.handlers.HandleBuilderDefaultRemove, lombok.javac.handlers.HandleBuilderRemove, lombok.javac.handlers.HandleCleanup, lombok.javac.handlers.HandleConstructor, lombok.javac.handlers.HandleData, lombok.javac.handlers.HandleDelegate, lombok.javac.handlers.HandleEqualsAndHashCode, lombok.javac.handlers.HandleExtensionMethod, lombok.javac.handlers.HandleFieldNameConstants, lombok.javac.handlers.HandleGetter, lombok.javac.handlers.HandleHelper, lombok.javac.handlers.HandleJacksonized, ... (+15 more)

 [Declared in file/class: lombok.javac.handlers.HandleAccessors] (1 subclasses):
   - lombok.javac.handlers.HandleAccessors

 [Declared in file/class: lombok.javac.handlers.HandleBuilder] (1 subclasses):
   - lombok.javac.handlers.HandleBuilder

 [Declared in file/class: lombok.javac.handlers.HandleBuilderDefault] (1 subclasses):
   - lombok.javac.handlers.HandleBuilderDefault

 [Declared in file/class: lombok.javac.handlers.HandleBuilderDefaultRemove] (1 subclasses):
   - lombok.javac.handlers.HandleBuilderDefaultRemove

  ... (truncated for conciseness)

=== CLASS HIERARCHY FACT ===
Target: lombok.eclipse.EclipseAnnotationHandler

Superclasses:
 - java.lang.Object

Subclasses:
 (Found 36 subclasses across 26 declaring files/containers):
 Declaring outer files/classes: lombok.eclipse.handlers.HandleAccessors, lombok.eclipse.handlers.HandleBuilder, lombok.eclipse.handlers.HandleBuilderDefault, lombok.eclipse.handlers.HandleCleanup, lombok.eclipse.handlers.HandleConstructor, lombok.eclipse.handlers.HandleData, lombok.eclipse.handlers.HandleDelegate, lombok.eclipse.handlers.HandleEqualsAndHashCode, lombok.eclipse.handlers.HandleExtensionMethod, lombok.eclipse.handlers.HandleFieldNameConstants, lombok.eclipse.handlers.HandleGetter, lombok.eclipse.handlers.HandleHelper, lombok.eclipse.handlers.HandleJacksonized, lombok.eclipse.handlers.HandleLog, lombok.eclipse.handlers.HandleNonNull, ... (+11 more)

 [Declared in file/class: lombok.eclipse.handlers.HandleAccessors] (1 subclasses):
   - lombok.eclipse.handlers.HandleAccessors

 [Declared in file/class: lombok.eclipse.handlers.HandleBuilder] (1 subclasses):
   - lombok.eclipse.handlers.HandleBuilder
  ... (truncated for budget)

=== CLASS HIERARCHY FACT ===
Target: lombok.javac.handlers.HandleSuperBuilder

Superclasses:
 - lombok.javac.JavacAnnotationHandler
 - java.lang.Object

Subclasses:
 (None)

Implemented Interfaces:

### Task Instructions:
Analyze the Java source code and the deterministic SootUp static analysis facts above.
Use the repository navigation and inspection tools (find_files, list_directory, search_source_code, read_source_file) to inspect the relevant classes, methods, and line ranges.
Identify all root-cause bug locations, including multi-file links, polymorphic dispatches, and anonymous classes.
Produce your localization diagnosis in the required JSON format.
```
</details>
