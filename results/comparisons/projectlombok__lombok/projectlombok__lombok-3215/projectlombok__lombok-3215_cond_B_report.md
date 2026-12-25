# Fault Localization Report: `projectlombok__lombok-3215`

**Condition:** B  
**Model:** gpt-oss-120b  
**Target Commit:** `f090e50d0d5d75c121b6170927b1e776160eb37d` ([tests] testing eclipse-full works on more platforms.) [Verified Faulty Base Commit]  
**Compilation Status:** OK  
**Exact File Match:** ✅ Yes  
**All Files + Fault Region (Method or ≤25L):** ❌ No  

## RQ1: Localization Accuracy
| Metric | Value |
| :--- | :--- |
| File Recall | 100.0% |
| File Precision | 100.0% |
| File F1-Score | 100.0% |
| Method Hit | ❌ No (None) |
| Min Line Proximity | 474.0 lines |
| All Files + Fault Region (Method or ≤25L) | ❌ No |

### File Identification Details
- **Gold Files (2):** `src/core/lombok/eclipse/handlers/HandleSuperBuilder.java, src/core/lombok/javac/handlers/HandleSuperBuilder.java`
- **Predicted Files (1):** `src/core/lombok/javac/handlers/HandleSuperBuilder.java`
- **Matched Files (1):** `src/core/lombok/javac/handlers/HandleSuperBuilder.java`

## RQ2: Efficiency & Cost
| Metric | Value |
| :--- | :--- |
| Tool Calls Count | 14 (14 Source, 0 SootUp MCP) |
| Prompt Tokens | 152529 |
| Completion Tokens | 2042 |
| Total Tokens | 154571 |
| Execution Latency | 65.93s |

## RQ1b: Downstream Patch Synthesis & SWE-bench Verification
| Metric | Value |
| :--- | :--- |
| Patch Generated | ✅ Yes (8 attempt(s)) |
| Container Compile / Style Check | ✅ Passed |
| Baseline Smoke Test | ✅ Passed |
| Verification Attempts | 3 (feedback: `sanitized`) |
| Initial SWE-bench Resolved (Pass@1) | ❌ No (0/0 F2P) |
| Patch Applied cleanly | ✅ Yes |
| FAIL_TO_PASS | 0/1 |
| PASS_TO_PASS | 282/311 |
| SWE-bench Resolved | ❌ No |
| Resolution Notes | Failed 1/1 FAIL_TO_PASS test(s) |
| Repair Tokens | 75342 |
| Repair Latency | 411.66s |
| Verification Latency | 187.66s |

