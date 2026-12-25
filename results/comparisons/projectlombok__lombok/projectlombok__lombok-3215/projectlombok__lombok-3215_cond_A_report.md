# Fault Localization Report: `projectlombok__lombok-3215`

**Condition:** A  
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
| Min Line Proximity | 466.0 lines |
| All Files + Fault Region (Method or ≤25L) | ❌ No |

### File Identification Details
- **Gold Files (2):** `src/core/lombok/eclipse/handlers/HandleSuperBuilder.java, src/core/lombok/javac/handlers/HandleSuperBuilder.java`
- **Predicted Files (1):** `src/core/lombok/javac/handlers/HandleSuperBuilder.java`
- **Matched Files (1):** `src/core/lombok/javac/handlers/HandleSuperBuilder.java`

## RQ2: Efficiency & Cost
| Metric | Value |
| :--- | :--- |
| Tool Calls Count | 17 (17 Source, 0 SootUp MCP) |
| Prompt Tokens | 252407 |
| Completion Tokens | 5482 |
| Total Tokens | 257889 |
| Execution Latency | 159.79s |

## RQ1b: Downstream Patch Synthesis & SWE-bench Verification
| Metric | Value |
| :--- | :--- |
| Patch Generated | ✅ Yes (10 attempt(s)) |
| Container Compile / Style Check | ❌ Failed |
| Verification Attempts | 3 (feedback: `sanitized`) |
| Initial SWE-bench Resolved (Pass@1) | ❌ No (0/0 F2P) |
| Patch Applied cleanly | ❌ No |
| FAIL_TO_PASS | 0/0 |
| PASS_TO_PASS | 0/0 (none in task) |
| SWE-bench Resolved | ❌ No |
| Resolution Notes | Patch failed to apply cleanly |
| Repair Tokens | 99200 |
| Repair Latency | 587.31s |
| Verification Latency | 116.81s |

## Step-by-Step Tool Execution Trace
| Step | Tool Type | Tool Name | Arguments | Output Preview |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Source Tool | `search_source_code` | `{"query": "SuperBuilder", "path": "", "file_pattern": "*.java", "max_results"...` | === Search Results for 'SuperBuilder' (20 matches) === src/core/lombok/ConfigurationKeys.java:668... |
| 2 | Source Tool | `search_source_code` | `{"query": "HandleSuperBuilder", "path": "", "file_pattern": "*.java", "max_re...` | === Search Results for 'HandleSuperBuilder' (3 matches) === src/core/lombok/javac/handlers/Handle... |
| 3 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "star...` | === File: src/core/lombok/javac/handlers/HandleSuperBuilder.java (Lines 1-250 of 1142) ===    1 \... |
| 4 | Source Tool | `search_source_code` | `{"query": "$fillValuesFrom", "path": "src/core/lombok/javac/handlers", "file_...` | === Search Results for '$fillValuesFrom' (11 matches) === src/core/lombok/javac/handlers/HandleSu... |
| 5 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "star...` | === File: src/core/lombok/javac/handlers/HandleSuperBuilder.java (Lines 600-720 of 1142) ===  600... |
| 6 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "star...` | === File: src/core/lombok/javac/handlers/HandleSuperBuilder.java (Lines 720-860 of 1142) ===  720... |
| 7 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "star...` | === File: src/core/lombok/javac/handlers/HandleSuperBuilder.java (Lines 860-960 of 1142) ===  860... |
| 8 | Source Tool | `search_source_code` | `{"query": "constructor", "path": "src/core/lombok/javac/handlers/HandleSuperB...` | === Search Results for 'constructor' (19 matches) === src/core/lombok/javac/handlers/HandleSuperB... |
| 9 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "star...` | === File: src/core/lombok/javac/handlers/HandleSuperBuilder.java (Lines 380-440 of 1142) ===  380... |
| 10 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "star...` | === File: src/core/lombok/javac/handlers/HandleSuperBuilder.java (Lines 520-600 of 1142) ===  520... |
| 11 | Source Tool | `search_source_code` | `{"query": "superclassBuilderClass", "path": "src/core/lombok/javac/handlers/H...` | === Search Results for 'superclassBuilderClass' (14 matches) === src/core/lombok/javac/handlers/H... |
| 12 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "star...` | === File: src/core/lombok/javac/handlers/HandleSuperBuilder.java (Lines 240-320 of 1142) ===  240... |
| 13 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "star...` | === File: src/core/lombok/javac/handlers/HandleSuperBuilder.java (Lines 440-540 of 1142) ===  440... |
| 14 | Source Tool | `search_source_code` | `{"query": "replaceBuilderClassName", "path": "src/core/lombok/javac/handlers"...` | === Search Results for 'replaceBuilderClassName' (9 matches) === src/core/lombok/javac/handlers/H... |
| 15 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleBuilder.java", "start_lin...` | === File: src/core/lombok/javac/handlers/HandleBuilder.java (Lines 140-200 of 1023) ===  140 \| 	... |
| 16 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "star...` | === File: src/core/lombok/javac/handlers/HandleSuperBuilder.java (Lines 1100-1130 of 1142) === 11... |
| 17 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "star...` | === File: src/core/lombok/javac/handlers/HandleSuperBuilder.java (Lines 1130-1142 of 1142) === 11... |

