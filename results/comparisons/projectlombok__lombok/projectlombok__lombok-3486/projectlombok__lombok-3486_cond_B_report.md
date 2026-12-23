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
- **Gold Files (6):** `src/core/lombok/eclipse/handlers/HandleSuperBuilder.java, src/core/lombok/javac/handlers/HandleSuperBuilder.java, src/core/lombok/javac/handlers/HandleBuilder.java, src/core/lombok/javac/handlers/JavacHandlerUtil.java, src/core/lombok/eclipse/handlers/HandleBuilder.java, src/core/lombok/eclipse/handlers/EclipseHandlerUtil.java`
- **Predicted Files (1):** `src/core/lombok/javac/handlers/HandleSuperBuilder.java`
- **Matched Files (1):** `src/core/lombok/javac/handlers/HandleSuperBuilder.java`
- **Missed Files (3):** `src/core/lombok/eclipse/handlers/EclipseHandlerUtil.java, src/core/lombok/eclipse/handlers/HandleBuilder.java, src/core/lombok/javac/handlers/JavacHandlerUtil.java`

## RQ2: Efficiency & Cost
| Metric | Value |
| :--- | :--- |
| Tool Calls Count | 12 (12 Source, 0 SootUp MCP) |
| Prompt Tokens | 96370 |
| Completion Tokens | 1444 |
| Total Tokens | 97814 |
| Execution Latency | 37.54s |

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
| Repair Tokens | 73129 |
| Repair Latency | 420.16s |
| Verification Latency | 117.89s |