## Step-by-Step Tool Execution Trace
| Step | Tool Type | Tool Name | Arguments | Output Preview |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Source Tool | `find_files` | `{"file_pattern": "*HandleSuperBuilder*.java", "max_results": 20}` | === Found 3 files matching '*HandleSuperBuilder*.java' in src === - src/core/lombok/javac/handler... |
| 2 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "star...` | === File: src/core/lombok/javac/handlers/HandleSuperBuilder.java (Lines 1-200 of 1142) ===    1 \... |
| 3 | Source Tool | `search_source_code` | `{"path": "src/core/lombok/javac/handlers", "query": "new ABuilder", "max_resu...` | No matches found for query 'new ABuilder' under 'src/core/lombok/javac/handlers' across *.java fi... |
| 4 | Source Tool | `search_source_code` | `{"path": "src/core/lombok/javac/handlers", "query": "$fillValuesFrom", "max_r...` | === Search Results for '$fillValuesFrom' (11 matches) === src/core/lombok/javac/handlers/HandleSu... |
| 5 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "star...` | === File: src/core/lombok/javac/handlers/HandleSuperBuilder.java (Lines 300-380 of 1142) ===  300... |
| 6 | Source Tool | `search_source_code` | `{"path": "src/core/lombok/javac/handlers", "query": "<init>", "max_results": 20}` | === Search Results for '<init>' (15 matches) === src/core/lombok/javac/handlers/HandleUtilityClas... |
| 7 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "star...` | === File: src/core/lombok/javac/handlers/HandleSuperBuilder.java (Lines 560-640 of 1142) ===  560... |
| 8 | Source Tool | `search_source_code` | `{"path": "src/core/lombok/javac/handlers", "query": "getBuilderClassNameTempl...` | === Search Results for 'getBuilderClassNameTemplate' (5 matches) === src/core/lombok/javac/handle... |
| 9 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleBuilder.java", "start_lin...` | === File: src/core/lombok/javac/handlers/HandleBuilder.java (Lines 130-200 of 1023) ===  130 \| 	... |
| 10 | Source Tool | `search_source_code` | `{"path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "query": "...` | === Search Results for 'generateBuilderImplClass' (2 matches) === src/core/lombok/javac/handlers/... |
| 11 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "star...` | === File: src/core/lombok/javac/handlers/HandleSuperBuilder.java (Lines 470-560 of 1142) ===  470... |
| 12 | Source Tool | `search_source_code` | `{"path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "query": "...` | No matches found for query 'generateBuilderClass' under 'src/core/lombok/javac/handlers/HandleSup... |
| 13 | Source Tool | `search_source_code` | `{"path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "query": "...` | === Search Results for 'abstract builder' (12 matches) === src/core/lombok/javac/handlers/HandleS... |
| 14 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "star...` | === File: src/core/lombok/javac/handlers/HandleSuperBuilder.java (Lines 430-500 of 1142) ===  430... |

## LLM Model Final Diagnosis
```json
Thus abstract builder class generic parameters: classGenericName (C) extends annotatedClass, builderGenericName (B) extends builderClassName with type params (including C and B). The constructor param type built earlier uses job.parentType, job.getBuilderClassName(), and adds wildcards for <?, ?>. That builder class name is builderClassName (abstract builder). The param type is builderClassName with type params: typeParamsForBuilder (parent type params) plus two wildcards. This matches abstract builder generic signature expecting C and B type args. However the concrete builder implementation extends abstract builder with concrete type args: annotatedClass and builderImplClassExpression. The constructor expects abstract builder with wildcards, but the generated builderImpl class's constructor (in subclass) maybe expects builderImpl type? Actually the constructor is generated in the annotated class (parent class) expecting abstract builder param. When subclass A extends B, B has its own abstract builder and impl. A's generated constructor expects B's abstract builder with wildcards. However the builderImpl class for B is BBuilderImpl (private static final). The builder method for A returns ABuilder (abstract) type? Actually A's builder method returns ABuilder (abstract) type with generics <?, ?>. The builderImpl class for A extends B's abstract builder with concrete type args (B, ABuilderImpl). The issue arises when calling super constructor from A's builder impl? In generateBuilderBasedConstructor, callBuilderBasedSuperConstructor is true when subclass extends super and super has builder. It adds super call with builder variable. The super constructor expects a builder of type B's abstract builder with wildcards. The subclass passes its own builder variable (type ABuilderImpl) which is not a subtype of B's abstract builder with wildcards? Actually ABuilderImpl extends B's abstract builder with type args (B, ABuilderImpl). That should be assignable to B's abstract builder with wildcards (C?, B?). The wildcard capture may cause mismatch leading to undefined constructor error.

Potential bug: In generateBuilderBasedConstructor, the param type uses wildcard for both generic args, but should use type variables (classGenericName, builderGenericName) to allow proper subtyping. Using wildcards prevents matching subclass builder impl. So constructor signature mismatched.

Thus bug location: lines 565-577 where param type built with wildcards. Should use type variables instead of wildcards.

Let's capture lines. Open around 560-580 already. Lines 565-577 show. We'll cite.
Lines 565-577 are relevant.
Now produce JSON with file path src/core/lombok/javac/handlers/HandleSuperBuilder.java, class lombok.javac.handlers.HandleSuperBuilder, method generateBuilderBasedConstructor, lines [565,566,567,568,569,570,571,572,573,574,575,576,577]. Provide explanation.
{
  "localized_files": ["src/core/lombok/javac/handlers/HandleSuperBuilder.java"],
  "localized_classes": ["lombok.javac.handlers.HandleSuperBuilder"],
  "localized_methods": ["lombok.javac.handlers.HandleSuperBuilder.generateBuilderBasedConstructor"],
  "localized_lines": {
    "src/core/lombok/javac/handlers/HandleSuperBuilder.java": [565, 566, 567, 568, 569, 570, 571, 572, 573, 574, 575, 576, 577]
  },
  "root_cause_explanation": "The constructor generated for a class annotated with @SuperBuilder (method `generateBuilderBasedConstructor`) creates a single parameter of type `<BuilderClass><ParentTypeParams, ?, ?>`. The two generic arguments for the abstract builder are always instantiated as unbounded wildcards (`?`). When a subclass also uses @SuperBuilder, its concrete builder implementation extends the superclass's abstract builder with concrete type arguments (the subclass type and its own builder implementation). Because the superclass constructor expects a builder with wildcard type arguments, the subclass's concrete builder is not a valid argument, leading the Java compiler to report that the constructor `B(A.ABuilder<? , ?>)` is undefined. The fix is to generate the constructor parameter using the proper type variables (`C` and `B` – the class‑generic and builder‑generic names) instead of wildcards, so that the subclass builder implementation is a subtype of the expected parameter type."
}
```

## Stage-2 Repair Attempts
| Attempt | Verification Round | Status | Compile Check | Tokens | Latency |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 1 | `compile_failed` | ❌ Failed | 6320 | 30.02s |
| 2 | 1 | `compile_failed` | ❌ Failed | 7435 | 42.73s |
| 3 | 1 | `compile_failed` | ❌ Failed | 7686 | 43.70s |
| 4 | 2 | `compile_failed` | ❌ Failed | 9858 | 73.60s |
| 5 | 2 | `compile_failed` | ❌ Failed | 10107 | 56.90s |
| 6 | 2 | `compile_passed` | ✅ Passed | 11271 | 73.06s |
| 7 | 3 | `compile_failed` | ❌ Failed | 11121 | 46.03s |
| 8 | 3 | `compile_passed` | ✅ Passed | 11544 | 45.47s |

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




### Stage-1 Fault Localization (Condition B):
- Localized files: ['src/core/lombok/javac/handlers/HandleSuperBuilder.java']
- Localized methods: ['lombok.javac.handlers.HandleSuperBuilder.generateBuilderBasedConstructor']
- Diagnosis summary: The constructor generated for a class annotated with @SuperBuilder (method `generateBuilderBasedConstructor`) creates a single parameter of type `<BuilderClass><ParentTypeParams, ?, ?>`. The two generic arguments for the abstract builder are always instantiated as unbounded wildcards (`?`). When a subclass also uses @SuperBuilder, its concrete builder implementation extends the superclass's abstract builder with concrete type arguments (the subclass type and its own builder implementation). Because the superclass constructor expects a builder with wildcard type arguments, the subclass's concrete builder is not a valid argument, leading the Java compiler to report that the constructor `B(A.ABuilder<? , ?>)` is undefined. The fix is to generate the constructor parameter using the proper type variables (`C` and `B` – the class‑generic and builder‑generic names) instead of wildcards, so that the subclass builder implementation is a subtype of the expected parameter type.

### Source Code (strictly scoped to localized files):
### File: `src/core/lombok/javac/handlers/HandleSuperBuilder.java` (localized lines: [565, 566, 567, 568, 569, 570, 571, 572, 573, 574, 575, 576, 577])
Localized line anchors:
- Line 565: `// Create a constructor that has just the builder as parameter.`
- Line 566: `ListBuffer<JCVariableDecl> params = new ListBuffer<JCVariableDecl>();`
- Line 567: `long flags = JavacHandlerUtil.addFinalIfNeeded(Flags.PARAMETER, job.getContext());`
- Line 568: `// First add all generics that are present on the parent type.`
- Line 569: `ListBuffer<JCExpression> typeParamsForBuilderParameter = getTypeParamExpressions(job.typeParams, maker, job.sourceNode);`
- Line 570: `// Now add the <?, ?>.`
- Line 571: `JCWildcard wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);`
- Line 572: `typeParamsForBuilderParameter.append(wildcard);`
- Line 573: `wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);`
- Line 574: `typeParamsForBuilderParameter.append(wildcard);`
- Line 575: `JCTypeApply paramType = maker.TypeApply(namePlusTypeParamsToTypeReference(maker, job.parentType, job.getBuilderClassName(), false, List.<JCTypeParameter>nil()), typeParamsForBuilderParameter.toList());`
- Line 576: `JCVariableDecl param = maker.VarDef(maker.Modifiers(flags), builderVariableName, paramType, null);`
- Line 577: `params.append(param);`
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

// --- Lines 455-687 ---
		JavacTreeMaker maker = job.parentType.getTreeMaker();
		JCModifiers mods = maker.Modifiers(Flags.STATIC | Flags.ABSTRACT | Flags.PUBLIC);
		
		// Keep any type params of the annotated class.
		ListBuffer<JCTypeParameter> allTypeParams = new ListBuffer<JCTypeParameter>();
		allTypeParams.appendList(copyTypeParams(job.sourceNode, job.typeParams));
		// Add builder-specific type params required for inheritable builders.
		// 1. The return type for the build() method, named "C", which extends the annotated class.
		JCExpression annotatedClass = namePlusTypeParamsToTypeReference(maker, job.parentType, job.typeParams);
		
		allTypeParams.append(maker.TypeParameter(job.toName(classGenericName), List.<JCExpression>of(annotatedClass)));
		// 2. The return type for all setter methods, named "B", which extends this builder class.
		Name builderClassName = job.toName(job.builderClassName);
		ListBuffer<JCExpression> typeParamsForBuilder = getTypeParamExpressions(job.typeParams, maker, job.sourceNode);
		typeParamsForBuilder.append(maker.Ident(job.toName(classGenericName)));
		typeParamsForBuilder.append(maker.Ident(job.toName(builderGenericName)));
		JCTypeApply typeApply = maker.TypeApply(namePlusTypeParamsToTypeReference(maker, job.parentType, builderClassName, false, List.<JCTypeParameter>nil()), typeParamsForBuilder.toList());
		allTypeParams.append(maker.TypeParameter(job.toName(builderGenericName), List.<JCExpression>of(typeApply)));
		
		JCExpression extending = null;
		if (superclassBuilderClass != null) {
			// If the annotated class extends another class, we want this builder to extend the builder of the superclass.
			// 1. Add the type parameters of the superclass.
			typeParamsForBuilder = getTypeParamExpressions(superclassTypeParams, maker, job.sourceNode);
			// 2. Add the builder type params <C, B>.
			typeParamsForBuilder.append(maker.Ident(job.toName(classGenericName)));
			typeParamsForBuilder.append(maker.Ident(job.toName(builderGenericName)));
			extending = maker.TypeApply(superclassBuilderClass, typeParamsForBuilder.toList());
		}
		
		JCClassDecl builder = maker.ClassDef(mods, builderClassName, allTypeParams.toList(), extending, List.<JCExpression>nil(), List.<JCTree>nil());
		recursiveSetGeneratedBy(builder, job.sourceNode);
		return injectType(job.parentType, builder);
	}
	
	/**
	 * Creates and returns the concrete builder implementation class and injects it into the annotated class.
	 */
	private JavacNode generateBuilderImplClass(SuperBuilderJob job) {
		JavacTreeMaker maker = job.getTreeMaker();
		JCModifiers mods = maker.Modifiers(Flags.STATIC | Flags.PRIVATE | Flags.FINAL);
		
		// Extend the abstract builder.
		JCExpression extending = namePlusTypeParamsToTypeReference(maker, job.parentType, job.toName(job.builderAbstractClassName), false, List.<JCTypeParameter>nil());
		
		// Add builder-specific type params required for inheritable builders.
		// 1. The return type for the build() method (named "C" in the abstract builder), which is the annotated class.
		JCExpression annotatedClass = namePlusTypeParamsToTypeReference(maker, job.parentType, job.typeParams);
		// 2. The return type for all setter methods (named "B" in the abstract builder), which is this builder class.
		JCExpression builderImplClassExpression = namePlusTypeParamsToTypeReference(maker, job.parentType, job.toName(job.builderImplClassName), false, job.typeParams);
		
		ListBuffer<JCExpression> typeParamsForBuilder = getTypeParamExpressions(job.typeParams, maker, job.sourceNode);
		typeParamsForBuilder.append(annotatedClass);
		typeParamsForBuilder.append(builderImplClassExpression);
		extending = maker.TypeApply(extending, typeParamsForBuilder.toList());
		
		JCClassDecl builder = maker.ClassDef(mods, job.toName(job.builderImplClassName), copyTypeParams(job.parentType, job.typeParams), extending, List.<JCExpression>nil(), List.<JCTree>nil());
		recursiveSetGeneratedBy(builder, job.sourceNode);
		return injectType(job.parentType, builder);
	}

	/**
	 * Generates a constructor that has a builder as the only parameter.
	 * The values from the builder are used to initialize the fields of new instances.
	 *
	 * @param callBuilderBasedSuperConstructor
	 *            If {@code true}, the constructor will explicitly call a super
	 *            constructor with the builder as argument. Requires
	 *            {@code builderClassAsParameter != null}.
	 */
	private void generateBuilderBasedConstructor(SuperBuilderJob job, boolean callBuilderBasedSuperConstructor) {
		JavacTreeMaker maker = job.getTreeMaker();
		
		AccessLevel level = AccessLevel.PROTECTED;
		
		ListBuffer<JCStatement> statements = new ListBuffer<JCStatement>();
		
		Name builderVariableName = job.toName(BUILDER_VARIABLE_NAME);
		for (BuilderFieldData bfd : job.builderFields) {
			JCExpression rhs;
			if (bfd.singularData != null && bfd.singularData.getSingularizer() != null) {
				bfd.singularData.getSingularizer().appendBuildCode(bfd.singularData, bfd.originalFieldNode, job.sourceNode, statements, bfd.builderFieldName, "b");
				rhs = maker.Ident(bfd.singularData.getPluralName());
			} else {
				rhs = maker.Select(maker.Ident(builderVariableName), bfd.builderFieldName);
			}
			JCFieldAccess fieldInThis = maker.Select(maker.Ident(job.toName("this")), bfd.rawName);
			
			JCStatement assign = maker.Exec(maker.Assign(fieldInThis, rhs));
			
			// In case of @Builder.Default, set the value to the default if it was not set in the builder.
			if (bfd.nameOfSetFlag != null) {
				JCFieldAccess setField = maker.Select(maker.Ident(builderVariableName), bfd.nameOfSetFlag);
				fieldInThis = maker.Select(maker.Ident(job.toName("this")), bfd.rawName);
				JCExpression parentTypeRef = namePlusTypeParamsToTypeReference(maker, job.parentType, List.<JCTypeParameter>nil());
				JCAssign assignDefault = maker.Assign(fieldInThis, maker.Apply(typeParameterNames(maker, ((JCClassDecl) job.parentType.get()).typarams), maker.Select(parentTypeRef, bfd.nameOfDefaultProvider), List.<JCExpression>nil()));
				statements.append(maker.If(setField, assign, maker.Exec(assignDefault)));
			} else {
				statements.append(assign);
			}
			
			if (hasNonNullAnnotations(bfd.originalFieldNode)) {
				JCStatement nullCheck = generateNullCheck(maker, bfd.originalFieldNode, job.sourceNode);
				if (nullCheck != null) statements.append(nullCheck);
			}
		}
		
		List<JCAnnotation> annsOnMethod = job.checkerFramework.generateSideEffectFree() ? List.of(maker.Annotation(genTypeRef(job.parentType, CheckerFrameworkVersion.NAME__SIDE_EFFECT_FREE), List.<JCExpression>nil())) : List.<JCAnnotation>nil();
		JCModifiers mods = maker.Modifiers(toJavacModifier(level), annsOnMethod);
		
		// Create a constructor that has just the builder as parameter.
		ListBuffer<JCVariableDecl> params = new ListBuffer<JCVariableDecl>();
		long flags = JavacHandlerUtil.addFinalIfNeeded(Flags.PARAMETER, job.getContext());
		// First add all generics that are present on the parent type.
		ListBuffer<JCExpression> typeParamsForBuilderParameter = getTypeParamExpressions(job.typeParams, maker, job.sourceNode);
		// Now add the <?, ?>.
		JCWildcard wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);
		typeParamsForBuilderParameter.append(wildcard);
		wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);
		typeParamsForBuilderParameter.append(wildcard);
		JCTypeApply paramType = maker.TypeApply(namePlusTypeParamsToTypeReference(maker, job.parentType, job.getBuilderClassName(), false, List.<JCTypeParameter>nil()), typeParamsForBuilderParameter.toList());
		JCVariableDecl param = maker.VarDef(maker.Modifiers(flags), builderVariableName, paramType, null);
		params.append(param);
		
		if (callBuilderBasedSuperConstructor) {
			// The first statement must be the call to the super constructor.
			JCMethodInvocation callToSuperConstructor = maker.Apply(List.<JCExpression>nil(),
					maker.Ident(job.toName("super")),
					List.<JCExpression>of(maker.Ident(builderVariableName)));
			statements.prepend(maker.Exec(callToSuperConstructor));
		}
		
		JCMethodDecl constr = recursiveSetGeneratedBy(maker.MethodDef(mods, job.toName("<init>"),
			null, List.<JCTypeParameter>nil(), params.toList(), List.<JCExpression>nil(),
			maker.Block(0L, statements.toList()), null), job.sourceNode);
		
		injectMethod(job.parentType, constr);
	}
	
	private JCMethodDecl generateBuilderMethod(SuperBuilderJob job) {
		JavacTreeMaker maker = job.getTreeMaker();
		
		JCExpression call = maker.NewClass(null, List.<JCExpression>nil(), namePlusTypeParamsToTypeReference(maker, job.parentType, job.toName(job.builderImplClassName), false, job.typeParams), List.<JCExpression>nil(), null);
		JCStatement statement = maker.Return(call);
		
		JCBlock body = maker.Block(0, List.<JCStatement>of(statement));
		int modifiers = Flags.PUBLIC;
		modifiers |= Flags.STATIC;
		
		// Add any type params of the annotated class to the return type.
		ListBuffer<JCExpression> typeParameterNames = new ListBuffer<JCExpression>();
		typeParameterNames.appendList(typeParameterNames(maker, job.typeParams));
		// Now add the <?, ?>.
		JCWildcard wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);
		typeParameterNames.append(wildcard);
		typeParameterNames.append(wildcard);
		// And return type annotations.
		List<JCAnnotation> annsOnParamType = List.nil();
		if (job.checkerFramework.generateUnique()) annsOnParamType = List.of(maker.Annotation(genTypeRef(job.parentType, CheckerFrameworkVersion.NAME__UNIQUE), List.<JCExpression>nil()));
		JCTypeApply returnType = maker.TypeApply(namePlusTypeParamsToTypeReference(maker, job.parentType, job.toName(job.builderAbstractClassName), false, List.<JCTypeParameter>nil(), annsOnParamType), typeParameterNames.toList());
		
		List<JCAnnotation> annsOnMethod = job.checkerFramework.generateSideEffectFree() ? List.of(maker.Annotation(genTypeRef(job.parentType, CheckerFrameworkVersion.NAME__SIDE_EFFECT_FREE), List.<JCExpression>nil())) : List.<JCAnnotation>nil();
		JCMethodDecl methodDef = maker.MethodDef(maker.Modifiers(modifiers, annsOnMethod), job.toName(job.builderMethodName), returnType, copyTypeParams(job.sourceNode, job.typeParams), List.<JCVariableDecl>nil(), List.<JCExpression>nil(), body, null);
		createRelevantNonNullAnnotation(job.parentType, methodDef);
		return methodDef;
	}
	
	/**
	 * Generates a <code>toBuilder()</code> method in the annotated class that looks like this:
	 * <pre>
	 * public ParentBuilder&lt;?, ?&gt; toBuilder() {
	 *     return new <i>Foobar</i>BuilderImpl().$fillValuesFrom(this);
	 * }
	 * </pre>
	 */
	private JCMethodDecl generateToBuilderMethod(SuperBuilderJob job) {
		JavacTreeMaker maker = job.getTreeMaker();
		
		JCExpression newClass = maker.NewClass(null, List.<JCExpression>nil(), namePlusTypeParamsToTypeReference(maker, job.parentType, job.toName(job.builderImplClassName), false, job.typeParams), List.<JCExpression>nil(), null);
		List<JCExpression> methodArgs = List.<JCExpression>of(maker.Ident(job.toName("this")));
		JCMethodInvocation invokeFillMethod = maker.Apply(List.<JCExpression>nil(), maker.Select(newClass, job.toName(FILL_VALUES_METHOD_NAME)), methodArgs);
		JCStatement statement = maker.Return(invokeFillMethod);
		
		JCBlock body = maker.Block(0, List.<JCStatement>of(statement));
		int modifiers = Flags.PUBLIC;
		
		// Add any type params of the annotated class to the return type.
		ListBuffer<JCExpression> typeParameterNames = new ListBuffer<JCExpression>();
		typeParameterNames.appendList(typeParameterNames(maker, job.typeParams));
		// Now add the <?, ?>.
		JCWildcard wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);
		typeParameterNames.append(wildcard);
		typeParameterNames.append(wildcard);
		JCTypeApply returnType = maker.TypeApply(namePlusTypeParamsToTypeReference(maker, job.parentType, job.toName(job.builderAbstractClassName), false, List.<JCTypeParameter>nil()), typeParameterNames.toList());
		
		List<JCAnnotation> annsOnMethod = job.checkerFramework.generateSideEffectFree() ? List.of(maker.Annotation(genTypeRef(job.parentType, CheckerFrameworkVersion.NAME__SIDE_EFFECT_FREE), List.<JCExpression>nil())) : List.<JCAnnotation>nil();
		JCMethodDecl methodDef = maker.MethodDef(maker.Modifiers(modifiers, annsOnMethod), job.toName(TO_BUILDER_METHOD_NAME), returnType, List.<JCTypeParameter>nil(), List.<JCVariableDecl>nil(), List.<JCExpression>nil(), body, null);
		createRelevantNonNullAnnotation(job.parentType, methodDef);
		return methodDef;
	}

	/**
	 * Generates a <code>$fillValuesFrom()</code> method in the abstract builder class that looks
	 * like this:
	 * <pre>
	 * protected B $fillValuesFrom(final C instance) {
	 *     super.$fillValuesFrom(instance);
	 *     FoobarBuilder.$fillValuesFromInstanceIntoBuilder(instance, this);
	 *     return self();
	 * }
	 * </pre>
	 */
	private JCMethodDecl generateFillValuesMethod(SuperBuilderJob job, boolean inherited, String builderGenericName, String classGenericName) {
		JavacTreeMaker maker = job.getTreeMaker();
		List<JCAnnotation> annotations = List.nil();
		if (inherited) {
			JCAnnotation overrideAnnotation = maker.Annotation(genJavaLangTypeRef(job.builderType, "Override"), List.<JCExpression>nil());
			annotations = List.of(overrideAnnotation);
		}
		JCModifiers modifiers = maker.Modifiers(Flags.PROTECTED, annotations);
		Name name = job.toName(FILL_VALUES_METHOD_NAME);
		JCExpression returnType = maker.Ident(job.toName(builderGenericName));
		
		JCExpression classGenericNameExpr = maker.Ident(job.toName(classGenericName));
		JCVariableDecl param = maker.VarDef(maker.Modifiers(Flags.PARAMETER | Flags.FINAL), job.toName(INSTANCE_VARIABLE_NAME), classGenericNameExpr, null);

		ListBuffer<JCStatement> body = new ListBuffer<JCStatement>();
		
		if (inherited) {
			// Call super.
			JCMethodInvocation callToSuper = maker.Apply(List.<JCExpression>nil(),
				maker.Select(maker.Ident(job.toName("super")), name),
				List.<JCExpression>of(maker.Ident(job.toName(INSTANCE_VARIABLE_NAME))));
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
      "search": "// Now add the <?, ?>.\nJCWildcard wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);\ntypeParamsForBuilderParameter.append(wildcard);\nwildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);\ntypeParamsForBuilderParameter.append(wildcard);\nJCTypeApply paramType = maker.TypeApply(namePlusTypeParamsToTypeReference(maker, job.parentType, job.getBuilderClassName(), false, List.<JCTypeParameter>nil()), typeParamsForBuilderParameter.toList());",
      "replace": "// Add the class and builder generic type parameters.\ntypeParamsForBuilderParameter.append(maker.Ident(job.toName(job.classGenericName)));\ntypeParamsForBuilderParameter.append(maker.Ident(job.toName(job.builderGenericName)));\nJCTypeApply paramType = maker.TypeApply(namePlusTypeParamsToTypeReference(maker, job.parentType, job.getBuilderClassName(), false, List.<JCTypeParameter>nil()), typeParamsForBuilderParameter.toList());"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 1: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 7418ac8..768885a 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -567,12 +567,10 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		long flags = JavacHandlerUtil.addFinalIfNeeded(Flags.PARAMETER, job.getContext());
 		// First add all generics that are present on the parent type.
 		ListBuffer<JCExpression> typeParamsForBuilderParameter = getTypeParamExpressions(job.typeParams, maker, job.sourceNode);
-		// Now add the <?, ?>.
-		JCWildcard wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);
-		typeParamsForBuilderParameter.append(wildcard);
-		wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);
-		typeParamsForBuilderParameter.append(wildcard);
-		JCTypeApply paramType = maker.TypeApply(namePlusTypeParamsToTypeReference(maker, job.parentType, job.getBuilderClassName(), false, List.<JCTypeParameter>nil()), typeParamsForBuilderParameter.toList());
+// Add the class and builder generic type parameters.
+typeParamsForBuilderParameter.append(maker.Ident(job.toName(job.classGenericName)));
+typeParamsForBuilderParameter.append(maker.Ident(job.toName(job.builderGenericName)));
+JCTypeApply paramType = maker.TypeApply(namePlusTypeParamsToTypeReference(maker, job.parentType, job.getBuilderClassName(), false, List.<JCTypeParameter>nil()), typeParamsForBuilderParameter.toList());
 		JCVariableDecl param = maker.VarDef(maker.Modifiers(flags), builderVariableName, paramType, null);
 		params.append(param);