## LLM Model Final Diagnosis
```json
The constructorExists checks for a constructor with parameter type name matching builderClassName + "<?, ?>". For B, builderClassName is BBuilder. So it looks for BBuilder<?, ?>. That's fine.

Now the bug: When subclass A extends B, the generated constructor for B may be considered already existing because B already has a constructor with BBuilder<?,?>? No.

But the error is that B's constructor with A.ABuilder is undefined, meaning the generated code for subclass's constructor calls super(builder) where builder is of type A.ABuilder<?,?>, but B does not have a constructor that takes that type. The super call is compiled as a call to B's constructor with argument type A.ABuilder<?,?>. Since B has a constructor with BBuilder<?,?>, the compiler should consider it applicable via inheritance conversion. However maybe due to type erasure, the parameter type is not generic but raw? Actually BBuilder<?,?> is a parameterized type; A.ABuilder<?,?> is not a subtype because they are different generic types, even though A.ABuilder extends BBuilder. In Java, a subclass of a generic class with its own type arguments is not a subtype of the generic supertype with wildcards? Example: class Super<T> {} class Sub extends Super<String> {} Then Sub is a subtype of Super<String>, but not of Super<?>? Actually Sub is a subtype of Super<String>, which is a subtype of Super<?> (since wildcard can capture any). So Sub is a subtype of Super<?>. So should be okay.

But maybe the generated super call uses raw type A.ABuilder (without type args) causing mismatch? The param type of super constructor is BBuilder<?,?>, but the argument type is A.ABuilder (raw) which is not convertible? Not.

Given time, maybe the root cause is that the constructorExists check uses builderClassName + "<?, ?>", but when builderClassName contains a dot (i.e., fully qualified name) it may not match. However not relevant.

The bug likely is that generateBuilderBasedConstructor always adds super call when callBuilderBasedSuperConstructor true, but does not adjust the parameter type of super call to match the superclass's builder type; it passes the same builder variable (of subclass builder type) which may not be assignable due to generic type mismatch. The fix would be to cast or use appropriate type. The root cause: super constructor expects a builder of the superclass type, but the generated code passes the subclass builder directly without casting, leading to compilation error when the superclass name collides with builder class name (maybe due to type inference). So the bug is in generateBuilderBasedConstructor: the super call should pass the builder variable cast to the appropriate superclass builder type, but currently passes as is.

Thus the faulty lines are around 579-585 where super call is added. The bug is that it uses builderVariableName directly, not casting to the appropriate type.

Therefore we localize file src/core/lombok/javac/handlers/HandleSuperBuilder.java lines 579-585.

Also maybe need to adjust type of parameter in super call generation. So root cause explanation accordingly.

Now produce JSON.
{
  "localized_files": ["src/core/lombok/javac/handlers/HandleSuperBuilder.java"],
  "localized_classes": ["lombok.javac.handlers.HandleSuperBuilder"],
  "localized_methods": ["lombok.javac.handlers.HandleSuperBuilder.generateBuilderBasedConstructor"],
  "localized_lines": {
    "src/core/lombok/javac/handlers/HandleSuperBuilder.java": [579, 585]
  },
  "root_cause_explanation": "When a class annotated with @SuperBuilder extends another @SuperBuilder class, `generateBuilderBasedConstructor` creates the subclass constructor that takes the subclass's builder type as its sole parameter. If the subclass has a super‑builder, the method adds a `super(builder)` call (lines 579‑585) using the same builder variable. The generated super call passes an instance of the subclass's builder (`A.ABuilder<?,?>`) to the superclass constructor, which expects a parameter of the superclass's builder type (`B.BBuilder<?,?>`). Because the code does not cast or otherwise convert the builder argument to the superclass builder type, the Java compiler cannot find a matching constructor in the superclass, resulting in the error \"The constructor B(A.ABuilder<?,?>) is undefined\". The bug is the unconditional use of the subclass builder variable in the super‑constructor call without adapting its type to the expected superclass builder type."
}
```

## Stage-2 Repair Attempts
| Attempt | Verification Round | Status | Compile Check | Tokens | Latency |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 1 | `no_search_match` | Not run | 7766 | 65.65s |
| 2 | 1 | `compile_failed` | ❌ Failed | 6945 | 45.06s |
| 3 | 1 | `compile_failed` | ❌ Failed | 9437 | 81.21s |
| 4 | 1 | `compile_failed` | ❌ Failed | 11959 | 124.37s |
| 5 | 2 | `compile_failed` | ❌ Failed | 8646 | 39.41s |
| 6 | 2 | `compile_failed` | ❌ Failed | 9695 | 46.67s |
| 7 | 2 | `compile_failed` | ❌ Failed | 10402 | 46.51s |
| 8 | 3 | `compile_failed` | ❌ Failed | 11626 | 60.12s |
| 9 | 3 | `compile_failed` | ❌ Failed | 11242 | 43.61s |
| 10 | 3 | `compile_failed` | ❌ Failed | 11482 | 34.55s |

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

### Repair Attempt 1 (`no_search_match`)
- **Warnings:** Search block not matched in src/core/lombok/javac/handlers/HandleSuperBuilder.java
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




### Stage-1 Fault Localization (Condition A):
- Localized files: ['src/core/lombok/javac/handlers/HandleSuperBuilder.java']
- Localized methods: ['lombok.javac.handlers.HandleSuperBuilder.generateBuilderBasedConstructor']
- Diagnosis summary: When a class annotated with @SuperBuilder extends another @SuperBuilder class, `generateBuilderBasedConstructor` creates the subclass constructor that takes the subclass's builder type as its sole parameter. If the subclass has a super‑builder, the method adds a `super(builder)` call (lines 579‑585) using the same builder variable. The generated super call passes an instance of the subclass's builder (`A.ABuilder<?,?>`) to the superclass constructor, which expects a parameter of the superclass's builder type (`B.BBuilder<?,?>`). Because the code does not cast or otherwise convert the builder argument to the superclass builder type, the Java compiler cannot find a matching constructor in the superclass, resulting in the error \

### Source Code (strictly scoped to localized files):
### File: `src/core/lombok/javac/handlers/HandleSuperBuilder.java` (localized lines: [579, 585])
Localized line anchors:
- Line 579: `if (callBuilderBasedSuperConstructor) {`
- Line 585: `}`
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