## Step-by-Step Tool Execution Trace
| Step | Tool Type | Tool Name | Arguments | Output Preview |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Source Tool | `search_source_code` | `{"query": "SuperBuilder", "path": "", "file_pattern": "*.java", "max_results"...` | === Search Results for 'SuperBuilder' (20 matches) === src/core/lombok/ConfigurationKeys.java:677... |
| 2 | Source Tool | `search_source_code` | `{"query": "javadoc", "path": "src/core/lombok/javac/handlers", "file_pattern"...` | === Search Results for 'javadoc' (20 matches) === src/core/lombok/javac/handlers/HandleWithBy.jav... |
| 3 | Source Tool | `search_source_code` | `{"query": "copyJavadoc", "path": "src/core/lombok/javac/handlers", "file_patt...` | === Search Results for 'copyJavadoc' (15 matches) === src/core/lombok/javac/handlers/HandleWithBy... |
| 4 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleBuilder.java", "start_lin...` | === File: src/core/lombok/javac/handlers/HandleBuilder.java (Lines 1-200 of 1033) ===    1 \| /* ... |
| 5 | Source Tool | `search_source_code` | `{"query": "copyJavadoc(bfd.originalFieldNode", "path": "src/core/lombok/javac...` | === Search Results for 'copyJavadoc(bfd.originalFieldNode' (1 matches) === src/core/lombok/javac/... |
| 6 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleBuilder.java", "start_lin...` | === File: src/core/lombok/javac/handlers/HandleBuilder.java (Lines 910-960 of 1033) ===  910 \| 	... |
| 7 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "star...` | === File: src/core/lombok/javac/handlers/HandleSuperBuilder.java (Lines 1-200 of 1163) ===    1 \... |
| 8 | Source Tool | `search_source_code` | `{"query": "copyJavadoc", "path": "src/core/lombok/javac/handlers/HandleSuperB...` | No matches found for query 'copyJavadoc' under 'src/core/lombok/javac/handlers/HandleSuperBuilder... |
| 9 | Source Tool | `search_source_code` | `{"query": "makePrefixedSetterMethodForBuilder", "path": "src/core/lombok/java...` | No matches found for query 'makePrefixedSetterMethodForBuilder' under 'src/core/lombok/javac/hand... |
| 10 | Source Tool | `search_source_code` | `{"query": "makeBuilderClass", "path": "src/core/lombok/javac/handlers/HandleS...` | No matches found for query 'makeBuilderClass' under 'src/core/lombok/javac/handlers/HandleSuperBu... |
| 11 | Source Tool | `search_source_code` | `{"query": "newMethod", "path": "src/core/lombok/javac/handlers/HandleSuperBui...` | === Search Results for 'newMethod' (2 matches) === src/core/lombok/javac/handlers/HandleSuperBuil... |
| 12 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "star...` | === File: src/core/lombok/javac/handlers/HandleSuperBuilder.java (Lines 940-1000 of 1163) ===  94... |

## LLM Model Final Diagnosis
```json
The generateSimpleSetterMethodForBuilder does not copy Javadoc. It just creates setter method via HandleSetter.createSetter but does not call copyJavadoc. In HandleBuilder, after creating setter, they call copyJavadoc (or copyJavadocFromParam). So missing Javadoc copy is the bug.

Thus root cause: SuperBuilder's setter generation does not copy Javadoc from original field, unlike Builder. The fix: add copyJavadoc call similar to HandleBuilder.

Thus bug location: method generateSimpleSetterMethodForBuilder in HandleSuperBuilder (lines around 952-970). Also maybe need to copy Javadoc for builder methods (like build, toBuilder). But primary missing is copyJavadoc.

Thus we need to list file path: src/core/lombok/javac/handlers/HandleSuperBuilder.java, class HandleSuperBuilder, method generateSimpleSetterMethodForBuilder (or the call to createSetter). Provide line numbers 952-970.

Let's capture exact lines numbers. Already have lines 952-970. Provide lines 952-970 inclusive.

Thus JSON: localized_files list that file, localized_classes: lombok.javac.handlers.HandleSuperBuilder, localized_methods: lombok.javac.handlers.HandleSuperBuilder.generateSimpleSetterMethodForBuilder, localized_lines: mapping file to [952,970] (maybe include 965-969). Provide root cause explanation.


{
  "localized_files": ["src/core/lombok/javac/handlers/HandleSuperBuilder.java"],
  "localized_classes": ["lombok.javac.handlers.HandleSuperBuilder"],
  "localized_methods": ["lombok.javac.handlers.HandleSuperBuilder.generateSimpleSetterMethodForBuilder"],
  "localized_lines": {
    "src/core/lombok/javac/handlers/HandleSuperBuilder.java": [952, 970]
  },
  "root_cause_explanation": "The `@SuperBuilder` handler generates builder setter methods in `generateSimpleSetterMethodForBuilder`. Unlike the regular `@Builder` handler, it creates the setter via `HandleSetter.createSetter` but never copies the original field's Javadoc to the generated method. The `copyJavadoc` (or `copyJavadocFromParam`) call present in `HandleBuilder` is missing here, so any Javadoc on the source field is omitted from the generated builder API. This omission causes the observed bug where Javadoc is not generated for builders created with `@SuperBuilder`."
}
```

## Stage-2 Repair Attempts
| Attempt | Verification Round | Status | Compile Check | Tokens | Latency |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 1 | `compile_failed` | ❌ Failed | 5324 | 24.01s |
| 2 | 1 | `compile_failed` | ❌ Failed | 6078 | 28.00s |
| 3 | 1 | `compile_failed` | ❌ Failed | 5682 | 24.55s |
| 4 | 2 | `compile_failed` | ❌ Failed | 8656 | 57.54s |
| 5 | 2 | `compile_failed` | ❌ Failed | 8735 | 60.70s |
| 6 | 2 | `compile_failed` | ❌ Failed | 8102 | 40.84s |
| 7 | 3 | `compile_failed` | ❌ Failed | 8048 | 28.38s |
| 8 | 3 | `compile_failed` | ❌ Failed | 9987 | 61.41s |
| 9 | 3 | `compile_failed` | ❌ Failed | 12517 | 94.59s |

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
[BUG] @SuperBuilder does not generate Javadoc.
When is use `@SuperBuilder` on the class the javadoc is no generated, with `@Builder` the javadoc is correctly generated.

Lombok version: 1.18.20



### Stage-1 Fault Localization (Condition B):
- Localized files: ['src/core/lombok/javac/handlers/HandleSuperBuilder.java']
- Localized methods: ['lombok.javac.handlers.HandleSuperBuilder.generateSimpleSetterMethodForBuilder']
- Diagnosis summary: The `@SuperBuilder` handler generates builder setter methods in `generateSimpleSetterMethodForBuilder`. Unlike the regular `@Builder` handler, it creates the setter via `HandleSetter.createSetter` but never copies the original field's Javadoc to the generated method. The `copyJavadoc` (or `copyJavadocFromParam`) call present in `HandleBuilder` is missing here, so any Javadoc on the source field is omitted from the generated builder API. This omission causes the observed bug where Javadoc is not generated for builders created with `@SuperBuilder`.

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
      "search": "JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);",
      "replace": "JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);\n\t\t\tcopyJavadoc(originalFieldNode, newMethod);"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 1: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 1ebbccc..a0874ba 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -966,6 +966,7 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		returnType = addCheckerFrameworkReturnsReceiver(returnType, maker, job.builderType, job.checkerFramework);
 
 		JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);