```
</details>

<details>
<summary><b>Attempt 1: Compile / Test Error</b></summary>

```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 571)
typeParamsForBuilderParameter.append(maker.Ident(job.toName(job.classGenericName)));
                                                                ^^^^^^^^^^^^^^^^
classGenericName cannot be resolved or is not a field
----------
2. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 572)
typeParamsForBuilderParameter.append(maker.Ident(job.toName(job.builderGenericName)));
                                                                ^^^^^^^^^^^^^^^^^^
builderGenericName cannot be resolved or is not a field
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
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 571)
typeParamsForBuilderParameter.append(maker.Ident(job.toName(job.classGenericName)));
                                                                ^^^^^^^^^^^^^^^^
classGenericName cannot be resolved or is not a field
----------
2. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 572)
typeParamsForBuilderParameter.append(maker.Ident(job.toName(job.builderGenericName)));
                                                                ^^^^^^^^^^^^^^^^^^
builderGenericName cannot be resolved or is not a field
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
      "search": "// Now add the <?, ?>.\nJCWildcard wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);\ntypeParamsForBuilderParameter.append(wildcard);\nwildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);\ntypeParamsForBuilderParameter.append(wildcard);",
      "replace": "// Add the class and builder generic type parameters.\ntypeParamsForBuilderParameter.append(maker.Ident(job.toName(classGenericName)));\ntypeParamsForBuilderParameter.append(maker.Ident(job.toName(builderGenericName)));"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 2: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 7418ac8..f6cdc5f 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -567,11 +567,9 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		long flags = JavacHandlerUtil.addFinalIfNeeded(Flags.PARAMETER, job.getContext());
 		// First add all generics that are present on the parent type.
 		ListBuffer<JCExpression> typeParamsForBuilderParameter = getTypeParamExpressions(job.typeParams, maker, job.sourceNode);