// --- Lines 469-695 ---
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
			body.append(maker.Exec(callToSuper));
		}
		
		// Call the builder implemention's helper method that actually fills the values from the instance.
		JCExpression ref = namePlusTypeParamsToTypeReference(maker, job.parentType, job.getBuilderClassName(), false, List.<JCTypeParameter>nil());
		JCMethodInvocation callStaticFillValuesMethod = maker.Apply(List.<JCExpression>nil(),
			maker.Select(ref, job.toName(STATIC_FILL_VALUES_METHOD_NAME)),
			List.<JCExpression>of(maker.Ident(job.toName(INSTANCE_VARIABLE_NAME)), maker.Ident(job.toName("this"))));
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
      "search": "if (callBuilderBasedSuperConstructor) {\n            // The first statement must be the call to the super constructor.\n            JCMethodInvocation callToSuperConstructor = maker.Apply(List.<JCExpression>nil(\n                    ),\n                    maker.Ident(job.toName(\"super\")),\n                    List.<JCExpression>of(maker.Ident(builderVariableName)));\n            statements.prepend(maker.Exec(callToSuperConstructor));\n        }",
      "replace": "if (callBuilderBasedSuperConstructor) {\n            // The first statement must be the call to the super constructor.\n            // Cast the builder to the appropriate super‑builder type so that it matches the generated super constructor signature.\n            JCExpression superBuilderType = maker.TypeApply(\n                    namePlusTypeParamsToTypeReference(maker, job.parentType, job.getSuperBuilderClassName(), false, List.<JCTypeParameter>nil()),\n                    typeParamsForBuilderParameter.toList());\n            JCExpression castedBuilder = maker.TypeCast(superBuilderType, maker.Ident(builderVariableName));\n            JCMethodInvocation callToSuperConstructor = maker.Apply(List.<JCExpression>nil(),\n                    maker.Ident(job.toName(\"super\")),\n                    List.<JCExpression>of(castedBuilder));\n            statements.prepend(maker.Exec(callToSuperConstructor));\n        }"
    }
  ]
}
```
</details>

### Repair Attempt 2 (`compile_failed`)
<details>
<summary><b>Attempt 2: User Prompt</b></summary>

```text
One or more of your `search` blocks did not match verbatim. Unmatched edit warnings: Search block not matched in src/core/lombok/javac/handlers/HandleSuperBuilder.java. Every `search` block MUST match verbatim against the ORIGINAL unpatched `base_commit` file contents provided above (NOT against your previous patches). Return a complete updated JSON `edits` list.
```
</details>

<details>
<summary><b>Attempt 2: Raw LLM Response</b></summary>

```text
{
  "edits": [
    {
      "file": "src/core/lombok/javac/handlers/HandleSuperBuilder.java",
      "search": "\t\tif (callBuilderBasedSuperConstructor) {\n\t\t\t// The first statement must be the call to the super constructor.\n\t\t\tJCMethodInvocation callToSuperConstructor = maker.Apply(List.<JCExpression>nil(),\n\t\t\t\t\tmaker.Ident(job.toName(\"super\")),\n\t\t\t\tList.<JCExpression>of(maker.Ident(builderVariableName)));\n\t\t\tstatements.prepend(maker.Exec(callToSuperConstructor));\n\t\t}",
      "replace": "\t\tif (callBuilderBasedSuperConstructor) {\n\t\t\t// The first statement must be the call to the super constructor.\n\t\t\t// Cast the builder to the appropriate super‑builder type so that it matches the generated super constructor signature.\n\t\t\tJCExpression superBuilderType = maker.TypeApply(\n\t\t\t\t\tnamePlusTypeParamsToTypeReference(maker, job.parentType, job.getSuperBuilderClassName(), false, List.<JCTypeParameter>nil()),\n\t\t\t\t\ttypeParamsForBuilderParameter.toList());\n\t\t\tJCExpression castedBuilder = maker.TypeCast(superBuilderType, maker.Ident(builderVariableName));\n\t\t\tJCMethodInvocation callToSuperConstructor = maker.Apply(List.<JCExpression>nil(),\n\t\t\t\t\tmaker.Ident(job.toName(\"super\")),\n\t\t\t\t\tList.<JCExpression>of(castedBuilder));\n\t\t\tstatements.prepend(maker.Exec(callToSuperConstructor));\n\t\t}"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 2: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 7418ac8..8a0e2be 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -578,9 +578,14 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		
 		if (callBuilderBasedSuperConstructor) {
 			// The first statement must be the call to the super constructor.
+			// Cast the builder to the appropriate super‑builder type so that it matches the generated super constructor signature.
+			JCExpression superBuilderType = maker.TypeApply(
+					namePlusTypeParamsToTypeReference(maker, job.parentType, job.getSuperBuilderClassName(), false, List.<JCTypeParameter>nil()),
+					typeParamsForBuilderParameter.toList());
+			JCExpression castedBuilder = maker.TypeCast(superBuilderType, maker.Ident(builderVariableName));
 			JCMethodInvocation callToSuperConstructor = maker.Apply(List.<JCExpression>nil(),
 					maker.Ident(job.toName("super")),
-					List.<JCExpression>of(maker.Ident(builderVariableName)));
+					List.<JCExpression>of(castedBuilder));
 			statements.prepend(maker.Exec(callToSuperConstructor));
 		}
```
</details>

<details>
<summary><b>Attempt 2: Compile / Test Error</b></summary>

```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 583)
					namePlusTypeParamsToTypeReference(maker, job.parentType, job.getSuperBuilderClassName(), false, List.<JCTypeParameter>nil()),
					                                                             ^^^^^^^^^^^^^^^^^^^^^^^^
The method getSuperBuilderClassName() is undefined for the type HandleSuperBuilder.SuperBuilderJob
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
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 583)
					namePlusTypeParamsToTypeReference(maker, job.parentType, job.getSuperBuilderClassName(), false, List.<JCTypeParameter>nil()),
					                                                             ^^^^^^^^^^^^^^^^^^^^^^^^