+			copyJavadoc(originalFieldNode, newMethod);
 		injectMethod(job.builderType, newMethod);
 	}
```
</details>

<details>
<summary><b>Attempt 1: Compile / Test Error</b></summary>

```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 969)
			copyJavadoc(originalFieldNode, newMethod);
			^^^^^^^^^^^
The method copyJavadoc(JavacNode, JCTree, JavacHandlerUtil.CopyJavadoc) in the type JavacHandlerUtil is not applicable for the arguments (JavacNode, JCTree.JCMethodDecl)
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
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 969)
			copyJavadoc(originalFieldNode, newMethod);
			^^^^^^^^^^^
The method copyJavadoc(JavacNode, JCTree, JavacHandlerUtil.CopyJavadoc) in the type JavacHandlerUtil is not applicable for the arguments (JavacNode, JCTree.JCMethodDecl)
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
      "search": "JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);",
      "replace": "JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);\n\t\t\tJavacHandlerUtil.copyJavadoc(originalFieldNode, newMethod, JavacHandlerUtil.CopyJavadoc.FROM_FIELD);"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 2: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 1ebbccc..aaa6a77 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -966,6 +966,7 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		returnType = addCheckerFrameworkReturnsReceiver(returnType, maker, job.builderType, job.checkerFramework);
 
 		JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);
+			JavacHandlerUtil.copyJavadoc(originalFieldNode, newMethod, JavacHandlerUtil.CopyJavadoc.FROM_FIELD);
 		injectMethod(job.builderType, newMethod);
 	}
```
</details>

<details>
<summary><b>Attempt 2: Compile / Test Error</b></summary>

```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 969)
			JavacHandlerUtil.copyJavadoc(originalFieldNode, newMethod, JavacHandlerUtil.CopyJavadoc.FROM_FIELD);
			                                                                                        ^^^^^^^^^^
FROM_FIELD cannot be resolved or is not a field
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
			JavacHandlerUtil.copyJavadoc(originalFieldNode, newMethod, JavacHandlerUtil.CopyJavadoc.FROM_FIELD);
			                                                                                        ^^^^^^^^^^
FROM_FIELD cannot be resolved or is not a field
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
      "search": "JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);",
      "replace": "JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);\n\t\t\tcopyJavadoc(originalFieldNode, newMethod);"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 3: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 1ebbccc..a0874ba 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -966,6 +966,7 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		returnType = addCheckerFrameworkReturnsReceiver(returnType, maker, job.builderType, job.checkerFramework);
 
 		JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);
+			copyJavadoc(originalFieldNode, newMethod);
 		injectMethod(job.builderType, newMethod);
 	}
```
</details>

<details>
<summary><b>Attempt 3: Compile / Test Error</b></summary>

```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 969)
			copyJavadoc(originalFieldNode, newMethod);
			^^^^^^^^^^^
The method copyJavadoc(JavacNode, JCTree, JavacHandlerUtil.CopyJavadoc) in the type JavacHandlerUtil is not applicable for the arguments (JavacNode, JCTree.JCMethodDecl)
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
index 1ebbccc..a0874ba 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -966,6 +966,7 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		returnType = addCheckerFrameworkReturnsReceiver(returnType, maker, job.builderType, job.checkerFramework);
 
 		JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);