-		// Now add the <?, ?>.
-		JCWildcard wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);
-		typeParamsForBuilderParameter.append(wildcard);
-		wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);
-		typeParamsForBuilderParameter.append(wildcard);
+// Add the class and builder generic type parameters.
+typeParamsForBuilderParameter.append(maker.Ident(job.toName(classGenericName)));
+typeParamsForBuilderParameter.append(maker.Ident(job.toName(builderGenericName)));
 		JCTypeApply paramType = maker.TypeApply(namePlusTypeParamsToTypeReference(maker, job.parentType, job.getBuilderClassName(), false, List.<JCTypeParameter>nil()), typeParamsForBuilderParameter.toList());
 		JCVariableDecl param = maker.VarDef(maker.Modifiers(flags), builderVariableName, paramType, null);
 		params.append(param);
```
</details>

<details>
<summary><b>Attempt 2: Compile / Test Error</b></summary>

```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 571)
typeParamsForBuilderParameter.append(maker.Ident(job.toName(classGenericName)));
                                                            ^^^^^^^^^^^^^^^^
classGenericName cannot be resolved to a variable
----------
2. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 572)
typeParamsForBuilderParameter.append(maker.Ident(job.toName(builderGenericName)));
                                                            ^^^^^^^^^^^^^^^^^^
builderGenericName cannot be resolved to a variable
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
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 571)
typeParamsForBuilderParameter.append(maker.Ident(job.toName(classGenericName)));
                                                            ^^^^^^^^^^^^^^^^
classGenericName cannot be resolved to a variable
----------
2. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 572)
typeParamsForBuilderParameter.append(maker.Ident(job.toName(builderGenericName)));
                                                            ^^^^^^^^^^^^^^^^^^
builderGenericName cannot be resolved to a variable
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
      "search": "// Now add the <?, ?>.\n\tJCWildcard wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);\n\ttypeParamsForBuilderParameter.append(wildcard);\n\twildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);\n\ttypeParamsForBuilderParameter.append(wildcard);\n\tJCTypeApply paramType = maker.TypeApply(namePlusTypeParamsToTypeReference(maker, job.parentType, job.getBuilderClassName(), false, List.<JCTypeParameter>nil()), typeParamsForBuilderParameter.toList());",
      "replace": "// Add the class and builder generic type parameters.\n\ttypeParamsForBuilderParameter.append(maker.Ident(job.toName(classGenericName)));\n\ttypeParamsForBuilderParameter.append(maker.Ident(job.toName(builderGenericName)));\n\tJCTypeApply paramType = maker.TypeApply(namePlusTypeParamsToTypeReference(maker, job.parentType, job.getBuilderClassName(), false, List.<JCTypeParameter>nil()), typeParamsForBuilderParameter.toList());"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 3: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 7418ac8..704a948 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -567,12 +567,10 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		long flags = JavacHandlerUtil.addFinalIfNeeded(Flags.PARAMETER, job.getContext());
 		// First add all generics that are present on the parent type.
 		ListBuffer<JCExpression> typeParamsForBuilderParameter = getTypeParamExpressions(job.typeParams, maker, job.sourceNode);