The method getSuperBuilderClassName() is undefined for the type HandleSuperBuilder.SuperBuilderJob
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
      "search": "\t\tif (callBuilderBasedSuperConstructor) {\n\t\t\t// The first statement must be the call to the super constructor.\n\t\t\tJCMethodInvocation callToSuperConstructor = maker.Apply(List.<JCExpression>nil(),\n\t\t\t\t\tmaker.Ident(job.toName(\"super\")),\n\t\t\t\tList.<JCExpression>of(maker.Ident(builderVariableName)));\n\t\t\tstatements.prepend(maker.Exec(callToSuperConstructor));\n\t\t}",
      "replace": "\t\tif (callBuilderBasedSuperConstructor) {\n\t\t\t// The first statement must be the call to the super constructor.\n\t\t\t// Cast the builder to the appropriate super‑builder type so that it matches the generated super constructor signature.\n\t\t\tJCExpression superBuilderType = maker.TypeApply(\n\t\t\t\t\tnamePlusTypeParamsToTypeReference(maker, job.parentType, job.toName(job.superBuilderClassName), false, List.<JCTypeParameter>nil()),\n\t\t\t\t\ttypeParamsForBuilderParameter.toList());\n\t\t\tJCExpression castedBuilder = maker.TypeCast(superBuilderType, maker.Ident(builderVariableName));\n\t\t\tJCMethodInvocation callToSuperConstructor = maker.Apply(List.<JCExpression>nil(),\n\t\t\t\t\tmaker.Ident(job.toName(\"super\")),\n\t\t\t\t\tList.<JCExpression>of(castedBuilder));\n\t\t\tstatements.prepend(maker.Exec(callToSuperConstructor));\n\t\t}"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 3: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 7418ac8..742266d 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -578,9 +578,14 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		
 		if (callBuilderBasedSuperConstructor) {
 			// The first statement must be the call to the super constructor.
+			// Cast the builder to the appropriate super‑builder type so that it matches the generated super constructor signature.
+			JCExpression superBuilderType = maker.TypeApply(
+					namePlusTypeParamsToTypeReference(maker, job.parentType, job.toName(job.superBuilderClassName), false, List.<JCTypeParameter>nil()),
+					typeParamsForBuilderParameter.toList());
+			JCExpression castedBuilder = maker.TypeCast(superBuilderType, maker.Ident(builderVariableName));
 			JCMethodInvocation callToSuperConstructor = maker.Apply(List.<JCExpression>nil(),
 					maker.Ident(job.toName("super")),
-					List.<JCExpression>of(maker.Ident(builderVariableName)));
+					List.<JCExpression>of(castedBuilder));
 			statements.prepend(maker.Exec(callToSuperConstructor));
 		}
```
</details>

<details>
<summary><b>Attempt 3: Compile / Test Error</b></summary>

```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 583)
					namePlusTypeParamsToTypeReference(maker, job.parentType, job.toName(job.superBuilderClassName), false, List.<JCTypeParameter>nil()),
					                                                                        ^^^^^^^^^^^^^^^^^^^^^