+			copyJavadoc(originalFieldNode, newMethod);
 		injectMethod(job.builderType, newMethod);
 	}
```
Verification feedback (sanitized):
```text
Stage-3 SWE-bench Verification Failed:
- Patch applied cleanly: No
- FAIL_TO_PASS: 0/0 passed
- PASS_TO_PASS: 0/0 passed
- Summary: Patch failed to apply cleanly
- Sanitized failure diagnostics:
  1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 969)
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
      "search": "JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);\n\t\t\tinjectMethod(job.builderType, newMethod);",
      "replace": "JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);\n\t\t\tcopyJavadoc(originalFieldNode, newMethod, CopyJavadoc.FROM_FIELD);\n\t\t\tinjectMethod(job.builderType, newMethod);"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 4: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 1ebbccc..f23bf99 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -965,8 +965,9 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(originalFieldNode);
 		returnType = addCheckerFrameworkReturnsReceiver(returnType, maker, job.builderType, job.checkerFramework);
 
-		JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);
-		injectMethod(job.builderType, newMethod);
+JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);
+			copyJavadoc(originalFieldNode, newMethod, CopyJavadoc.FROM_FIELD);
+			injectMethod(job.builderType, newMethod);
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
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 969)
			copyJavadoc(originalFieldNode, newMethod, CopyJavadoc.FROM_FIELD);
			                                                      ^^^^^^^^^^
FROM_FIELD cannot be resolved or is not a field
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
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 969)
			copyJavadoc(originalFieldNode, newMethod, CopyJavadoc.FROM_FIELD);
			                                                      ^^^^^^^^^^
FROM_FIELD cannot be resolved or is not a field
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
      "search": "\t\tJCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);\n\t\tinjectMethod(job.builderType, newMethod);",
      "replace": "\t\tJCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);\n\t\tJavacHandlerUtil.copyJavadoc(originalFieldNode, newMethod, JavacHandlerUtil.CopyJavadoc.FROM_FIELD);\n\t\tinjectMethod(job.builderType, newMethod);"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 5: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 1ebbccc..df4062f 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -966,6 +966,7 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		returnType = addCheckerFrameworkReturnsReceiver(returnType, maker, job.builderType, job.checkerFramework);
 
 		JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);
+		JavacHandlerUtil.copyJavadoc(originalFieldNode, newMethod, JavacHandlerUtil.CopyJavadoc.FROM_FIELD);
 		injectMethod(job.builderType, newMethod);
 	}
```
</details>

<details>
<summary><b>Attempt 5: Compile / Test Error</b></summary>

```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 969)
		JavacHandlerUtil.copyJavadoc(originalFieldNode, newMethod, JavacHandlerUtil.CopyJavadoc.FROM_FIELD);
		                                                                                        ^^^^^^^^^^
FROM_FIELD cannot be resolved or is not a field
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
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 969)
		JavacHandlerUtil.copyJavadoc(originalFieldNode, newMethod, JavacHandlerUtil.CopyJavadoc.FROM_FIELD);
		                                                                                        ^^^^^^^^^^
FROM_FIELD cannot be resolved or is not a field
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
      "search": "\t\tJCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);\n\t\tinjectMethod(job.builderType, newMethod);",
      "replace": "\t\tJCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);\n\t\tcopyJavadoc(originalFieldNode, newMethod);\n\t\tinjectMethod(job.builderType, newMethod);"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 6: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 1ebbccc..18a14e3 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -966,6 +966,7 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		returnType = addCheckerFrameworkReturnsReceiver(returnType, maker, job.builderType, job.checkerFramework);
 
 		JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);
+		copyJavadoc(originalFieldNode, newMethod);
 		injectMethod(job.builderType, newMethod);
 	}
```
</details>

<details>
<summary><b>Attempt 6: Compile / Test Error</b></summary>

```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 969)
		copyJavadoc(originalFieldNode, newMethod);
		^^^^^^^^^^^
