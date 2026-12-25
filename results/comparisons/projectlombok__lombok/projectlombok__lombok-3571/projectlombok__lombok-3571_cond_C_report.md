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
- **Gold Files (4):** `src/core/lombok/eclipse/EclipseNode.java, src/core/lombok/javac/JavacNode.java, src/core/lombok/javac/handlers/JavacHandlerUtil.java, src/core/lombok/eclipse/handlers/EclipseHandlerUtil.java`
- **Predicted Files (2):** `src/core/lombok/javac/handlers/HandleBuilder.java, src/core/lombok/eclipse/handlers/HandleBuilder.java`
- **Matched Files (0):** `None`
- **Missed Files (4):** `src/core/lombok/javac/JavacNode.java, src/core/lombok/javac/handlers/JavacHandlerUtil.java, src/core/lombok/eclipse/EclipseNode.java, src/core/lombok/eclipse/handlers/EclipseHandlerUtil.java`
- **Spurious Files (1):** `src/core/lombok/eclipse/handlers/HandleBuilder.java`

## RQ2: Efficiency & Cost
| Metric | Value |
| :--- | :--- |
| Tool Calls Count | 24 (22 Source, 2 SootUp MCP) |
| Prompt Tokens | 319402 |
| Completion Tokens | 3082 |
| Total Tokens | 322484 |
| Execution Latency | 92.48s |

## RQ1b: Downstream Patch Synthesis & SWE-bench Verification
| Metric | Value |
| :--- | :--- |
| Patch Generated | ✅ Yes (3 attempt(s)) |
| Container Compile / Style Check | ✅ Passed |
| Baseline Smoke Test | ✅ Passed |
| Verification Attempts | 3 (feedback: `sanitized`) |
| Initial SWE-bench Resolved (Pass@1) | ❌ No (0/2 F2P) |
| Patch Applied cleanly | ✅ Yes |
| FAIL_TO_PASS | 0/2 |
| PASS_TO_PASS | 1/2 |
| SWE-bench Resolved | ❌ No |
| Resolution Notes | Failed 2/2 FAIL_TO_PASS test(s) |
| Repair Tokens | 30787 |
| Repair Latency | 104.37s |
| Verification Latency | 238.54s |