superBuilderClassName cannot be resolved or is not a field
----------
```
</details>

### Repair Attempt 4 (`compile_failed`)
<details>
<summary><b>Attempt 4: User Prompt</b></summary>

```text
Your patch failed repository compilation / Checkstyle verification inside the target build environment.
Build error output:
```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 583)
					namePlusTypeParamsToTypeReference(maker, job.parentType, job.toName(job.superBuilderClassName), false, List.<JCTypeParameter>nil()),
					                                                                        ^^^^^^^^^^^^^^^^^^^^^
superBuilderClassName cannot be resolved or is not a field
----------

```
Fix all compiler, API, and Checkstyle issues while editing ONLY the localized files, and return a complete updated JSON `edits` list against the original unpatched file contents.
```
</details>

<details>
<summary><b>Attempt 4: Raw LLM Response</b></summary>

```text
{
  "edits": [
    {
      "file": "src/core/lombok/javac/handlers/HandleSuperBuilder.java",
      "search": "\t\tif (callBuilderBasedSuperConstructor) {\n\t\t\t// The first statement must be the call to the super constructor.\n\t\t\tJCMethodInvocation callToSuperConstructor = maker.Apply(List.<JCExpression>nil(),\n\t\t\t\t\tmaker.Ident(job.toName(\"super\")),\n\t\t\t\tList.<JCExpression>of(maker.Ident(builderVariableName)));\n\t\t\tstatements.prepend(maker.Exec(callToSuperConstructor));\n\t\t}",
      "replace": "\t\tif (callBuilderBasedSuperConstructor) {\n\t\t\t// The first statement must be the call to the super constructor.\n\t\t\t// Cast the builder to the appropriate super‑builder type so that it matches the generated super constructor signature.\n\t\t\tJCExpression superBuilderType = maker.TypeApply(\n\t\t\t\t\tnamePlusTypeParamsToTypeReference(maker, job.parentType, job.superBuilderClassName, false, List.<JCTypeParameter>nil()),\n\t\t\t\t\ttypeParamsForBuilderParameter.toList());\n\t\t\tJCExpression castedBuilder = maker.TypeCast(superBuilderType, maker.Ident(builderVariableName));\n\t\t\tJCMethodInvocation callToSuperConstructor = maker.Apply(List.<JCExpression>nil(),\n\t\t\t\t\tmaker.Ident(job.toName(\"super\")),\n\t\t\t\t\tList.<JCExpression>of(castedBuilder));\n\t\t\tstatements.prepend(maker.Exec(callToSuperConstructor));\n\t\t}"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 4: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 7418ac8..f3ea390 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -578,9 +578,14 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		
 		if (callBuilderBasedSuperConstructor) {
 			// The first statement must be the call to the super constructor.
+			// Cast the builder to the appropriate super‑builder type so that it matches the generated super constructor signature.
+			JCExpression superBuilderType = maker.TypeApply(
+					namePlusTypeParamsToTypeReference(maker, job.parentType, job.superBuilderClassName, false, List.<JCTypeParameter>nil()),
+					typeParamsForBuilderParameter.toList());
+			JCExpression castedBuilder = maker.TypeCast(superBuilderType, maker.Ident(builderVariableName));
 			JCMethodInvocation callToSuperConstructor = maker.Apply(List.<JCExpression>nil(),
 					maker.Ident(job.toName("super")),
-					List.<JCExpression>of(maker.Ident(builderVariableName)));
+					List.<JCExpression>of(castedBuilder));
 			statements.prepend(maker.Exec(callToSuperConstructor));
 		}
```
</details>

<details>
<summary><b>Attempt 4: Compile / Test Error</b></summary>

```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 583)
					namePlusTypeParamsToTypeReference(maker, job.parentType, job.superBuilderClassName, false, List.<JCTypeParameter>nil()),
					                                                             ^^^^^^^^^^^^^^^^^^^^^
superBuilderClassName cannot be resolved or is not a field
----------
```
</details>

### Repair Attempt 5 (`compile_failed`)
<details>
<summary><b>Attempt 5: User Prompt</b></summary>

```text
Your previous patch failed Stage-3 SWE-bench verification tests.
Previous patch that was evaluated:
```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 7418ac8..f3ea390 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -578,9 +578,14 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		
 		if (callBuilderBasedSuperConstructor) {
 			// The first statement must be the call to the super constructor.
+			// Cast the builder to the appropriate super‑builder type so that it matches the generated super constructor signature.
+			JCExpression superBuilderType = maker.TypeApply(
+					namePlusTypeParamsToTypeReference(maker, job.parentType, job.superBuilderClassName, false, List.<JCTypeParameter>nil()),
+					typeParamsForBuilderParameter.toList());
+			JCExpression castedBuilder = maker.TypeCast(superBuilderType, maker.Ident(builderVariableName));
 			JCMethodInvocation callToSuperConstructor = maker.Apply(List.<JCExpression>nil(),
 					maker.Ident(job.toName("super")),
-					List.<JCExpression>of(maker.Ident(builderVariableName)));
+					List.<JCExpression>of(castedBuilder));
 			statements.prepend(maker.Exec(callToSuperConstructor));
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
  1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 583)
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
      "search": "\t\tif (callBuilderBasedSuperConstructor) {\n\t\t\t// The first statement must be the call to the super constructor.\n\t\t\tJCMethodInvocation callToSuperConstructor = maker.Apply(List.<JCExpression>nil(),\n\t\t\t\t\tmaker.Ident(job.toName(\"super\")),\n\t\t\t\tList.<JCExpression>of(maker.Ident(builderVariableName)));\n\t\t\tstatements.prepend(maker.Exec(callToSuperConstructor));\n\t\t}",
      "replace": "\t\tif (callBuilderBasedSuperConstructor) {\n\t\t\t// The first statement must be the call to the super constructor.\n\t\t\t// Cast the builder to the appropriate super‑builder type so that it matches the generated super constructor signature.\n\t\t\tJCExpression superBuilderType = maker.TypeApply(\n\t\t\t\t\tnamePlusTypeParamsToTypeReference(maker, job.parentType, job.getSuperBuilderClassName(), false, List.<JCTypeParameter>nil()),\n\t\t\t\t\ttypeParamsForBuilderParameter.toList());\n\t\t\tJCExpression castedBuilder = maker.TypeCast(superBuilderType, maker.Ident(builderVariableName));\n\t\t\tJCMethodInvocation callToSuperConstructor = maker.Apply(List.<JCExpression>nil(),\n\t\t\t\t\tmaker.Ident(job.toName(\"super\")),\n\t\t\t\t\tList.<JCExpression>of(castedBuilder));\n\t\t\tstatements.prepend(maker.Exec(callToSuperConstructor));\n\t\t}"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 5: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 7418ac8..8a0e2be 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -578,9 +578,14 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		
 		if (callBuilderBasedSuperConstructor) {
 			// The first statement must be the call to the super constructor.
+			// Cast the builder to the appropriate super‑builder type so that it matches the generated super constructor signature.
+			JCExpression superBuilderType = maker.TypeApply(
+					namePlusTypeParamsToTypeReference(maker, job.parentType, job.getSuperBuilderClassName(), false, List.<JCTypeParameter>nil()),
+					typeParamsForBuilderParameter.toList());
+			JCExpression castedBuilder = maker.TypeCast(superBuilderType, maker.Ident(builderVariableName));
 			JCMethodInvocation callToSuperConstructor = maker.Apply(List.<JCExpression>nil(),
 					maker.Ident(job.toName("super")),
-					List.<JCExpression>of(maker.Ident(builderVariableName)));
+					List.<JCExpression>of(castedBuilder));
 			statements.prepend(maker.Exec(callToSuperConstructor));
 		}
```
</details>

<details>
<summary><b>Attempt 5: Compile / Test Error</b></summary>

```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 583)
					namePlusTypeParamsToTypeReference(maker, job.parentType, job.getSuperBuilderClassName(), false, List.<JCTypeParameter>nil()),
					                                                             ^^^^^^^^^^^^^^^^^^^^^^^^
The method getSuperBuilderClassName() is undefined for the type HandleSuperBuilder.SuperBuilderJob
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
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 583)
					namePlusTypeParamsToTypeReference(maker, job.parentType, job.getSuperBuilderClassName(), false, List.<JCTypeParameter>nil()),
					                                                             ^^^^^^^^^^^^^^^^^^^^^^^^
The method getSuperBuilderClassName() is undefined for the type HandleSuperBuilder.SuperBuilderJob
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
      "search": "\t\tif (callBuilderBasedSuperConstructor) {\n\t\t\t// The first statement must be the call to the super constructor.\n\t\t\tJCMethodInvocation callToSuperConstructor = maker.Apply(List.<JCExpression>nil(),\n\t\t\t\t\tmaker.Ident(job.toName(\"super\")),\n\t\t\t\tList.<JCExpression>of(maker.Ident(builderVariableName)));\n\t\t\tstatements.prepend(maker.Exec(callToSuperConstructor));\n\t\t}",
      "replace": "\t\tif (callBuilderBasedSuperConstructor) {\n\t\t\t// The first statement must be the call to the super constructor.\n\t\t\t// Cast the builder to the appropriate super‑builder type so that it matches the generated super constructor signature.\n\t\t\tJCExpression superBuilderType = maker.TypeApply(\n\t\t\t\t\tnamePlusTypeParamsToTypeReference(maker, job.parentType, job.superBuilderClassName, false, List.<JCTypeParameter>nil()),\n\t\t\t\t\ttypeParamsForBuilderParameter.toList());\n\t\t\tJCExpression castedBuilder = maker.TypeCast(superBuilderType, maker.Ident(builderVariableName));\n\t\t\tJCMethodInvocation callToSuperConstructor = maker.Apply(List.<JCExpression>nil(),\n\t\t\t\t\tmaker.Ident(job.toName(\"super\")),\n\t\t\t\t\tList.<JCExpression>of(castedBuilder));\n\t\t\tstatements.prepend(maker.Exec(callToSuperConstructor));\n\t\t}"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 6: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 7418ac8..f3ea390 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -578,9 +578,14 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		
 		if (callBuilderBasedSuperConstructor) {
 			// The first statement must be the call to the super constructor.
+			// Cast the builder to the appropriate super‑builder type so that it matches the generated super constructor signature.
+			JCExpression superBuilderType = maker.TypeApply(
+					namePlusTypeParamsToTypeReference(maker, job.parentType, job.superBuilderClassName, false, List.<JCTypeParameter>nil()),
+					typeParamsForBuilderParameter.toList());
+			JCExpression castedBuilder = maker.TypeCast(superBuilderType, maker.Ident(builderVariableName));
 			JCMethodInvocation callToSuperConstructor = maker.Apply(List.<JCExpression>nil(),
 					maker.Ident(job.toName("super")),
-					List.<JCExpression>of(maker.Ident(builderVariableName)));
+					List.<JCExpression>of(castedBuilder));
 			statements.prepend(maker.Exec(callToSuperConstructor));
 		}
```
</details>

<details>
<summary><b>Attempt 6: Compile / Test Error</b></summary>

```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 583)
					namePlusTypeParamsToTypeReference(maker, job.parentType, job.superBuilderClassName, false, List.<JCTypeParameter>nil()),
					                                                             ^^^^^^^^^^^^^^^^^^^^^
superBuilderClassName cannot be resolved or is not a field
----------
```
</details>

### Repair Attempt 7 (`compile_failed`)
<details>
<summary><b>Attempt 7: User Prompt</b></summary>

```text
Your patch failed repository compilation / Checkstyle verification inside the target build environment.
Build error output:
```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 583)
					namePlusTypeParamsToTypeReference(maker, job.parentType, job.superBuilderClassName, false, List.<JCTypeParameter>nil()),
					                                                             ^^^^^^^^^^^^^^^^^^^^^