The method copyJavadoc(JavacNode, JCTree, JavacHandlerUtil.CopyJavadoc) in the type JavacHandlerUtil is not applicable for the arguments (JavacNode, JCTree.JCMethodDecl)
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
index 1ebbccc..18a14e3 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -966,6 +966,7 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		returnType = addCheckerFrameworkReturnsReceiver(returnType, maker, job.builderType, job.checkerFramework);
 
 		JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);
+		copyJavadoc(originalFieldNode, newMethod);
 		injectMethod(job.builderType, newMethod);
 	}
```
Verification feedback (sanitized):
```text
Stage-3 SWE-bench Verification Failed:
- Patch applied cleanly: No
- FAIL_TO_PASS: 0/0 passed
- PASS_TO_PASS: 0/0 passed
- Summary: Patch failed to apply cleanly
- Sanitized failure diagnostics:
  1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 969)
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
      "search": "\tJCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);\n\tinjectMethod(job.builderType, newMethod);",
      "replace": "\tJCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);\n\tcopyJavadoc(originalFieldNode, newMethod);\n\tinjectMethod(job.builderType, newMethod);"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 7: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 1ebbccc..dc3fc2e 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -965,8 +965,9 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(originalFieldNode);
 		returnType = addCheckerFrameworkReturnsReceiver(returnType, maker, job.builderType, job.checkerFramework);
 
-		JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);
-		injectMethod(job.builderType, newMethod);
+	JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);
+	copyJavadoc(originalFieldNode, newMethod);
+	injectMethod(job.builderType, newMethod);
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
	copyJavadoc(originalFieldNode, newMethod);
	^^^^^^^^^^^
The method copyJavadoc(JavacNode, JCTree, JavacHandlerUtil.CopyJavadoc) in the type JavacHandlerUtil is not applicable for the arguments (JavacNode, JCTree.JCMethodDecl)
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
	copyJavadoc(originalFieldNode, newMethod);
	^^^^^^^^^^^
The method copyJavadoc(JavacNode, JCTree, JavacHandlerUtil.CopyJavadoc) in the type JavacHandlerUtil is not applicable for the arguments (JavacNode, JCTree.JCMethodDecl)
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
      "search": "\tJCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);\n\tinjectMethod(job.builderType, newMethod);",
      "replace": "\tJCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);\n\tcopyJavadoc(originalFieldNode, newMethod, JavacHandlerUtil.CopyJavadoc.FROM_FIELD);\n\tinjectMethod(job.builderType, newMethod);"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 8: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 1ebbccc..4f02faf 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -965,8 +965,9 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(originalFieldNode);
 		returnType = addCheckerFrameworkReturnsReceiver(returnType, maker, job.builderType, job.checkerFramework);
 
-		JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);
-		injectMethod(job.builderType, newMethod);
+	JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);
+	copyJavadoc(originalFieldNode, newMethod, JavacHandlerUtil.CopyJavadoc.FROM_FIELD);
+	injectMethod(job.builderType, newMethod);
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
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 969)
	copyJavadoc(originalFieldNode, newMethod, JavacHandlerUtil.CopyJavadoc.FROM_FIELD);
	                                                                       ^^^^^^^^^^
FROM_FIELD cannot be resolved or is not a field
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
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 969)
	copyJavadoc(originalFieldNode, newMethod, JavacHandlerUtil.CopyJavadoc.FROM_FIELD);
	                                                                       ^^^^^^^^^^
FROM_FIELD cannot be resolved or is not a field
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
      "search": "\tJCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);\n\tinjectMethod(job.builderType, newMethod);",
      "replace": "\tJCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);\n\tcopyJavadoc(originalFieldNode, newMethod, JavacHandlerUtil.CopyJavadoc.FROM_FIELD_JAVADOC);\n\tinjectMethod(job.builderType, newMethod);"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 9: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 1ebbccc..85e829d 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -965,8 +965,9 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(originalFieldNode);
 		returnType = addCheckerFrameworkReturnsReceiver(returnType, maker, job.builderType, job.checkerFramework);
 