-		// Now add the <?, ?>.
-		JCWildcard wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);
-		typeParamsForBuilderParameter.append(wildcard);
-		wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);
-		typeParamsForBuilderParameter.append(wildcard);
-		JCTypeApply paramType = maker.TypeApply(namePlusTypeParamsToTypeReference(maker, job.parentType, job.getBuilderClassName(), false, List.<JCTypeParameter>nil()), typeParamsForBuilderParameter.toList());
+// Add the class and builder generic type parameters.
+	typeParamsForBuilderParameter.append(maker.Ident(job.toName(classGenericName)));
+	typeParamsForBuilderParameter.append(maker.Ident(job.toName(builderGenericName)));
+	JCTypeApply paramType = maker.TypeApply(namePlusTypeParamsToTypeReference(maker, job.parentType, job.getBuilderClassName(), false, List.<JCTypeParameter>nil()), typeParamsForBuilderParameter.toList());
 		JCVariableDecl param = maker.VarDef(maker.Modifiers(flags), builderVariableName, paramType, null);
 		params.append(param);
```
</details>

<details>
<summary><b>Attempt 3: Compile / Test Error</b></summary>

```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 571)
	typeParamsForBuilderParameter.append(maker.Ident(job.toName(classGenericName)));
	                                                            ^^^^^^^^^^^^^^^^
classGenericName cannot be resolved to a variable
----------
2. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 572)
	typeParamsForBuilderParameter.append(maker.Ident(job.toName(builderGenericName)));
	                                                            ^^^^^^^^^^^^^^^^^^
builderGenericName cannot be resolved to a variable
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
index 7418ac8..704a948 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -567,12 +567,10 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		long flags = JavacHandlerUtil.addFinalIfNeeded(Flags.PARAMETER, job.getContext());
 		// First add all generics that are present on the parent type.
 		ListBuffer<JCExpression> typeParamsForBuilderParameter = getTypeParamExpressions(job.typeParams, maker, job.sourceNode);
-		// Now add the <?, ?>.
-		JCWildcard wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);
-		typeParamsForBuilderParameter.append(wildcard);
-		wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);
-		typeParamsForBuilderParameter.append(wildcard);
-		JCTypeApply paramType = maker.TypeApply(namePlusTypeParamsToTypeReference(maker, job.parentType, job.getBuilderClassName(), false, List.<JCTypeParameter>nil()), typeParamsForBuilderParameter.toList());
+// Add the class and builder generic type parameters.
+	typeParamsForBuilderParameter.append(maker.Ident(job.toName(classGenericName)));
+	typeParamsForBuilderParameter.append(maker.Ident(job.toName(builderGenericName)));
+	JCTypeApply paramType = maker.TypeApply(namePlusTypeParamsToTypeReference(maker, job.parentType, job.getBuilderClassName(), false, List.<JCTypeParameter>nil()), typeParamsForBuilderParameter.toList());
 		JCVariableDecl param = maker.VarDef(maker.Modifiers(flags), builderVariableName, paramType, null);
 		params.append(param);
```
Verification feedback (sanitized):
```text
Stage-3 SWE-bench Verification Failed:
- Patch applied cleanly: No
- FAIL_TO_PASS: 0/0 passed
- PASS_TO_PASS: 0/0 passed
- Summary: Patch failed to apply cleanly
- Sanitized failure diagnostics:
  1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 571)
  2. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 572)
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
      "search": "\t// Now add the <?, ?>.\n\tJCWildcard wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);\n\ttypeParamsForBuilderParameter.append(wildcard);\n\twildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);\n\ttypeParamsForBuilderParameter.append(wildcard);\n\tJCTypeApply paramType = maker.TypeApply(namePlusTypeParamsToTypeReference(maker, job.parentType, job.getBuilderClassName(), false, List.<JCTypeParameter>nil()), typeParamsForBuilderParameter.toList());",
      "replace": "\t// Add the class and builder generic type parameters.\n\ttypeParamsForBuilderParameter.append(maker.Ident(job.toName(classGenericName)));\n\ttypeParamsForBuilderParameter.append(maker.Ident(job.toName(builderGenericName)));\n\tJCTypeApply paramType = maker.TypeApply(namePlusTypeParamsToTypeReference(maker, job.parentType, job.getBuilderClassName(), false, List.<JCTypeParameter>nil()), typeParamsForBuilderParameter.toList());"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 4: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 7418ac8..d374013 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -567,12 +567,10 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		long flags = JavacHandlerUtil.addFinalIfNeeded(Flags.PARAMETER, job.getContext());
 		// First add all generics that are present on the parent type.
 		ListBuffer<JCExpression> typeParamsForBuilderParameter = getTypeParamExpressions(job.typeParams, maker, job.sourceNode);
-		// Now add the <?, ?>.
-		JCWildcard wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);
-		typeParamsForBuilderParameter.append(wildcard);
-		wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);
-		typeParamsForBuilderParameter.append(wildcard);
-		JCTypeApply paramType = maker.TypeApply(namePlusTypeParamsToTypeReference(maker, job.parentType, job.getBuilderClassName(), false, List.<JCTypeParameter>nil()), typeParamsForBuilderParameter.toList());
+	// Add the class and builder generic type parameters.
+	typeParamsForBuilderParameter.append(maker.Ident(job.toName(classGenericName)));
+	typeParamsForBuilderParameter.append(maker.Ident(job.toName(builderGenericName)));
+	JCTypeApply paramType = maker.TypeApply(namePlusTypeParamsToTypeReference(maker, job.parentType, job.getBuilderClassName(), false, List.<JCTypeParameter>nil()), typeParamsForBuilderParameter.toList());
 		JCVariableDecl param = maker.VarDef(maker.Modifiers(flags), builderVariableName, paramType, null);
 		params.append(param);
```
</details>

<details>
<summary><b>Attempt 4: Compile / Test Error</b></summary>

```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 571)
	typeParamsForBuilderParameter.append(maker.Ident(job.toName(classGenericName)));
	                                                            ^^^^^^^^^^^^^^^^
classGenericName cannot be resolved to a variable
----------
2. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 572)
	typeParamsForBuilderParameter.append(maker.Ident(job.toName(builderGenericName)));
	                                                            ^^^^^^^^^^^^^^^^^^
builderGenericName cannot be resolved to a variable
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
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 571)
	typeParamsForBuilderParameter.append(maker.Ident(job.toName(classGenericName)));
	                                                            ^^^^^^^^^^^^^^^^
classGenericName cannot be resolved to a variable
----------
2. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 572)
	typeParamsForBuilderParameter.append(maker.Ident(job.toName(builderGenericName)));
	                                                            ^^^^^^^^^^^^^^^^^^
builderGenericName cannot be resolved to a variable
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
      "search": "\t\t// Now add the <?, ?>.\n\t\tJCWildcard wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);\n\t\ttypeParamsForBuilderParameter.append(wildcard);\n\t\twildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);\n\t\ttypeParamsForBuilderParameter.append(wildcard);\n\t\tJCTypeApply paramType = maker.TypeApply(namePlusTypeParamsToTypeReference(maker, job.parentType, job.getBuilderClassName(), false, List.<JCTypeParameter>nil()), typeParamsForBuilderParameter.toList());",
      "replace": "\t\t// Add the class and builder generic type parameters.\n\t\ttypeParamsForBuilderParameter.append(maker.Ident(job.toName(classGenericName)));\n\t\ttypeParamsForBuilderParameter.append(maker.Ident(job.toName(builderGenericName)));\n\t\tJCTypeApply paramType = maker.TypeApply(namePlusTypeParamsToTypeReference(maker, job.parentType, job.getBuilderClassName(), false, List.<JCTypeParameter>nil()), typeParamsForBuilderParameter.toList());"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 5: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 7418ac8..584286b 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -567,11 +567,9 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		long flags = JavacHandlerUtil.addFinalIfNeeded(Flags.PARAMETER, job.getContext());
 		// First add all generics that are present on the parent type.
 		ListBuffer<JCExpression> typeParamsForBuilderParameter = getTypeParamExpressions(job.typeParams, maker, job.sourceNode);
-		// Now add the <?, ?>.
-		JCWildcard wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);
-		typeParamsForBuilderParameter.append(wildcard);
-		wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);
-		typeParamsForBuilderParameter.append(wildcard);
+		// Add the class and builder generic type parameters.
+		typeParamsForBuilderParameter.append(maker.Ident(job.toName(classGenericName)));
+		typeParamsForBuilderParameter.append(maker.Ident(job.toName(builderGenericName)));
 		JCTypeApply paramType = maker.TypeApply(namePlusTypeParamsToTypeReference(maker, job.parentType, job.getBuilderClassName(), false, List.<JCTypeParameter>nil()), typeParamsForBuilderParameter.toList());
 		JCVariableDecl param = maker.VarDef(maker.Modifiers(flags), builderVariableName, paramType, null);
 		params.append(param);
```
</details>

<details>
<summary><b>Attempt 5: Compile / Test Error</b></summary>

```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 571)
		typeParamsForBuilderParameter.append(maker.Ident(job.toName(classGenericName)));
		                                                            ^^^^^^^^^^^^^^^^
classGenericName cannot be resolved to a variable
----------
2. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 572)
		typeParamsForBuilderParameter.append(maker.Ident(job.toName(builderGenericName)));
		                                                            ^^^^^^^^^^^^^^^^^^