superBuilderClassName cannot be resolved or is not a field
----------

```
Fix all compiler, API, and Checkstyle issues while editing ONLY the localized files, and return a complete updated JSON `edits` list against the original unpatched file contents.
```
</details>

<details>
<summary><b>Attempt 7: Raw LLM Response</b></summary>

```text
{
  "edits": [
    {
      "file": "src/core/lombok/javac/handlers/HandleSuperBuilder.java",
      "search": "\t\tif (callBuilderBasedSuperConstructor) {\n\t\t\t// The first statement must be the call to the super constructor.\n\t\t\tJCMethodInvocation callToSuperConstructor = maker.Apply(List.<JCExpression>nil(),\n\t\t\t\t\tmaker.Ident(job.toName(\"super\")),\n\t\t\t\tList.<JCExpression>of(maker.Ident(builderVariableName)));\n\t\t\tstatements.prepend(maker.Exec(callToSuperConstructor));\n\t\t}",
      "replace": "\t\tif (callBuilderBasedSuperConstructor) {\n\t\t\t// The first statement must be the call to the super constructor.\n\t\t\t// Cast the builder to the appropriate super‑builder type so that it matches the generated super constructor signature.\n\t\t\tJCExpression superBuilderType = maker.Ident(job.toName(job.superBuilderClassName));\n\t\t\tJCExpression castedBuilder = maker.TypeCast(superBuilderType, maker.Ident(builderVariableName));\n\t\t\tJCMethodInvocation callToSuperConstructor = maker.Apply(List.<JCExpression>nil(),\n\t\t\t\t\tmaker.Ident(job.toName(\"super\")),\n\t\t\t\t\tList.<JCExpression>of(castedBuilder));\n\t\t\tstatements.prepend(maker.Exec(callToSuperConstructor));\n\t\t}"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 7: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 7418ac8..3ac1312 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -578,9 +578,12 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		
 		if (callBuilderBasedSuperConstructor) {
 			// The first statement must be the call to the super constructor.
+			// Cast the builder to the appropriate super‑builder type so that it matches the generated super constructor signature.
+			JCExpression superBuilderType = maker.Ident(job.toName(job.superBuilderClassName));
+			JCExpression castedBuilder = maker.TypeCast(superBuilderType, maker.Ident(builderVariableName));
 			JCMethodInvocation callToSuperConstructor = maker.Apply(List.<JCExpression>nil(),
 					maker.Ident(job.toName("super")),
-					List.<JCExpression>of(maker.Ident(builderVariableName)));
+					List.<JCExpression>of(castedBuilder));
 			statements.prepend(maker.Exec(callToSuperConstructor));
 		}
```
</details>

<details>
<summary><b>Attempt 7: Compile / Test Error</b></summary>

```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 582)
			JCExpression superBuilderType = maker.Ident(job.toName(job.superBuilderClassName));
			                                                           ^^^^^^^^^^^^^^^^^^^^^
superBuilderClassName cannot be resolved or is not a field
----------
```
</details>

### Repair Attempt 8 (`compile_failed`)
<details>
<summary><b>Attempt 8: User Prompt</b></summary>

```text
Your previous patch failed Stage-3 SWE-bench verification tests.
Previous patch that was evaluated:
```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 7418ac8..3ac1312 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -578,9 +578,12 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		
 		if (callBuilderBasedSuperConstructor) {
 			// The first statement must be the call to the super constructor.
+			// Cast the builder to the appropriate super‑builder type so that it matches the generated super constructor signature.
+			JCExpression superBuilderType = maker.Ident(job.toName(job.superBuilderClassName));
+			JCExpression castedBuilder = maker.TypeCast(superBuilderType, maker.Ident(builderVariableName));
 			JCMethodInvocation callToSuperConstructor = maker.Apply(List.<JCExpression>nil(),
 					maker.Ident(job.toName("super")),
-					List.<JCExpression>of(maker.Ident(builderVariableName)));
+					List.<JCExpression>of(castedBuilder));
 			statements.prepend(maker.Exec(callToSuperConstructor));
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
  1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 582)
```
Carefully re-read the Issue Description and diagnose why your previous patch failed these tests.
Keep any edits from your previous patch that are still required, add/revise edits for the remaining issue, and return a COMPLETE updated JSON `edits` list whose `search` blocks match verbatim against the ORIGINAL unpatched `base_commit` file contents (NOT against your previous patch).
```
</details>

<details>
<summary><b>Attempt 8: Raw LLM Response</b></summary>