-		JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);
-		injectMethod(job.builderType, newMethod);
+	JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);
+	copyJavadoc(originalFieldNode, newMethod, JavacHandlerUtil.CopyJavadoc.FROM_FIELD_JAVADOC);
+	injectMethod(job.builderType, newMethod);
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
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 969)
	copyJavadoc(originalFieldNode, newMethod, JavacHandlerUtil.CopyJavadoc.FROM_FIELD_JAVADOC);
	                                                                       ^^^^^^^^^^^^^^^^^^
FROM_FIELD_JAVADOC cannot be resolved or is not a field
----------
```
</details>

## Stage-3 Verification Attempts
| Verification Attempt | Feedback Mode | Applied | F2P | P2P | Resolved | Eval Latency |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `none (zero-oracle)` | ❌ No | 0/0 | 0/0 | ❌ No | 39.53s |
| 2 | `sanitized` | ❌ No | 0/0 | 0/0 | ❌ No | 39.46s |
| 3 | `sanitized` | ❌ No | 0/0 | 0/0 | ❌ No | 38.91s |

### Verification Attempt 1 (Failed)
- **Failure Reason:** Patch failed to apply cleanly
<details>
<summary><b>Verification Attempt 1: Evaluated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 1ebbccc..a0874ba 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -966,6 +966,7 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		returnType = addCheckerFrameworkReturnsReceiver(returnType, maker, job.builderType, job.checkerFramework);
 
 		JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);
+			copyJavadoc(originalFieldNode, newMethod);
 		injectMethod(job.builderType, newMethod);
 	}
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
  1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 969)
```
</details>

<details>
<summary><b>Verification Attempt 2: Evaluated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 1ebbccc..18a14e3 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -966,6 +966,7 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		returnType = addCheckerFrameworkReturnsReceiver(returnType, maker, job.builderType, job.checkerFramework);
 
 		JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);
+		copyJavadoc(originalFieldNode, newMethod);
 		injectMethod(job.builderType, newMethod);
 	}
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
  1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 969)
```
</details>

<details>
<summary><b>Verification Attempt 3: Evaluated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 1ebbccc..85e829d 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -965,8 +965,9 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		List<JCAnnotation> methodAnns = JavacHandlerUtil.findCopyableToSetterAnnotations(originalFieldNode);
 		returnType = addCheckerFrameworkReturnsReceiver(returnType, maker, job.builderType, job.checkerFramework);
 
-		JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);
-		injectMethod(job.builderType, newMethod);
+	JCMethodDecl newMethod = HandleSetter.createSetter(Flags.PUBLIC, deprecate, fieldNode, maker, setterName, paramName, nameOfSetFlag, returnType, returnStatement, job.sourceNode, methodAnns, annosOnParam);
+	copyJavadoc(originalFieldNode, newMethod, JavacHandlerUtil.CopyJavadoc.FROM_FIELD_JAVADOC);
+	injectMethod(job.builderType, newMethod);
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
When the static bytecode facts list subclasses/implementations or matching invocation/allocation sites in OTHER declaring outer files/containers (`Declaring outer files/classes:`, `Containers summary:`, or `Container sites overview:`, including inner/anonymous helpers annotated `(via ...)`), you MUST inspect ALL relevant companion containers using `read_source_file` before concluding. Also inspect companion production files returned by your own `search_source_code` calls when searching for a shared helper/method invoked by the faulty code. Do NOT stop after finding a defect in the first file when companion containers share the same callee/API pattern; conversely, exclude unrelated files once verified.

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
Target: lombok.javac.handlers.HandleSuperBuilder

Superclasses:
 - lombok.javac.JavacAnnotationHandler
 - java.lang.Object

Subclasses:
 (None)

Implemented Interfaces:

=== CLASS HIERARCHY FACT ===
Target: lombok.eclipse.handlers.HandleSuperBuilder

Superclasses:
 - lombok.eclipse.EclipseAnnotationHandler
 - java.lang.Object

Subclasses:
 (None)

Implemented Interfaces:

=== CLASS HIERARCHY FACT ===
Target: lombok.javac.handlers.HandleBuilder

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