builderGenericName cannot be resolved to a variable
----------
```
</details>

### Repair Attempt 6 (`compile_passed`)
<details>
<summary><b>Attempt 6: User Prompt</b></summary>

```text
Your patch failed repository compilation / Checkstyle verification inside the target build environment.
Build error output:
```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 571)
		typeParamsForBuilderParameter.append(maker.Ident(job.toName(classGenericName)));
		                                                            ^^^^^^^^^^^^^^^^
classGenericName cannot be resolved to a variable
----------
2. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 572)
		typeParamsForBuilderParameter.append(maker.Ident(job.toName(builderGenericName)));
		                                                            ^^^^^^^^^^^^^^^^^^
builderGenericName cannot be resolved to a variable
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
      "search": "\t\t// Now add the <?, ?>.\n\t\tJCWildcard wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);\n\t\ttypeParamsForBuilderParameter.append(wildcard);\n\t\twildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);\n\t\ttypeParamsForBuilderParameter.append(wildcard);\n\t\tJCTypeApply paramType = maker.TypeApply(namePlusTypeParamsToTypeReference(maker, job.parentType, job.getBuilderClassName(), false, List.<JCTypeParameter>nil()), typeParamsForBuilderParameter.toList());",
      "replace": "\t\t// Add the class and builder generic type parameters.\n\t\ttypeParamsForBuilderParameter.append(maker.Ident(job.toName(\"C\")));\n\t\ttypeParamsForBuilderParameter.append(maker.Ident(job.toName(\"B\")));\n\t\tJCTypeApply paramType = maker.TypeApply(namePlusTypeParamsToTypeReference(maker, job.parentType, job.getBuilderClassName(), false, List.<JCTypeParameter>nil()), typeParamsForBuilderParameter.toList());"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 6: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 7418ac8..92274eb 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -567,11 +567,9 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		long flags = JavacHandlerUtil.addFinalIfNeeded(Flags.PARAMETER, job.getContext());
 		// First add all generics that are present on the parent type.
 		ListBuffer<JCExpression> typeParamsForBuilderParameter = getTypeParamExpressions(job.typeParams, maker, job.sourceNode);
-		// Now add the <?, ?>.
-		JCWildcard wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);
-		typeParamsForBuilderParameter.append(wildcard);
-		wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);
-		typeParamsForBuilderParameter.append(wildcard);
+		// Add the class and builder generic type parameters.
+		typeParamsForBuilderParameter.append(maker.Ident(job.toName("C")));
+		typeParamsForBuilderParameter.append(maker.Ident(job.toName("B")));
 		JCTypeApply paramType = maker.TypeApply(namePlusTypeParamsToTypeReference(maker, job.parentType, job.getBuilderClassName(), false, List.<JCTypeParameter>nil()), typeParamsForBuilderParameter.toList());
 		JCVariableDecl param = maker.VarDef(maker.Modifiers(flags), builderVariableName, paramType, null);
 		params.append(param);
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
index 7418ac8..92274eb 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -567,11 +567,9 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		long flags = JavacHandlerUtil.addFinalIfNeeded(Flags.PARAMETER, job.getContext());
 		// First add all generics that are present on the parent type.
 		ListBuffer<JCExpression> typeParamsForBuilderParameter = getTypeParamExpressions(job.typeParams, maker, job.sourceNode);
-		// Now add the <?, ?>.
-		JCWildcard wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);
-		typeParamsForBuilderParameter.append(wildcard);
-		wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);
-		typeParamsForBuilderParameter.append(wildcard);
+		// Add the class and builder generic type parameters.
+		typeParamsForBuilderParameter.append(maker.Ident(job.toName("C")));
+		typeParamsForBuilderParameter.append(maker.Ident(job.toName("B")));
 		JCTypeApply paramType = maker.TypeApply(namePlusTypeParamsToTypeReference(maker, job.parentType, job.getBuilderClassName(), false, List.<JCTypeParameter>nil()), typeParamsForBuilderParameter.toList());
 		JCVariableDecl param = maker.VarDef(maker.Modifiers(flags), builderVariableName, paramType, null);
 		params.append(param);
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
      [junit] 4 ERROR cannot find symbol
      [junit] 7 ERROR cannot find symbol
      [junit] 15 ERROR cannot find symbol
      [junit] 8 ERROR cannot find symbol
      [junit] 0 ERROR cannot find symbol
      [junit] 3 ERROR cannot find symbol
      [junit] 2 ERROR cannot find symbol
      [junit] 12 ERROR cannot find symbol
      [junit] 10 ERROR cannot find symbol
      [junit] 24 ERROR cannot find symbol
      [junit] 30 ERROR cannot find symbol
      [junit] 6 ERROR cannot find symbol
      [junit] 11 ERROR cannot find symbol
      [junit] 5 ERROR cannot find symbol
      [junit] 1 ERROR cannot find symbol
      [junit] 9 ERROR cannot find symbol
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
      "search": "\t\t// Now add the <?, ?>.\n\t\tJCWildcard wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);\n\t\ttypeParamsForBuilderParameter.append(wildcard);\n\t\twildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);\n\t\ttypeParamsForBuilderParameter.append(wildcard);\n\t\tJCTypeApply paramType = maker.TypeApply(namePlusTypeParamsToTypeReference(maker, job.parentType, job.getBuilderClassName(), false, List.<JCTypeParameter>nil()), typeParamsForBuilderParameter.toList());",
      "replace": "\t\t// Add the class and builder generic type parameters.\n\t\ttypeParamsForBuilderParameter.append(maker.Ident(job.toName(job.classGenericName)));\n\t\ttypeParamsForBuilderParameter.append(maker.Ident(job.toName(job.builderGenericName)));\n\t\tJCTypeApply paramType = maker.TypeApply(namePlusTypeParamsToTypeReference(maker, job.parentType, job.getBuilderClassName(), false, List.<JCTypeParameter>nil()), typeParamsForBuilderParameter.toList());"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 7: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 7418ac8..cef5f2f 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -567,11 +567,9 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		long flags = JavacHandlerUtil.addFinalIfNeeded(Flags.PARAMETER, job.getContext());
 		// First add all generics that are present on the parent type.
 		ListBuffer<JCExpression> typeParamsForBuilderParameter = getTypeParamExpressions(job.typeParams, maker, job.sourceNode);
-		// Now add the <?, ?>.
-		JCWildcard wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);
-		typeParamsForBuilderParameter.append(wildcard);
-		wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);
-		typeParamsForBuilderParameter.append(wildcard);
+		// Add the class and builder generic type parameters.
+		typeParamsForBuilderParameter.append(maker.Ident(job.toName(job.classGenericName)));
+		typeParamsForBuilderParameter.append(maker.Ident(job.toName(job.builderGenericName)));
 		JCTypeApply paramType = maker.TypeApply(namePlusTypeParamsToTypeReference(maker, job.parentType, job.getBuilderClassName(), false, List.<JCTypeParameter>nil()), typeParamsForBuilderParameter.toList());
 		JCVariableDecl param = maker.VarDef(maker.Modifiers(flags), builderVariableName, paramType, null);
 		params.append(param);
```
</details>

<details>
<summary><b>Attempt 7: Compile / Test Error</b></summary>

```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 571)
		typeParamsForBuilderParameter.append(maker.Ident(job.toName(job.classGenericName)));
		                                                                ^^^^^^^^^^^^^^^^
classGenericName cannot be resolved or is not a field
----------
2. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 572)
		typeParamsForBuilderParameter.append(maker.Ident(job.toName(job.builderGenericName)));
		                                                                ^^^^^^^^^^^^^^^^^^
builderGenericName cannot be resolved or is not a field
----------
```
</details>

### Repair Attempt 8 (`compile_passed`)
<details>
<summary><b>Attempt 8: User Prompt</b></summary>

```text
Your patch failed repository compilation / Checkstyle verification inside the target build environment.
Build error output:
```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 571)
		typeParamsForBuilderParameter.append(maker.Ident(job.toName(job.classGenericName)));
		                                                                ^^^^^^^^^^^^^^^^
classGenericName cannot be resolved or is not a field
----------
2. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 572)
		typeParamsForBuilderParameter.append(maker.Ident(job.toName(job.builderGenericName)));
		                                                                ^^^^^^^^^^^^^^^^^^