```text
{
  "edits": [
    {
      "file": "src/core/lombok/javac/handlers/HandleSuperBuilder.java",
      "search": "\t\tif (callBuilderBasedSuperConstructor) {\n\t\t\t// The first statement must be the call to the super constructor.\n\t\t\tJCMethodInvocation callToSuperConstructor = maker.Apply(List.<JCExpression>nil(),\n\t\t\t\t\tmaker.Ident(job.toName(\"super\")),\n\t\t\t\tList.<JCExpression>of(maker.Ident(builderVariableName)));\n\t\t\tstatements.prepend(maker.Exec(callToSuperConstructor));\n\t\t}",
      "replace": "\t\tif (callBuilderBasedSuperConstructor) {\n\t\t\t// The first statement must be the call to the super constructor.\n\t\t\t// Cast the builder to the raw super‑builder type so that it matches the generated super constructor signature.\n\t\t\tJCExpression superBuilderRawType = maker.Ident(job.toName(job.superBuilderClassName));\n\t\t\tJCExpression castedBuilder = maker.TypeCast(superBuilderRawType, maker.Ident(builderVariableName));\n\t\t\tJCMethodInvocation callToSuperConstructor = maker.Apply(List.<JCExpression>nil(),\n\t\t\t\t\tmaker.Ident(job.toName(\"super\")),\n\t\t\t\t\tList.<JCExpression>of(castedBuilder));\n\t\t\tstatements.prepend(maker.Exec(callToSuperConstructor));\n\t\t}"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 8: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 7418ac8..7485a87 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -578,9 +578,12 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		
 		if (callBuilderBasedSuperConstructor) {
 			// The first statement must be the call to the super constructor.
+			// Cast the builder to the raw super‑builder type so that it matches the generated super constructor signature.
+			JCExpression superBuilderRawType = maker.Ident(job.toName(job.superBuilderClassName));
+			JCExpression castedBuilder = maker.TypeCast(superBuilderRawType, maker.Ident(builderVariableName));
 			JCMethodInvocation callToSuperConstructor = maker.Apply(List.<JCExpression>nil(),
 					maker.Ident(job.toName("super")),
-					List.<JCExpression>of(maker.Ident(builderVariableName)));
+					List.<JCExpression>of(castedBuilder));
 			statements.prepend(maker.Exec(callToSuperConstructor));
 		}
```
</details>

<details>
<summary><b>Attempt 8: Compile / Test Error</b></summary>

```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 582)
			JCExpression superBuilderRawType = maker.Ident(job.toName(job.superBuilderClassName));
			                                                              ^^^^^^^^^^^^^^^^^^^^^
superBuilderClassName cannot be resolved or is not a field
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
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 582)
			JCExpression superBuilderRawType = maker.Ident(job.toName(job.superBuilderClassName));
			                                                              ^^^^^^^^^^^^^^^^^^^^^
superBuilderClassName cannot be resolved or is not a field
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
      "search": "\t\tif (callBuilderBasedSuperConstructor) {\n\t\t\t// The first statement must be the call to the super constructor.\n\t\t\tJCMethodInvocation callToSuperConstructor = maker.Apply(List.<JCExpression>nil(),\n\t\t\t\t\tmaker.Ident(job.toName(\"super\")),\n\t\t\t\tList.<JCExpression>of(maker.Ident(builderVariableName)));\n\t\t\tstatements.prepend(maker.Exec(callToSuperConstructor));\n\t\t}",
      "replace": "\t\tif (callBuilderBasedSuperConstructor) {\n\t\t\t// The first statement must be the call to the super constructor.\n\t\t\t// Cast the builder to the raw super‑builder type so that it matches the generated super constructor signature.\n\t\t\tJCExpression superBuilderRawType = maker.Ident(job.toName(job.getSuperBuilderClassName()));\n\t\t\tJCExpression castedBuilder = maker.TypeCast(superBuilderRawType, maker.Ident(builderVariableName));\n\t\t\tJCMethodInvocation callToSuperConstructor = maker.Apply(List.<JCExpression>nil(),\n\t\t\t\t\tmaker.Ident(job.toName(\"super\")),\n\t\t\t\t\tList.<JCExpression>of(castedBuilder));\n\t\t\tstatements.prepend(maker.Exec(callToSuperConstructor));\n\t\t}"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 9: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 7418ac8..885c0e8 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -578,9 +578,12 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		
 		if (callBuilderBasedSuperConstructor) {
 			// The first statement must be the call to the super constructor.
+			// Cast the builder to the raw super‑builder type so that it matches the generated super constructor signature.
+			JCExpression superBuilderRawType = maker.Ident(job.toName(job.getSuperBuilderClassName()));
+			JCExpression castedBuilder = maker.TypeCast(superBuilderRawType, maker.Ident(builderVariableName));
 			JCMethodInvocation callToSuperConstructor = maker.Apply(List.<JCExpression>nil(),
 					maker.Ident(job.toName("super")),
-					List.<JCExpression>of(maker.Ident(builderVariableName)));
+					List.<JCExpression>of(castedBuilder));
 			statements.prepend(maker.Exec(callToSuperConstructor));
 		}
```
</details>

<details>
<summary><b>Attempt 9: Compile / Test Error</b></summary>

```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 582)
			JCExpression superBuilderRawType = maker.Ident(job.toName(job.getSuperBuilderClassName()));
			                                                              ^^^^^^^^^^^^^^^^^^^^^^^^
The method getSuperBuilderClassName() is undefined for the type HandleSuperBuilder.SuperBuilderJob
----------
```
</details>

### Repair Attempt 10 (`compile_failed`)
<details>
<summary><b>Attempt 10: User Prompt</b></summary>

```text
Your patch failed repository compilation / Checkstyle verification inside the target build environment.
Build error output:
```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 582)
			JCExpression superBuilderRawType = maker.Ident(job.toName(job.getSuperBuilderClassName()));
			                                                              ^^^^^^^^^^^^^^^^^^^^^^^^
The method getSuperBuilderClassName() is undefined for the type HandleSuperBuilder.SuperBuilderJob
----------

```
Fix all compiler, API, and Checkstyle issues while editing ONLY the localized files, and return a complete updated JSON `edits` list against the original unpatched file contents.
```
</details>

<details>
<summary><b>Attempt 10: Raw LLM Response</b></summary>