## Step-by-Step Tool Execution Trace
| Step | Tool Type | Tool Name | Arguments | Output Preview |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Source Tool | `search_source_code` | `{"query": "@Builder", "path": "", "file_pattern": "*.java", "max_results": 20}` | === Search Results for '@Builder' (20 matches) === src/core/lombok/Builder.java:32: * that contai... |
| 2 | Source Tool | `search_source_code` | `{"query": "record", "path": "src", "file_pattern": "*.java", "max_results": 20}` | === Search Results for 'record' (20 matches) === src/eclipseAgent/lombok/eclipse/agent/PatchValEc... |
| 3 | Source Tool | `search_source_code` | `{"query": "BuilderProcessor", "path": "src", "file_pattern": "*.java", "max_r...` | No matches found for query 'BuilderProcessor' under 'src' across *.java files in src. |
| 4 | Source Tool | `search_source_code` | `{"query": "class Builder", "path": "src", "file_pattern": "*.java", "max_resu...` | === Search Results for 'class Builder' (4 matches) === src/core/lombok/javac/handlers/HandleBuild... |
| 5 | Source Tool | `read_source_file` | `{"path": "src/core/lombok/javac/handlers/HandleBuilder.java", "line_start": 1...` | BLOCKED: 'read_source_file' is disabled on this turn because you have not called a cross-file Soo... |
| 6 | SootUp MCP | `sootup_hierarchy` | `{"target_class": "HandleBuilder", "target_method": null}` | === CLASS HIERARCHY FACT === Target: lombok.javac.handlers.HandleBuilder [Note: Simple class name... |
| 7 | Source Tool | `read_source_file` | `{"path": "src/core/lombok/javac/handlers/HandleBuilder.java", "line_start": 1...` | Error: file_path parameter is required. |
| 8 | Source Tool | `list_directory` | `{"path": "", "max_depth": 2}` | === Directory Listing: / (max depth: 2) === [DIR]  buildScripts/   [DIR]  buildScripts/ivy-repo/ ... |
| 9 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleBuilder.java", "start_lin...` | === File: src/core/lombok/javac/handlers/HandleBuilder.java (Lines 1-250 of 1023) ===    1 \| /* ... |
| 10 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleBuilder.java", "start_lin...` | === File: src/core/lombok/javac/handlers/HandleBuilder.java (Lines 250-350 of 1023) ===  250 \| 	... |
| 11 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleBuilder.java", "start_lin...` | === File: src/core/lombok/javac/handlers/HandleBuilder.java (Lines 350-460 of 1023) ===  350 \| 	... |
| 12 | Source Tool | `search_source_code` | `{"query": "makeBuilderClass", "path": "src/core/lombok/javac/handlers/HandleB...` | === Search Results for 'makeBuilderClass' (2 matches) === src/core/lombok/javac/handlers/HandleBu... |
| 13 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleBuilder.java", "start_lin...` | === File: src/core/lombok/javac/handlers/HandleBuilder.java (Lines 920-1000 of 1023) ===  920 \| ... |
| 14 | Source Tool | `search_source_code` | `{"query": "makeBuilderClass", "path": "src/core/lombok/eclipse/handlers/Handl...` | === Search Results for 'makeBuilderClass' (2 matches) === src/core/lombok/eclipse/handlers/Handle... |
| 15 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/eclipse/handlers/HandleBuilder.java", "start_l...` | === File: src/core/lombok/eclipse/handlers/HandleBuilder.java (Lines 1040-1080 of 1145) === 1040 ... |
| 16 | Source Tool | `search_source_code` | `{"query": "copyTypeParams()", "path": "src/core/lombok/javac/handlers/HandleB...` | === Search Results for 'copyTypeParams()' (3 matches) === src/core/lombok/javac/handlers/HandleBu... |
| 17 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleBuilder.java", "start_lin...` | Already read lines 150-180 of 'src/core/lombok/javac/handlers/HandleBuilder.java' earlier in this... |
| 18 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleBuilder.java", "start_lin...` | Already read lines 160-190 of 'src/core/lombok/javac/handlers/HandleBuilder.java' earlier in this... |
| 19 | Source Tool | `search_source_code` | `{"query": "copyTypeParams()", "path": "src/core/lombok/javac/handlers/HandleB...` | === Search Results for 'copyTypeParams()' (3 matches) === src/core/lombok/javac/handlers/HandleBu... |
| 20 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleBuilder.java", "start_lin...` | Already read lines 160-170 of 'src/core/lombok/javac/handlers/HandleBuilder.java' earlier in this... |
| 21 | Source Tool | `search_source_code` | `{"query": "copyTypeParams", "path": "src/core/lombok/javac", "max_results": 20}` | === Search Results for 'copyTypeParams' (10 matches) === src/core/lombok/javac/handlers/JavacHand... |
| 22 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/JavacHandlerUtil.java", "start_...` | === File: src/core/lombok/javac/handlers/JavacHandlerUtil.java (Lines 1990-2025 of 2470) === 1990... |
| 23 | SootUp MCP | `sootup_find_invocations` | `{"target_class": "JavacHandlerUtil", "target_method": "copyTypeParams", "sign...` | === INVOCATION SITE FACT === Target Method: JavacHandlerUtil.copyTypeParams Total Matches: 6 acro... |
| 24 | Source Tool | `search_source_code` | `{"query": "copyTypeParams", "path": "src/core/lombok/eclipse/handlers/HandleB...` | === Search Results for 'copyTypeParams' (5 matches) === src/core/lombok/eclipse/handlers/HandleBu... |

## LLM Model Final Diagnosis
```json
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
    "lombok.javac.handlers.HandleBuilder.makeBuilderClass",
    "lombok.eclipse.handlers.HandleBuilder.makeBuilderClass"
  ],
  "localized_lines": {
    "src/core/lombok/javac/handlers/HandleBuilder.java": [952],
    "src/core/lombok/eclipse/handlers/HandleBuilder.java": [1069]
  },
  "root_cause_explanation": "When @Builder is applied to a static nested record inside a generic outer class, Lombok creates the builder as a static inner class (job.isStatic = true). However, the builder class is generated with `job.copyTypeParams()` (Javac line 952, Eclipse line 1069), which copies the type parameters of the enclosing generic class into the builder class definition. Because a static class cannot reference the outer class's type variables, the generated builder class ends up with illegal references to the outer class's type parameters, causing the compilation error \"non-static type variable T cannot be referenced from a static context\". The fix is to avoid copying the enclosing class's type parameters when the builder is static (or when the annotated element is a record, which is implicitly static)."
}
```

## Stage-2 Repair Attempts
| Attempt | Verification Round | Status | Compile Check | Tokens | Latency |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 1 | `compile_passed` | ✅ Passed | 7694 | 19.60s |
| 2 | 2 | `compile_passed` | ✅ Passed | 10093 | 41.75s |
| 3 | 3 | `compile_passed` | ✅ Passed | 13000 | 42.86s |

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
- Localized methods: ['lombok.javac.handlers.HandleBuilder.makeBuilderClass', 'lombok.eclipse.handlers.HandleBuilder.makeBuilderClass']
- Diagnosis summary: When @Builder is applied to a static nested record inside a generic outer class, Lombok creates the builder as a static inner class (job.isStatic = true). However, the builder class is generated with `job.copyTypeParams()` (Javac line 952, Eclipse line 1069), which copies the type parameters of the enclosing generic class into the builder class definition. Because a static class cannot reference the outer class's type variables, the generated builder class ends up with illegal references to the outer class's type parameters, causing the compilation error "non-static type variable T cannot be referenced from a static context". The fix is to avoid copying the enclosing class's type parameters when the builder is static (or when the annotated element is a record, which is implicitly static).

### Source Code (strictly scoped to localized files):
### File: `src/core/lombok/javac/handlers/HandleBuilder.java` (localized lines: [952])
Localized line anchors:
- Line 952: `JCClassDecl builder = maker.ClassDef(mods, job.getBuilderClassName(), job.copyTypeParams(), null, List.<JCExpression>nil(), List.<JCTree>nil());` [in `public JavacNode makeBuilderClass(BuilderJob job) {`]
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

// --- Lines 842-1023 ---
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

### File: `src/core/lombok/eclipse/handlers/HandleBuilder.java` (localized lines: [1069])
Localized line anchors:
- Line 1069: `builder.typeParameters = job.copyTypeParams();` [in `public void makeBuilderClass(BuilderJob job) {`]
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

// --- Lines 959-1145 ---
		if (job.isStatic) {
			invoke.type = job.createBuilderTypeReferenceForceStatic();
			out.statements = new Statement[] {new ReturnStatement(invoke, pS, pE)};
		} else {
			// return this.new Builder();
			QualifiedAllocationExpression qualifiedInvoke = new QualifiedAllocationExpression();
			qualifiedInvoke.enclosingInstance = new ThisReference(pS, pE);
			if (job.typeParams == null || job.typeParams.length == 0) {
				qualifiedInvoke.type = new SingleTypeReference(job.builderClassNameArr, p);
			} else {
				qualifiedInvoke.type = namePlusTypeParamsToTypeReference(null, job.builderClassNameArr, false, job.typeParams, p);
			}
			
			out.statements = new Statement[] {new ReturnStatement(qualifiedInvoke, pS, pE)};
		}
		if (job.checkerFramework.generateSideEffectFree()) {
			out.annotations = new Annotation[] {generateNamedAnnotation(job.source, CheckerFrameworkVersion.NAME__SIDE_EFFECT_FREE)};
		}
		createRelevantNonNullAnnotation(job.builderType, out);
		out.traverse(new SetGeneratedByVisitor(job.source), ((TypeDeclaration) job.builderType.get()).scope);
		return out;
	}
	
	public void generateBuilderFields(BuilderJob job) {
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
	
	public void makePrefixedSetterMethodsForBuilder(BuilderJob job, BuilderFieldData bfd, String prefix) {
		boolean deprecate = isFieldDeprecated(bfd.originalFieldNode);
		if (bfd.singularData == null || bfd.singularData.getSingularizer() == null) {
			makePrefixedSetterMethodForBuilder(job, bfd, deprecate, prefix);
		} else {
			bfd.singularData.getSingularizer().generateMethods(job, bfd.singularData, deprecate);
		}
	}
	
	private void makePrefixedSetterMethodForBuilder(BuilderJob job, BuilderFieldData bfd, boolean deprecate, String prefix) {
		TypeDeclaration td = (TypeDeclaration) job.builderType.get();
		EclipseNode fieldNode = bfd.createdFields.get(0);
		AbstractMethodDeclaration[] existing = td.methods;
		if (existing == null) existing = EMPTY_METHODS;
		int len = existing.length;
		String setterPrefix = prefix.isEmpty() ? "set" : prefix;
		String setterName;
		if (job.oldFluent) {
			setterName = prefix.isEmpty() ? new String(bfd.name) : HandlerUtil.buildAccessorName(job.sourceNode, setterPrefix, new String(bfd.name));
		} else {
			setterName = HandlerUtil.buildAccessorName(job.sourceNode, setterPrefix, new String(bfd.name));
		}
		
		for (int i = 0; i < len; i++) {
			if (!(existing[i] instanceof MethodDeclaration)) continue;
			char[] existingName = existing[i].selector;
			if (Arrays.equals(setterName.toCharArray(), existingName) && !isTolerate(fieldNode, existing[i])) return;
		}
		
		List<Annotation> methodAnnsList = Collections.<Annotation>emptyList();
		Annotation[] methodAnns = EclipseHandlerUtil.findCopyableToSetterAnnotations(bfd.originalFieldNode);
		if (methodAnns != null && methodAnns.length > 0) methodAnnsList = Arrays.asList(methodAnns);
		ASTNode source = job.sourceNode.get();
		MethodDeclaration setter = HandleSetter.createSetter(td, deprecate, fieldNode, setterName, bfd.name, bfd.nameOfSetFlag, job.oldChain, toEclipseModifier(job.accessInners),
			job.sourceNode, methodAnnsList, bfd.annotations != null ? Arrays.asList(copyAnnotations(source, bfd.annotations)) : Collections.<Annotation>emptyList());
		if (job.sourceNode.up().getKind() == Kind.METHOD) {
			copyJavadocFromParam(bfd.originalFieldNode.up(), setter, td, bfd.name.toString());
		} else {
			copyJavadoc(bfd.originalFieldNode, setter, td, CopyJavadoc.SETTER, true);
		}
		injectMethod(job.builderType, setter);
	}
	
	public void makeBuilderClass(BuilderJob job) {
		TypeDeclaration parent = (TypeDeclaration) job.parentType.get();
		TypeDeclaration builder = new TypeDeclaration(parent.compilationResult);
		builder.bits |= Eclipse.ECLIPSE_DO_NOT_TOUCH_FLAG;
		builder.modifiers |= toEclipseModifier(job.accessOuters);
		if (job.isStatic) builder.modifiers |= ClassFileConstants.AccStatic;
		builder.typeParameters = job.copyTypeParams();
		builder.name = job.builderClassNameArr;
		builder.traverse(new SetGeneratedByVisitor(job.source), (ClassScope) null);
		job.builderType = injectType(job.parentType, builder);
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
	 * @param setterPrefix Explicitly requested setter prefix.
	 */
	private SingularData getSingularData(EclipseNode node, ASTNode source, final String setterPrefix) {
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
      "search": "JCClassDecl builder = maker.ClassDef(mods, job.getBuilderClassName(), job.copyTypeParams(), null, List.<JCExpression>nil(), List.<JCTree>nil());",
      "replace": "JCClassDecl builder = maker.ClassDef(mods, job.getBuilderClassName(), job.isStatic ? List.<JCTree.JCTypeParameter>nil() : job.copyTypeParams(), null, List.<JCExpression>nil(), List.<JCTree>nil());"
    },
    {
      "file": "src/core/lombok/eclipse/handlers/HandleBuilder.java",
      "search": "builder.typeParameters = job.copyTypeParams();",
      "replace": "builder.typeParameters = job.isStatic ? null : job.copyTypeParams();"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 1: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/eclipse/handlers/HandleBuilder.java b/src/core/lombok/eclipse/handlers/HandleBuilder.java
index 0a6b344..3b0e038 100644
--- a/src/core/lombok/eclipse/handlers/HandleBuilder.java
+++ b/src/core/lombok/eclipse/handlers/HandleBuilder.java
@@ -1066,7 +1066,7 @@ public class HandleBuilder extends EclipseAnnotationHandler<Builder> {
 		builder.bits |= Eclipse.ECLIPSE_DO_NOT_TOUCH_FLAG;
 		builder.modifiers |= toEclipseModifier(job.accessOuters);
 		if (job.isStatic) builder.modifiers |= ClassFileConstants.AccStatic;
-		builder.typeParameters = job.copyTypeParams();
+		builder.typeParameters = job.isStatic ? null : job.copyTypeParams();
 		builder.name = job.builderClassNameArr;
 		builder.traverse(new SetGeneratedByVisitor(job.source), (ClassScope) null);
 		job.builderType = injectType(job.parentType, builder);
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index d814c05..644eec1 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -949,7 +949,7 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 		int modifiers = toJavacModifier(job.accessOuters);
 		if (job.isStatic) modifiers |= Flags.STATIC;
 		JCModifiers mods = maker.Modifiers(modifiers);
-		JCClassDecl builder = maker.ClassDef(mods, job.getBuilderClassName(), job.copyTypeParams(), null, List.<JCExpression>nil(), List.<JCTree>nil());
+		JCClassDecl builder = maker.ClassDef(mods, job.getBuilderClassName(), job.isStatic ? List.<JCTree.JCTypeParameter>nil() : job.copyTypeParams(), null, List.<JCExpression>nil(), List.<JCTree>nil());
 		recursiveSetGeneratedBy(builder, job.sourceNode);
 		return injectType(job.parentType, builder);
 	}
```
</details>

### Repair Attempt 2 (`compile_passed`)
<details>
<summary><b>Attempt 2: User Prompt</b></summary>

```text
Your previous patch failed Stage-3 SWE-bench verification tests.
Previous patch that was evaluated:
```diff
diff --git a/src/core/lombok/eclipse/handlers/HandleBuilder.java b/src/core/lombok/eclipse/handlers/HandleBuilder.java
index 0a6b344..3b0e038 100644
--- a/src/core/lombok/eclipse/handlers/HandleBuilder.java
+++ b/src/core/lombok/eclipse/handlers/HandleBuilder.java
@@ -1066,7 +1066,7 @@ public class HandleBuilder extends EclipseAnnotationHandler<Builder> {
 		builder.bits |= Eclipse.ECLIPSE_DO_NOT_TOUCH_FLAG;
 		builder.modifiers |= toEclipseModifier(job.accessOuters);
 		if (job.isStatic) builder.modifiers |= ClassFileConstants.AccStatic;
-		builder.typeParameters = job.copyTypeParams();
+		builder.typeParameters = job.isStatic ? null : job.copyTypeParams();
 		builder.name = job.builderClassNameArr;
 		builder.traverse(new SetGeneratedByVisitor(job.source), (ClassScope) null);
 		job.builderType = injectType(job.parentType, builder);
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index d814c05..644eec1 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -949,7 +949,7 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 		int modifiers = toJavacModifier(job.accessOuters);
 		if (job.isStatic) modifiers |= Flags.STATIC;
 		JCModifiers mods = maker.Modifiers(modifiers);
-		JCClassDecl builder = maker.ClassDef(mods, job.getBuilderClassName(), job.copyTypeParams(), null, List.<JCExpression>nil(), List.<JCTree>nil());
+		JCClassDecl builder = maker.ClassDef(mods, job.getBuilderClassName(), job.isStatic ? List.<JCTree.JCTypeParameter>nil() : job.copyTypeParams(), null, List.<JCExpression>nil(), List.<JCTree>nil());
 		recursiveSetGeneratedBy(builder, job.sourceNode);
 		return injectType(job.parentType, builder);
 	}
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
<summary><b>Attempt 2: Raw LLM Response</b></summary>

```text
{
  "edits": [
    {
      "file": "src/core/lombok/javac/handlers/HandleBuilder.java",
      "search": "JCClassDecl builder = maker.ClassDef(mods, job.getBuilderClassName(), job.copyTypeParams(), null, List.<JCExpression>nil(), List.<JCTree>nil());",
      "replace": "JCClassDecl builder = maker.ClassDef(mods, job.getBuilderClassName(), (job.isStatic && job.parentType != null && ((JCClassDecl) job.parentType.get()).typarams != null && ((JCClassDecl) job.parentType.get()).typarams.nonEmpty()) ? List.<JCTree.JCTypeParameter>nil() : job.copyTypeParams(), null, List.<JCExpression>nil(), List.<JCTree>nil());"
    },
    {
      "file": "src/core/lombok/eclipse/handlers/HandleBuilder.java",
      "search": "builder.typeParameters = job.copyTypeParams();",
      "replace": "builder.typeParameters = (job.isStatic && job.parentType != null && ((TypeDeclaration) job.parentType.get()).typeParameters != null && ((TypeDeclaration) job.parentType.get()).typeParameters.length > 0) ? null : job.copyTypeParams();"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 2: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/eclipse/handlers/HandleBuilder.java b/src/core/lombok/eclipse/handlers/HandleBuilder.java
index 0a6b344..3cc12c1 100644
--- a/src/core/lombok/eclipse/handlers/HandleBuilder.java
+++ b/src/core/lombok/eclipse/handlers/HandleBuilder.java
@@ -1066,7 +1066,7 @@ public class HandleBuilder extends EclipseAnnotationHandler<Builder> {
 		builder.bits |= Eclipse.ECLIPSE_DO_NOT_TOUCH_FLAG;
 		builder.modifiers |= toEclipseModifier(job.accessOuters);
 		if (job.isStatic) builder.modifiers |= ClassFileConstants.AccStatic;
-		builder.typeParameters = job.copyTypeParams();
+		builder.typeParameters = (job.isStatic && job.parentType != null && ((TypeDeclaration) job.parentType.get()).typeParameters != null && ((TypeDeclaration) job.parentType.get()).typeParameters.length > 0) ? null : job.copyTypeParams();
 		builder.name = job.builderClassNameArr;
 		builder.traverse(new SetGeneratedByVisitor(job.source), (ClassScope) null);
 		job.builderType = injectType(job.parentType, builder);
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index d814c05..d201c23 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -949,7 +949,7 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 		int modifiers = toJavacModifier(job.accessOuters);
 		if (job.isStatic) modifiers |= Flags.STATIC;
 		JCModifiers mods = maker.Modifiers(modifiers);
-		JCClassDecl builder = maker.ClassDef(mods, job.getBuilderClassName(), job.copyTypeParams(), null, List.<JCExpression>nil(), List.<JCTree>nil());
+		JCClassDecl builder = maker.ClassDef(mods, job.getBuilderClassName(), (job.isStatic && job.parentType != null && ((JCClassDecl) job.parentType.get()).typarams != null && ((JCClassDecl) job.parentType.get()).typarams.nonEmpty()) ? List.<JCTree.JCTypeParameter>nil() : job.copyTypeParams(), null, List.<JCExpression>nil(), List.<JCTree>nil());
 		recursiveSetGeneratedBy(builder, job.sourceNode);
 		return injectType(job.parentType, builder);
 	}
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
index 0a6b344..3cc12c1 100644
--- a/src/core/lombok/eclipse/handlers/HandleBuilder.java
+++ b/src/core/lombok/eclipse/handlers/HandleBuilder.java
@@ -1066,7 +1066,7 @@ public class HandleBuilder extends EclipseAnnotationHandler<Builder> {
 		builder.bits |= Eclipse.ECLIPSE_DO_NOT_TOUCH_FLAG;
 		builder.modifiers |= toEclipseModifier(job.accessOuters);
 		if (job.isStatic) builder.modifiers |= ClassFileConstants.AccStatic;
-		builder.typeParameters = job.copyTypeParams();
+		builder.typeParameters = (job.isStatic && job.parentType != null && ((TypeDeclaration) job.parentType.get()).typeParameters != null && ((TypeDeclaration) job.parentType.get()).typeParameters.length > 0) ? null : job.copyTypeParams();
 		builder.name = job.builderClassNameArr;
 		builder.traverse(new SetGeneratedByVisitor(job.source), (ClassScope) null);
 		job.builderType = injectType(job.parentType, builder);
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index d814c05..d201c23 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -949,7 +949,7 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 		int modifiers = toJavacModifier(job.accessOuters);
 		if (job.isStatic) modifiers |= Flags.STATIC;
 		JCModifiers mods = maker.Modifiers(modifiers);
-		JCClassDecl builder = maker.ClassDef(mods, job.getBuilderClassName(), job.copyTypeParams(), null, List.<JCExpression>nil(), List.<JCTree>nil());
+		JCClassDecl builder = maker.ClassDef(mods, job.getBuilderClassName(), (job.isStatic && job.parentType != null && ((JCClassDecl) job.parentType.get()).typarams != null && ((JCClassDecl) job.parentType.get()).typarams.nonEmpty()) ? List.<JCTree.JCTypeParameter>nil() : job.copyTypeParams(), null, List.<JCExpression>nil(), List.<JCTree>nil());
 		recursiveSetGeneratedBy(builder, job.sourceNode);
 		return injectType(job.parentType, builder);
 	}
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
      "search": "JCClassDecl builder = maker.ClassDef(mods, job.getBuilderClassName(), job.copyTypeParams(), null, List.<JCExpression>nil(), List.<JCTree>nil());",
      "replace": "JCClassDecl builder = maker.ClassDef(mods, job.getBuilderClassName(), job.isStatic ? List.<JCTree.JCTypeParameter>nil() : job.copyTypeParams(), null, List.<JCExpression>nil(), List.<JCTree>nil());"
    },
    {
      "file": "src/core/lombok/eclipse/handlers/HandleBuilder.java",
      "search": "builder.typeParameters = job.copyTypeParams();",
      "replace": "builder.typeParameters = job.isStatic ? new org.eclipse.jdt.internal.compiler.ast.TypeParameter[0] : job.copyTypeParams();"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 3: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/eclipse/handlers/HandleBuilder.java b/src/core/lombok/eclipse/handlers/HandleBuilder.java
index 0a6b344..8a47a2b 100644
--- a/src/core/lombok/eclipse/handlers/HandleBuilder.java
+++ b/src/core/lombok/eclipse/handlers/HandleBuilder.java
@@ -1066,7 +1066,7 @@ public class HandleBuilder extends EclipseAnnotationHandler<Builder> {
 		builder.bits |= Eclipse.ECLIPSE_DO_NOT_TOUCH_FLAG;
 		builder.modifiers |= toEclipseModifier(job.accessOuters);
 		if (job.isStatic) builder.modifiers |= ClassFileConstants.AccStatic;
-		builder.typeParameters = job.copyTypeParams();
+		builder.typeParameters = job.isStatic ? new org.eclipse.jdt.internal.compiler.ast.TypeParameter[0] : job.copyTypeParams();
 		builder.name = job.builderClassNameArr;
 		builder.traverse(new SetGeneratedByVisitor(job.source), (ClassScope) null);
 		job.builderType = injectType(job.parentType, builder);
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index d814c05..644eec1 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -949,7 +949,7 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 		int modifiers = toJavacModifier(job.accessOuters);
 		if (job.isStatic) modifiers |= Flags.STATIC;
 		JCModifiers mods = maker.Modifiers(modifiers);
-		JCClassDecl builder = maker.ClassDef(mods, job.getBuilderClassName(), job.copyTypeParams(), null, List.<JCExpression>nil(), List.<JCTree>nil());
+		JCClassDecl builder = maker.ClassDef(mods, job.getBuilderClassName(), job.isStatic ? List.<JCTree.JCTypeParameter>nil() : job.copyTypeParams(), null, List.<JCExpression>nil(), List.<JCTree>nil());
 		recursiveSetGeneratedBy(builder, job.sourceNode);
 		return injectType(job.parentType, builder);
 	}
```
</details>

## Stage-3 Verification Attempts
| Verification Attempt | Feedback Mode | Applied | F2P | P2P | Resolved | Eval Latency |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `none (zero-oracle)` | ✅ Yes | 0/2 | 1/2 | ❌ No | 82.56s |
| 2 | `sanitized` | ✅ Yes | 0/2 | 1/2 | ❌ No | 78.58s |
| 3 | `sanitized` | ✅ Yes | 0/2 | 1/2 | ❌ No | 77.40s |

### Verification Attempt 1 (Failed)
- **Failure Reason:** Failed 2/2 FAIL_TO_PASS test(s)
<details>
<summary><b>Verification Attempt 1: Evaluated Patch</b></summary>

```diff
diff --git a/src/core/lombok/eclipse/handlers/HandleBuilder.java b/src/core/lombok/eclipse/handlers/HandleBuilder.java
index 0a6b344..3b0e038 100644
--- a/src/core/lombok/eclipse/handlers/HandleBuilder.java
+++ b/src/core/lombok/eclipse/handlers/HandleBuilder.java
@@ -1066,7 +1066,7 @@ public class HandleBuilder extends EclipseAnnotationHandler<Builder> {
 		builder.bits |= Eclipse.ECLIPSE_DO_NOT_TOUCH_FLAG;
 		builder.modifiers |= toEclipseModifier(job.accessOuters);
 		if (job.isStatic) builder.modifiers |= ClassFileConstants.AccStatic;
-		builder.typeParameters = job.copyTypeParams();
+		builder.typeParameters = job.isStatic ? null : job.copyTypeParams();
 		builder.name = job.builderClassNameArr;
 		builder.traverse(new SetGeneratedByVisitor(job.source), (ClassScope) null);
 		job.builderType = injectType(job.parentType, builder);
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index d814c05..644eec1 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -949,7 +949,7 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 		int modifiers = toJavacModifier(job.accessOuters);
 		if (job.isStatic) modifiers |= Flags.STATIC;
 		JCModifiers mods = maker.Modifiers(modifiers);
-		JCClassDecl builder = maker.ClassDef(mods, job.getBuilderClassName(), job.copyTypeParams(), null, List.<JCExpression>nil(), List.<JCTree>nil());
+		JCClassDecl builder = maker.ClassDef(mods, job.getBuilderClassName(), job.isStatic ? List.<JCTree.JCTypeParameter>nil() : job.copyTypeParams(), null, List.<JCExpression>nil(), List.<JCTree>nil());
 		recursiveSetGeneratedBy(builder, job.sourceNode);
 		return injectType(job.parentType, builder);
 	}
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
index 0a6b344..3cc12c1 100644
--- a/src/core/lombok/eclipse/handlers/HandleBuilder.java
+++ b/src/core/lombok/eclipse/handlers/HandleBuilder.java
@@ -1066,7 +1066,7 @@ public class HandleBuilder extends EclipseAnnotationHandler<Builder> {
 		builder.bits |= Eclipse.ECLIPSE_DO_NOT_TOUCH_FLAG;
 		builder.modifiers |= toEclipseModifier(job.accessOuters);
 		if (job.isStatic) builder.modifiers |= ClassFileConstants.AccStatic;
-		builder.typeParameters = job.copyTypeParams();
+		builder.typeParameters = (job.isStatic && job.parentType != null && ((TypeDeclaration) job.parentType.get()).typeParameters != null && ((TypeDeclaration) job.parentType.get()).typeParameters.length > 0) ? null : job.copyTypeParams();
 		builder.name = job.builderClassNameArr;
 		builder.traverse(new SetGeneratedByVisitor(job.source), (ClassScope) null);
 		job.builderType = injectType(job.parentType, builder);
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index d814c05..d201c23 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -949,7 +949,7 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 		int modifiers = toJavacModifier(job.accessOuters);
 		if (job.isStatic) modifiers |= Flags.STATIC;
 		JCModifiers mods = maker.Modifiers(modifiers);
-		JCClassDecl builder = maker.ClassDef(mods, job.getBuilderClassName(), job.copyTypeParams(), null, List.<JCExpression>nil(), List.<JCTree>nil());
+		JCClassDecl builder = maker.ClassDef(mods, job.getBuilderClassName(), (job.isStatic && job.parentType != null && ((JCClassDecl) job.parentType.get()).typarams != null && ((JCClassDecl) job.parentType.get()).typarams.nonEmpty()) ? List.<JCTree.JCTypeParameter>nil() : job.copyTypeParams(), null, List.<JCExpression>nil(), List.<JCTree>nil());
 		recursiveSetGeneratedBy(builder, job.sourceNode);
 		return injectType(job.parentType, builder);
 	}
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
index 0a6b344..8a47a2b 100644
--- a/src/core/lombok/eclipse/handlers/HandleBuilder.java
+++ b/src/core/lombok/eclipse/handlers/HandleBuilder.java
@@ -1066,7 +1066,7 @@ public class HandleBuilder extends EclipseAnnotationHandler<Builder> {
 		builder.bits |= Eclipse.ECLIPSE_DO_NOT_TOUCH_FLAG;
 		builder.modifiers |= toEclipseModifier(job.accessOuters);
 		if (job.isStatic) builder.modifiers |= ClassFileConstants.AccStatic;
-		builder.typeParameters = job.copyTypeParams();
+		builder.typeParameters = job.isStatic ? new org.eclipse.jdt.internal.compiler.ast.TypeParameter[0] : job.copyTypeParams();
 		builder.name = job.builderClassNameArr;
 		builder.traverse(new SetGeneratedByVisitor(job.source), (ClassScope) null);
 		job.builderType = injectType(job.parentType, builder);
diff --git a/src/core/lombok/javac/handlers/HandleBuilder.java b/src/core/lombok/javac/handlers/HandleBuilder.java
index d814c05..644eec1 100644
--- a/src/core/lombok/javac/handlers/HandleBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleBuilder.java
@@ -949,7 +949,7 @@ public class HandleBuilder extends JavacAnnotationHandler<Builder> {
 		int modifiers = toJavacModifier(job.accessOuters);
 		if (job.isStatic) modifiers |= Flags.STATIC;
 		JCModifiers mods = maker.Modifiers(modifiers);
-		JCClassDecl builder = maker.ClassDef(mods, job.getBuilderClassName(), job.copyTypeParams(), null, List.<JCExpression>nil(), List.<JCTree>nil());
+		JCClassDecl builder = maker.ClassDef(mods, job.getBuilderClassName(), job.isStatic ? List.<JCTree.JCTypeParameter>nil() : job.copyTypeParams(), null, List.<JCExpression>nil(), List.<JCTree>nil());
 		recursiveSetGeneratedBy(builder, job.sourceNode);
 		return injectType(job.parentType, builder);
 	}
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