builderGenericName cannot be resolved or is not a field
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
      "search": "\t\t// Now add the <?, ?>.\n\t\tJCWildcard wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);\n\t\ttypeParamsForBuilderParameter.append(wildcard);\n\t\twildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);\n\t\ttypeParamsForBuilderParameter.append(wildcard);\n\t\tJCTypeApply paramType = maker.TypeApply(namePlusTypeParamsToTypeReference(maker, job.parentType, job.getBuilderClassName(), false, List.<JCTypeParameter>nil()), typeParamsForBuilderParameter.toList());",
      "replace": "\t\t// Add the class and builder generic type parameters.\n\t\ttypeParamsForBuilderParameter.append(maker.Ident(job.toName(\"C\")));\n\t\ttypeParamsForBuilderParameter.append(maker.Ident(job.toName(\"B\")));\n\t\tJCTypeApply paramType = maker.TypeApply(namePlusTypeParamsToTypeReference(maker, job.parentType, job.getBuilderClassName(), false, List.<JCTypeParameter>nil()), typeParamsForBuilderParameter.toList());"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 8: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 7418ac8..92274eb 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -567,11 +567,9 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		long flags = JavacHandlerUtil.addFinalIfNeeded(Flags.PARAMETER, job.getContext());
 		// First add all generics that are present on the parent type.
 		ListBuffer<JCExpression> typeParamsForBuilderParameter = getTypeParamExpressions(job.typeParams, maker, job.sourceNode);
-		// Now add the <?, ?>.
-		JCWildcard wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);
-		typeParamsForBuilderParameter.append(wildcard);
-		wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);
-		typeParamsForBuilderParameter.append(wildcard);
+		// Add the class and builder generic type parameters.
+		typeParamsForBuilderParameter.append(maker.Ident(job.toName("C")));
+		typeParamsForBuilderParameter.append(maker.Ident(job.toName("B")));
 		JCTypeApply paramType = maker.TypeApply(namePlusTypeParamsToTypeReference(maker, job.parentType, job.getBuilderClassName(), false, List.<JCTypeParameter>nil()), typeParamsForBuilderParameter.toList());
 		JCVariableDecl param = maker.VarDef(maker.Modifiers(flags), builderVariableName, paramType, null);
 		params.append(param);
```
</details>

## Stage-3 Verification Attempts
| Verification Attempt | Feedback Mode | Applied | F2P | P2P | Resolved | Eval Latency |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `none (zero-oracle)` | ❌ No | 0/0 | 0/0 | ❌ No | 38.47s |
| 2 | `sanitized` | ✅ Yes | 0/1 | 282/311 | ❌ No | 75.08s |
| 3 | `sanitized` | ✅ Yes | 0/1 | 282/311 | ❌ No | 74.10s |

### Verification Attempt 1 (Failed)
- **Failure Reason:** Patch failed to apply cleanly
<details>
<summary><b>Verification Attempt 1: Evaluated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 7418ac8..704a948 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -567,12 +567,10 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		long flags = JavacHandlerUtil.addFinalIfNeeded(Flags.PARAMETER, job.getContext());
 		// First add all generics that are present on the parent type.
 		ListBuffer<JCExpression> typeParamsForBuilderParameter = getTypeParamExpressions(job.typeParams, maker, job.sourceNode);
-		// Now add the <?, ?>.
-		JCWildcard wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);
-		typeParamsForBuilderParameter.append(wildcard);
-		wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);
-		typeParamsForBuilderParameter.append(wildcard);
-		JCTypeApply paramType = maker.TypeApply(namePlusTypeParamsToTypeReference(maker, job.parentType, job.getBuilderClassName(), false, List.<JCTypeParameter>nil()), typeParamsForBuilderParameter.toList());
+// Add the class and builder generic type parameters.
+	typeParamsForBuilderParameter.append(maker.Ident(job.toName(classGenericName)));
+	typeParamsForBuilderParameter.append(maker.Ident(job.toName(builderGenericName)));
+	JCTypeApply paramType = maker.TypeApply(namePlusTypeParamsToTypeReference(maker, job.parentType, job.getBuilderClassName(), false, List.<JCTypeParameter>nil()), typeParamsForBuilderParameter.toList());
 		JCVariableDecl param = maker.VarDef(maker.Modifiers(flags), builderVariableName, paramType, null);
 		params.append(param);
```
</details>

### Verification Attempt 2 (Failed)
- **Failure Reason:** Failed 1/1 FAIL_TO_PASS test(s)
<details>
<summary><b>Verification Attempt 2: Feedback Sent to LLM</b></summary>

```text
Stage-3 SWE-bench Verification Failed:
- Patch applied cleanly: No
- FAIL_TO_PASS: 0/0 passed
- PASS_TO_PASS: 0/0 passed
- Summary: Patch failed to apply cleanly
- Sanitized failure diagnostics:
  1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 571)
  2. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 572)
```
</details>

<details>
<summary><b>Verification Attempt 2: Evaluated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 7418ac8..92274eb 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -567,11 +567,9 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		long flags = JavacHandlerUtil.addFinalIfNeeded(Flags.PARAMETER, job.getContext());
 		// First add all generics that are present on the parent type.
 		ListBuffer<JCExpression> typeParamsForBuilderParameter = getTypeParamExpressions(job.typeParams, maker, job.sourceNode);
-		// Now add the <?, ?>.
-		JCWildcard wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);
-		typeParamsForBuilderParameter.append(wildcard);
-		wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);
-		typeParamsForBuilderParameter.append(wildcard);
+		// Add the class and builder generic type parameters.
+		typeParamsForBuilderParameter.append(maker.Ident(job.toName("C")));
+		typeParamsForBuilderParameter.append(maker.Ident(job.toName("B")));
 		JCTypeApply paramType = maker.TypeApply(namePlusTypeParamsToTypeReference(maker, job.parentType, job.getBuilderClassName(), false, List.<JCTypeParameter>nil()), typeParamsForBuilderParameter.toList());
 		JCVariableDecl param = maker.VarDef(maker.Modifiers(flags), builderVariableName, paramType, null);
 		params.append(param);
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
      [junit] 4 ERROR cannot find symbol
      [junit] 7 ERROR cannot find symbol
      [junit] 15 ERROR cannot find symbol
      [junit] 8 ERROR cannot find symbol
      [junit] 0 ERROR cannot find symbol
      [junit] 3 ERROR cannot find symbol
      [junit] 2 ERROR cannot find symbol
      [junit] 12 ERROR cannot find symbol
      [junit] 10 ERROR cannot find symbol
      [junit] 24 ERROR cannot find symbol
      [junit] 30 ERROR cannot find symbol
      [junit] 6 ERROR cannot find symbol
      [junit] 11 ERROR cannot find symbol
      [junit] 5 ERROR cannot find symbol
      [junit] 1 ERROR cannot find symbol
      [junit] 9 ERROR cannot find symbol