```text
{
  "edits": [
    {
      "file": "src/core/lombok/javac/handlers/HandleSuperBuilder.java",
      "search": "\t\tif (callBuilderBasedSuperConstructor) {\n\t\t\t// The first statement must be the call to the super constructor.\n\t\t\tJCMethodInvocation callToSuperConstructor = maker.Apply(List.<JCExpression>nil(),\n\t\t\t\t\tmaker.Ident(job.toName(\"super\")),\n\t\t\t\tList.<JCExpression>of(maker.Ident(builderVariableName)));\n\t\t\tstatements.prepend(maker.Exec(callToSuperConstructor));\n\t\t}",
      "replace": "\t\tif (callBuilderBasedSuperConstructor) {\n\t\t\t// The first statement must be the call to the super constructor.\n\t\t\t// Cast the builder to the raw super‑builder type so that it matches the generated super constructor signature.\n\t\t\tJCExpression superBuilderRawType = maker.Ident(job.toName(job.getSuperBuilderClassName()));\n\t\t\tJCExpression castedBuilder = maker.TypeCast(superBuilderRawType, maker.Ident(builderVariableName));\n\t\t\tJCMethodInvocation callToSuperConstructor = maker.Apply(List.<JCExpression>nil(),\n\t\t\t\t\tmaker.Ident(job.toName(\"super\")),\n\t\t\t\t\tList.<JCExpression>of(castedBuilder));\n\t\t\tstatements.prepend(maker.Exec(callToSuperConstructor));\n\t\t}"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 10: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 7418ac8..885c0e8 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -578,9 +578,12 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		
 		if (callBuilderBasedSuperConstructor) {
 			// The first statement must be the call to the super constructor.
+			// Cast the builder to the raw super‑builder type so that it matches the generated super constructor signature.
+			JCExpression superBuilderRawType = maker.Ident(job.toName(job.getSuperBuilderClassName()));
+			JCExpression castedBuilder = maker.TypeCast(superBuilderRawType, maker.Ident(builderVariableName));
 			JCMethodInvocation callToSuperConstructor = maker.Apply(List.<JCExpression>nil(),
 					maker.Ident(job.toName("super")),
-					List.<JCExpression>of(maker.Ident(builderVariableName)));
+					List.<JCExpression>of(castedBuilder));
 			statements.prepend(maker.Exec(callToSuperConstructor));
 		}
```
</details>

<details>
<summary><b>Attempt 10: Compile / Test Error</b></summary>

```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 582)
			JCExpression superBuilderRawType = maker.Ident(job.toName(job.getSuperBuilderClassName()));
			                                                              ^^^^^^^^^^^^^^^^^^^^^^^^
The method getSuperBuilderClassName() is undefined for the type HandleSuperBuilder.SuperBuilderJob
----------
```
</details>

## Stage-3 Verification Attempts
| Verification Attempt | Feedback Mode | Applied | F2P | P2P | Resolved | Eval Latency |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `none (zero-oracle)` | ❌ No | 0/0 | 0/0 | ❌ No | 39.14s |
| 2 | `sanitized` | ❌ No | 0/0 | 0/0 | ❌ No | 38.73s |
| 3 | `sanitized` | ❌ No | 0/0 | 0/0 | ❌ No | 38.94s |

### Verification Attempt 1 (Failed)
- **Failure Reason:** Patch failed to apply cleanly
<details>
<summary><b>Verification Attempt 1: Evaluated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 7418ac8..f3ea390 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -578,9 +578,14 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		
 		if (callBuilderBasedSuperConstructor) {
 			// The first statement must be the call to the super constructor.
+			// Cast the builder to the appropriate super‑builder type so that it matches the generated super constructor signature.
+			JCExpression superBuilderType = maker.TypeApply(
+					namePlusTypeParamsToTypeReference(maker, job.parentType, job.superBuilderClassName, false, List.<JCTypeParameter>nil()),
+					typeParamsForBuilderParameter.toList());
+			JCExpression castedBuilder = maker.TypeCast(superBuilderType, maker.Ident(builderVariableName));
 			JCMethodInvocation callToSuperConstructor = maker.Apply(List.<JCExpression>nil(),
 					maker.Ident(job.toName("super")),
-					List.<JCExpression>of(maker.Ident(builderVariableName)));
+					List.<JCExpression>of(castedBuilder));
 			statements.prepend(maker.Exec(callToSuperConstructor));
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
  1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 583)
```
</details>

<details>
<summary><b>Verification Attempt 2: Evaluated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 7418ac8..3ac1312 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -578,9 +578,12 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		
 		if (callBuilderBasedSuperConstructor) {
 			// The first statement must be the call to the super constructor.
+			// Cast the builder to the appropriate super‑builder type so that it matches the generated super constructor signature.
+			JCExpression superBuilderType = maker.Ident(job.toName(job.superBuilderClassName));
+			JCExpression castedBuilder = maker.TypeCast(superBuilderType, maker.Ident(builderVariableName));
 			JCMethodInvocation callToSuperConstructor = maker.Apply(List.<JCExpression>nil(),
 					maker.Ident(job.toName("super")),
-					List.<JCExpression>of(maker.Ident(builderVariableName)));
+					List.<JCExpression>of(castedBuilder));
 			statements.prepend(maker.Exec(callToSuperConstructor));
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
  1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 582)
```
</details>

<details>
<summary><b>Verification Attempt 3: Evaluated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index 7418ac8..885c0e8 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -578,9 +578,12 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		
 		if (callBuilderBasedSuperConstructor) {
 			// The first statement must be the call to the super constructor.
+			// Cast the builder to the raw super‑builder type so that it matches the generated super constructor signature.
+			JCExpression superBuilderRawType = maker.Ident(job.toName(job.getSuperBuilderClassName()));
+			JCExpression castedBuilder = maker.TypeCast(superBuilderRawType, maker.Ident(builderVariableName));
 			JCMethodInvocation callToSuperConstructor = maker.Apply(List.<JCExpression>nil(),
 					maker.Ident(job.toName("super")),
-					List.<JCExpression>of(maker.Ident(builderVariableName)));
+					List.<JCExpression>of(castedBuilder));
 			statements.prepend(maker.Exec(callToSuperConstructor));
 		}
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




### Task Instructions:
Analyze the Java source code for the reported issue above.
Use the repository navigation and inspection tools (find_files, list_directory, search_source_code, read_source_file) to explore and inspect the relevant classes and methods.
Determine the exact root-cause bug locations across the repository.
Remember that bugs in object-oriented Java may span multiple files and classes.
Produce your localization diagnosis in the required JSON format.
```
</details>