```
</details>

<details>
<summary><b>Verification Attempt 3: Evaluated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 7418ac8..92274eb 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -567,11 +567,9 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		long flags = JavacHandlerUtil.addFinalIfNeeded(Flags.PARAMETER, job.getContext());
 		// First add all generics that are present on the parent type.
 		ListBuffer<JCExpression> typeParamsForBuilderParameter = getTypeParamExpressions(job.typeParams, maker, job.sourceNode);
-		// Now add the <?, ?>.
-		JCWildcard wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);
-		typeParamsForBuilderParameter.append(wildcard);
-		wildcard = maker.Wildcard(maker.TypeBoundKind(BoundKind.UNBOUND), null);
-		typeParamsForBuilderParameter.append(wildcard);
+		// Add the class and builder generic type parameters.
+		typeParamsForBuilderParameter.append(maker.Ident(job.toName("C")));
+		typeParamsForBuilderParameter.append(maker.Ident(job.toName("B")));
 		JCTypeApply paramType = maker.TypeApply(namePlusTypeParamsToTypeReference(maker, job.parentType, job.getBuilderClassName(), false, List.<JCTypeParameter>nil()), typeParamsForBuilderParameter.toList());
 		JCVariableDecl param = maker.VarDef(maker.Modifiers(flags), builderVariableName, paramType, null);
 		params.append(param);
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
### Base Commit: f090e50d0d5d75c121b6170927b1e776160eb37d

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




### Deterministic Static Analysis Facts (SootUp Bytecode Extractor):
=== CLASS HIERARCHY FACT ===
Target: lombok.javac.JavacAnnotationHandler
Method Override Filter: info

Superclasses:
 - java.lang.Object

Subclasses:
 (Found 39 subclasses across 29 declaring files/containers; 0 declaring info):
 Declaring outer files/classes: lombok.javac.handlers.HandleAccessors, lombok.javac.handlers.HandleBuilder, lombok.javac.handlers.HandleBuilderDefault, lombok.javac.handlers.HandleBuilderDefaultRemove, lombok.javac.handlers.HandleBuilderRemove, lombok.javac.handlers.HandleCleanup, lombok.javac.handlers.HandleConstructor, lombok.javac.handlers.HandleData, lombok.javac.handlers.HandleDelegate, lombok.javac.handlers.HandleEqualsAndHashCode, lombok.javac.handlers.HandleExtensionMethod, lombok.javac.handlers.HandleFieldNameConstants, lombok.javac.handlers.HandleGetter, lombok.javac.handlers.HandleHelper, lombok.javac.handlers.HandleJacksonized, ... (+14 more)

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
Method Override Filter: info

Superclasses:
 - java.lang.Object

Subclasses:
 (Found 36 subclasses across 26 declaring files/containers; 0 declaring info):
 Declaring outer files/classes: lombok.eclipse.handlers.HandleAccessors, lombok.eclipse.handlers.HandleBuilder, lombok.eclipse.handlers.HandleBuilderDefault, lombok.eclipse.handlers.HandleCleanup, lombok.eclipse.handlers.HandleConstructor, lombok.eclipse.handlers.HandleData, lombok.eclipse.handlers.HandleDelegate, lombok.eclipse.handlers.HandleEqualsAndHashCode, lombok.eclipse.handlers.HandleExtensionMethod, lombok.eclipse.handlers.HandleFieldNameConstants, lombok.eclipse.handlers.HandleGetter, lombok.eclipse.handlers.HandleHelper, lombok.eclipse.handlers.HandleJacksonized, lombok.eclipse.handlers.HandleLog, lombok.eclipse.handlers.HandleNonNull, ... (+11 more)

 [Declared in file/class: lombok.eclipse.handlers.HandleAccessors] (1 subclasses):
   - lombok.eclipse.handlers.HandleAccessors

 [Declared in file/class: lombok.eclipse.handlers.HandleBuilder] (1 subclasses):
  ... (truncated for budget)

=== INVOCATION SITE FACT ===
Target Method: *.info
Total Matches: 5 across 2 declaring files/containers
Containers summary: lombok.core.debug.HistogramTracker (3), lombok.core.debug.ProblemReporter (2)
Container sites overview:
 - lombok.core.debug.HistogramTracker: printInit:40, printInit:43, printReport:129 [ProblemReporter.info]
 - lombok.core.debug.ProblemReporter: info:37, info:40 [ProblemReporter$ErrorLogger.info]

--- Container: lombok.core.debug.HistogramTracker (3 matches) ---
Match Found:
 - Invokes: <lombok.core.debug.ProblemReporter: void info(java.lang.String,java.lang.Throwable)>
 - Enclosing Method: <lombok.core.debug.HistogramTracker: void printInit()>
 - Source Line: 40
 - Jimple Stmt: staticinvoke <lombok.core.debug.ProblemReporter: void info(java.lang.String,java.lang.Throwable)>("Initialized histogram", null)

Match Found:
 - Invokes: <lombok.core.debug.ProblemReporter: void info(java.lang.String,java.lang.Throwable)>
 - Enclosing Method: <lombok.core.debug.HistogramTracker: void printInit()>
 - Source Line: 43
 - Jimple Stmt: staticinvoke <lombok.core.debug.ProblemReporter: void info(java.lang.String,java.lang.Throwable)>($stack8, null)

Match Found:
 - Invokes: <lombok.core.debug.ProblemReporter: void info(java.lang.String,java.lang.Throwable)>
 - Enclosing Method: <lombok.core.debug.HistogramTracker: void printReport(int,long[])>
  ... (truncated for conciseness)

=== INVOCATION SITE FACT ===
Target Method: lombok.core.debug.HistogramTracker.end
Total Matches: 5 across 2 declaring files/containers
Containers summary: lombok.core.AST (4), lombok.eclipse.TransformEclipseAST (1)
Container sites overview:
 - lombok.core.AST: readConfigurationOr:454, readConfiguration:441 [HistogramTracker.end]
 - lombok.eclipse.TransformEclipseAST: transform:184 [HistogramTracker.end]

--- Container: lombok.core.AST (4 matches) ---
Match Found:
 - Invokes: <lombok.core.debug.HistogramTracker: void end(long)>
 - Enclosing Method: <lombok.core.AST: java.lang.Object readConfigurationOr(lombok.core.configuration.ConfigurationKey,java.lang.Object)>
 - Source Line: 454
 - Jimple Stmt: virtualinvoke $stack14.<lombok.core.debug.HistogramTracker: void end(long)>(start)

Match Found:
 - Invokes: <lombok.core.debug.HistogramTracker: void end(long)>
 - Enclosing Method: <lombok.core.AST: java.lang.Object readConfigurationOr(lombok.core.configuration.ConfigurationKey,java.lang.Object)>
 - Source Line: 454
 - Jimple Stmt: virtualinvoke $stack11.<lombok.core.debug.HistogramTracker: void end(long)>(start)
  ... (truncated for conciseness)

=== INVOCATION SITE FACT ===
Target Method: lombok.core.debug.HistogramTracker.printInit
Total Matches: 2 across 1 declaring files/containers
Containers summary: lombok.core.debug.HistogramTracker (2)
Container sites overview:
 - lombok.core.debug.HistogramTracker: <init>:35, <init>:29 [HistogramTracker.printInit]

--- Container: lombok.core.debug.HistogramTracker (2 matches) ---
Match Found:
 - Invokes: <lombok.core.debug.HistogramTracker: void printInit()>
 - Enclosing Method: <lombok.core.debug.HistogramTracker: void <init>(java.lang.String,java.io.PrintStream)>
 - Source Line: 35
 - Jimple Stmt: specialinvoke this.<lombok.core.debug.HistogramTracker: void printInit()>()

Match Found:
 - Invokes: <lombok.core.debug.HistogramTracker: void printInit()>
 - Enclosing Method: <lombok.core.debug.HistogramTracker: void <init>(java.lang.String)>
 - Source Line: 29
 - Jimple Stmt: specialinvoke this.<lombok.core.debug.HistogramTracker: void printInit()>()

=== INVOCATION SITE FACT ===
Target Method: lombok.core.debug.HistogramTracker.printReport
Total Matches: 2 across 1 declaring files/containers
Containers summary: lombok.core.debug.HistogramTracker (2)
Container sites overview:
 - lombok.core.debug.HistogramTracker: end:71, access$1:91 [HistogramTracker.printReport]

--- Container: lombok.core.debug.HistogramTracker (2 matches) ---
Match Found:
 - Invokes: <lombok.core.debug.HistogramTracker: void printReport(int,long[])>
 - Enclosing Method: <lombok.core.debug.HistogramTracker: void end(long)>
 - Source Line: 71
 - Jimple Stmt: specialinvoke this.<lombok.core.debug.HistogramTracker: void printReport(int,long[])>($stack37, bars)

Match Found:
 - Invokes: <lombok.core.debug.HistogramTracker: void printReport(int,long[])>
 - Enclosing Method: <lombok.core.debug.HistogramTracker: void access$1(lombok.core.debug.HistogramTracker,int,long[])>
 - Source Line: 91
 - Jimple Stmt: specialinvoke l0.<lombok.core.debug.HistogramTracker: void printReport(int,long[])>(l1, l2)

=== INVOCATION SITE FACT ===
Target Method: lombok.core.debug.ProblemReporter.info
Total Matches: 3 across 1 declaring files/containers
Containers summary: lombok.core.debug.HistogramTracker (3)
Container sites overview:
 - lombok.core.debug.HistogramTracker: printInit:40, printInit:43, printReport:129 [ProblemReporter.info]

--- Container: lombok.core.debug.HistogramTracker (3 matches) ---
Match Found:
 - Invokes: <lombok.core.debug.ProblemReporter: void info(java.lang.String,java.lang.Throwable)>
 - Enclosing Method: <lombok.core.debug.HistogramTracker: void printInit()>
 - Source Line: 40
 - Jimple Stmt: staticinvoke <lombok.core.debug.ProblemReporter: void info(java.lang.String,java.lang.Throwable)>("Initialized histogram", null)

Match Found:
 - Invokes: <lombok.core.debug.ProblemReporter: void info(java.lang.String,java.lang.Throwable)>
 - Enclosing Method: <lombok.core.debug.HistogramTracker: void printInit()>
 - Source Line: 43
 - Jimple Stmt: staticinvoke <lombok.core.debug.ProblemReporter: void info(java.lang.String,java.lang.Throwable)>($stack8, null)

  ... (truncated for conciseness)

=== ALLOCATION SITE FACT ===
Target Class: lombok.javac.handlers.HandleGetter
Total Matches: 4 across 4 declaring files/containers
Containers summary: lombok.eclipse.handlers.HandleData (1), lombok.eclipse.handlers.HandleValue (1), lombok.javac.handlers.HandleData (1), lombok.javac.handlers.HandleValue (1)
Container sites overview:
 - lombok.eclipse.handlers.HandleData: <init>:45 [new HandleGetter]
 - lombok.eclipse.handlers.HandleValue: <init>:51 [new HandleGetter]
 - lombok.javac.handlers.HandleData: <init>:44 [new HandleGetter]
 - lombok.javac.handlers.HandleValue: <init>:52 [new HandleGetter]

--- Container: lombok.eclipse.handlers.HandleData (1 matches) ---
Match Found:
 - Allocates: lombok.eclipse.handlers.HandleGetter
 - Enclosing Method: <lombok.eclipse.handlers.HandleData: void <init>()>
 - Source Line: 45
 - Jimple Stmt: $stack1 = new lombok.eclipse.handlers.HandleGetter
  ... (truncated for conciseness)

=== CLASS HIERARCHY FACT ===
Target: lombok.javac.handlers.HandleSuperBuilder
Method Override Filter: info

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
