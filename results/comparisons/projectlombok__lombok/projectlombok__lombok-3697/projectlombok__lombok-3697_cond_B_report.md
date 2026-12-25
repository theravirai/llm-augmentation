# Fault Localization Report: `projectlombok__lombok-3697`

**Condition:** B  
**Model:** gpt-oss-120b  
**Target Commit:** `fdafa9a0a69009d508578287e53d9cb57edc5deb` (Merge pull request #3690 from Rawi01/eclipse_2024_06) [Verified Faulty Base Commit]  
**Compilation Status:** OK  
**Exact File Match:** ✅ Yes  
**All Files + Fault Region (Method or ≤25L):** ✅ Yes  

## RQ1: Localization Accuracy
| Metric | Value |
| :--- | :--- |
| File Recall | 100.0% |
| File Precision | 100.0% |
| File F1-Score | 100.0% |
| Method Hit | ✅ Yes (getTypeParamExpressions) |
| Min Line Proximity | 2.0 lines |
| All Files + Fault Region (Method or ≤25L) | ✅ Yes |

### File Identification Details
- **Gold Files (1):** `src/core/lombok/javac/handlers/HandleSuperBuilder.java`
- **Predicted Files (1):** `src/core/lombok/javac/handlers/HandleSuperBuilder.java`
- **Matched Files (1):** `src/core/lombok/javac/handlers/HandleSuperBuilder.java`

## RQ2: Efficiency & Cost
| Metric | Value |
| :--- | :--- |
| Tool Calls Count | 21 (21 Source, 0 SootUp MCP) |
| Prompt Tokens | 303489 |
| Completion Tokens | 4416 |
| Total Tokens | 307905 |
| Execution Latency | 151.11s |

## RQ1b: Downstream Patch Synthesis & SWE-bench Verification
| Metric | Value |
| :--- | :--- |
| Patch Generated | ✅ Yes (2 attempt(s)) |
| Container Compile / Style Check | ✅ Passed |
| Baseline Smoke Test | ✅ Passed |
| Verification Attempts | 1 (feedback: `sanitized`) |
| Initial SWE-bench Resolved (Pass@1) | ✅ Yes (1/1 F2P) |
| Patch Applied cleanly | ✅ Yes |
| FAIL_TO_PASS | 1/1 |
| PASS_TO_PASS | 34/34 |
| SWE-bench Resolved | ✅ Yes |
| Repair Tokens | 12230 |
| Repair Latency | 110.28s |
| Verification Latency | 75.43s |

## Step-by-Step Tool Execution Trace
| Step | Tool Type | Tool Name | Arguments | Output Preview |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Source Tool | `search_source_code` | `{"query": "SuperBuilder", "path": "", "file_pattern": "*.java", "max_results"...` | === Search Results for 'SuperBuilder' (20 matches) === src/core/lombok/ConfigurationKeys.java:686... |
| 2 | Source Tool | `search_source_code` | `{"query": "HandleSuperBuilder", "path": "", "file_pattern": "*.java", "max_re...` | === Search Results for 'HandleSuperBuilder' (3 matches) === src/core/lombok/javac/handlers/Handle... |
| 3 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "star...` | === File: src/core/lombok/javac/handlers/HandleSuperBuilder.java (Lines 1-200 of 1171) ===    1 \... |
| 4 | Source Tool | `search_source_code` | `{"query": "builderTypeParams", "path": "src/core/lombok/javac/handlers/Handle...` | === Search Results for 'builderTypeParams' (6 matches) === src/core/lombok/javac/handlers/HandleS... |
| 5 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "star...` | === File: src/core/lombok/javac/handlers/HandleSuperBuilder.java (Lines 200-280 of 1171) ===  200... |
| 6 | Source Tool | `search_source_code` | `{"query": "abstract class", "path": "src/core/lombok/javac/handlers/HandleSup...` | === Search Results for 'abstract class' (2 matches) === src/core/lombok/javac/handlers/HandleSupe... |
| 7 | Source Tool | `search_source_code` | `{"query": "abstract class", "path": "src/core/lombok/javac/handlers/HandleSup...` | === Search Results for 'abstract class' (2 matches) === src/core/lombok/javac/handlers/HandleSupe... |
| 8 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "star...` | === File: src/core/lombok/javac/handlers/HandleSuperBuilder.java (Lines 340-440 of 1171) ===  340... |
| 9 | Source Tool | `search_source_code` | `{"query": "generateBuilderAbstractClass", "path": "src/core/lombok/javac/hand...` | === Search Results for 'generateBuilderAbstractClass' (2 matches) === src/core/lombok/javac/handl... |
| 10 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "star...` | === File: src/core/lombok/javac/handlers/HandleSuperBuilder.java (Lines 440-520 of 1171) ===  440... |
| 11 | Source Tool | `search_source_code` | `{"query": "generateBuilderBasedConstructor", "path": "src/core/lombok/javac/h...` | === Search Results for 'generateBuilderBasedConstructor' (2 matches) === src/core/lombok/javac/ha... |
| 12 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "star...` | === File: src/core/lombok/javac/handlers/HandleSuperBuilder.java (Lines 520-580 of 1171) ===  520... |
| 13 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "star...` | === File: src/core/lombok/javac/handlers/HandleSuperBuilder.java (Lines 580-660 of 1171) ===  580... |
| 14 | Source Tool | `search_source_code` | `{"query": "replaceBuilderClassName", "path": "src/core/lombok/javac/handlers"...` | === Search Results for 'replaceBuilderClassName' (9 matches) === src/core/lombok/javac/handlers/H... |
| 15 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleBuilder.java", "start_lin...` | === File: src/core/lombok/javac/handlers/HandleBuilder.java (Lines 140-180 of 1023) ===  140 \| 	... |
| 16 | Source Tool | `search_source_code` | `{"query": "copyTypeParams(", "path": "src/core/lombok/javac/handlers", "max_r...` | === Search Results for 'copyTypeParams(' (10 matches) === src/core/lombok/javac/handlers/JavacHan... |
| 17 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/JavacHandlerUtil.java", "start_...` | === File: src/core/lombok/javac/handlers/JavacHandlerUtil.java (Lines 2000-2040 of 2485) === 2000... |
| 18 | Source Tool | `search_source_code` | `{"query": "namePlusTypeParamsToTypeReference", "path": "src/core/lombok/javac...` | === Search Results for 'namePlusTypeParamsToTypeReference' (20 matches) === src/core/lombok/javac... |
| 19 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/JavacHandlerUtil.java", "start_...` | === File: src/core/lombok/javac/handlers/JavacHandlerUtil.java (Lines 2040-2090 of 2485) === 2040... |
| 20 | Source Tool | `search_source_code` | `{"query": "getTypeParamExpressions", "path": "src/core/lombok/javac/handlers"...` | === Search Results for 'getTypeParamExpressions' (7 matches) === src/core/lombok/javac/handlers/H... |
| 21 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSuperBuilder.java", "star...` | === File: src/core/lombok/javac/handlers/HandleSuperBuilder.java (Lines 1080-1120 of 1171) === 10... |

## LLM Model Final Diagnosis
```json
So getTypeParamExpressions can handle JCTypeApply (which includes array type?). For array type, the type argument is a JCArrayTypeTree, which is not handled; it will be ignored, resulting in missing type argument. That explains compile error: when superclass type args include Integer[], which is a JCArrayTypeTree, the method will skip it, so only C and B are added, resulting in only 2 type args passed to superclass builder class, but it expects 3 (S, C, B). Hence compile error.

Thus root cause: getTypeParamExpressions does not handle array type arguments (JCArrayTypeTree) leading to omission of array type argument when extending builder class, causing wrong number of type arguments.

Fix: add handling for JCArrayTypeTree (or JCExpression for array) similar to other cases, e.g., cloneType.

Thus bug location: method getTypeParamExpressions in HandleSuperBuilder.java lines 1100-1115. Need to modify to include case for JCArrayTypeTree (or JCExpression) to clone the type.

Now produce JSON with file path, class, method, lines (approx 1100-1115). Provide explanation.


{
  "localized_files": ["src/core/lombok/javac/handlers/HandleSuperBuilder.java"],
  "localized_classes": ["lombok.javac.handlers.HandleSuperBuilder"],
  "localized_methods": ["lombok.javac.handlers.HandleSuperBuilder.getTypeParamExpressions"],
  "localized_lines": {
    "src/core/lombok/javac/handlers/HandleSuperBuilder.java": [1100, 1115]
  },
  "root_cause_explanation": "The `@SuperBuilder` implementation builds the type argument list for the generated builder classes via the helper method `getTypeParamExpressions`. This method only handles `JCTypeParameter`, `JCIdent`, `JCFieldAccess`, `JCTypeApply` and annotated types. When a superclass is parameterized with an array type (e.g., `Integer[]`), the type argument appears in the AST as a `JCArrayTypeTree` (a subclass of `JCExpression`). Because `getTypeParamExpressions` does not have a case for `JCArrayTypeTree`, the array type argument is silently omitted from the list of type arguments passed to the superclass builder class. Consequently, the generated subclass builder class extends the abstract builder of the superclass with only two type arguments (`C` and `B`) instead of the required three (`S`, `C`, `B`). The Java compiler then reports \"wrong number of type arguments; required 3\". Adding handling for `JCArrayTypeTree` (or a generic `JCExpression` fallback that clones the type) in `getTypeParamExpressions` fixes the omission and allows `@SuperBuilder` to work with generic array types."
}
```

## Stage-2 Repair Attempts
| Attempt | Verification Round | Status | Compile Check | Tokens | Latency |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 1 | `compile_failed` | ❌ Failed | 5350 | 51.06s |
| 2 | 1 | `compile_passed` | ✅ Passed | 6880 | 59.22s |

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
[BUG] SuperBuilder does not compile then binding generics to an array
**Describe the bug**
Using an array to bind a generic type in an abstract class with the SuperBuilder annotation results in a compile error.

**To Reproduce**
Create abstract class with generic type:
```java
@SuperBuilder
public abstract class AbstractGenericsClass<S extends Serializable> { }
```
Extend the class with an array-type for the generic:
```java
@SuperBuilder
public class GenericsClass extends AbstractGenericsClass<Integer[]> { }
```
The bug is not limited to Integer[] but occurs for arrays of any type.
Run maven clean install to compile the classes, this results in:
```
[ERROR] COMPILATION ERROR :
[INFO] -------------------------------------------------------------
[ERROR] /.../GenericsClass.java:[8,1] wrong number of type arguments; required 3
```

**Expected behavior**
The code should compile like with non-array-type generics.

**Version info (please complete the following information):**
 - Lombok 1.18.32
 - javac 17.0.10



### Stage-1 Fault Localization (Condition B):
- Localized files: ['src/core/lombok/javac/handlers/HandleSuperBuilder.java']
- Localized methods: ['lombok.javac.handlers.HandleSuperBuilder.getTypeParamExpressions']
- Diagnosis summary: The `@SuperBuilder` implementation builds the type argument list for the generated builder classes via the helper method `getTypeParamExpressions`. This method only handles `JCTypeParameter`, `JCIdent`, `JCFieldAccess`, `JCTypeApply` and annotated types. When a superclass is parameterized with an array type (e.g., `Integer[]`), the type argument appears in the AST as a `JCArrayTypeTree` (a subclass of `JCExpression`). Because `getTypeParamExpressions` does not have a case for `JCArrayTypeTree`, the array type argument is silently omitted from the list of type arguments passed to the superclass builder class. Consequently, the generated subclass builder class extends the abstract builder of the superclass with only two type arguments (`C` and `B`) instead of the required three (`S`, `C`, `B`). The Java compiler then reports "wrong number of type arguments; required 3". Adding handling for `JCArrayTypeTree` (or a generic `JCExpression` fallback that clones the type) in `getTypeParamExpressions` fixes the omission and allows `@SuperBuilder` to work with generic array types.

### Source Code (strictly scoped to localized files):
### File: `src/core/lombok/javac/handlers/HandleSuperBuilder.java` (localized lines: [1100, 1115])
Localized line anchors:
- Line 1100: `private ListBuffer<JCExpression> getTypeParamExpressions(List<? extends JCTree> typeParams, JavacTreeMaker maker, JavacNode source) {` [in `private JavacNode findInnerClass(JavacNode parent, String name) {`]
- Line 1115: `return typeParamsForBuilderParameter;` [in `private ListBuffer<JCExpression> getTypeParamExpressions(List<? extends JCTree> typeParams`]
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

// --- Lines 990-1171 ---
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
			} else if (JCAnnotatedTypeReflect.is(typeParam)) {
				typeParamsForBuilderParameter.append(cloneType(maker, (JCExpression)typeParam, source));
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
      "search": "import com.sun.tools.javac.tree.JCTree.JCFieldAccess;\nimport com.sun.tools.javac.tree.JCTree.JCIdent;",
      "replace": "import com.sun.tools.javac.tree.JCTree.JCFieldAccess;\nimport com.sun.tools.javac.tree.JCTree.JCIdent;\nimport com.sun.tools.javac.tree.JCTree.JCArrayTypeTree;"
    },
    {
      "file": "src/core/lombok/javac/handlers/HandleSuperBuilder.java",
      "search": "private ListBuffer<JCExpression> getTypeParamExpressions(List<? extends JCTree> typeParams, JavacTreeMaker maker, JavacNode source) {\n\tListBuffer<JCExpression> typeParamsForBuilderParameter = new ListBuffer<JCExpression>();\n\tfor (JCTree typeParam : typeParams) {\n\t\tif (typeParam instanceof JCTypeParameter) {\n\t\t\ttypeParamsForBuilderParameter.append(maker.Ident(((JCTypeParameter)typeParam).getName()));\n\t\t} else if (typeParam instanceof JCIdent) {\n\t\t\ttypeParamsForBuilderParameter.append(maker.Ident(((JCIdent)typeParam).getName()));\n\t\t} else if (typeParam instanceof JCFieldAccess) {\n\t\t\ttypeParamsForBuilderParameter.append(copySelect(maker, (JCFieldAccess) typeParam));\n\t\t} else if (typeParam instanceof JCTypeApply) {\n\t\t\ttypeParamsForBuilderParameter.append(cloneType(maker, (JCTypeApply)typeParam, source));\n\t\t} else if (JCAnnotatedTypeReflect.is(typeParam)) {\n\t\t\ttypeParamsForBuilderParameter.append(cloneType(maker, (JCExpression)typeParam, source));\n\t\t}\n\t}\n\treturn typeParamsForBuilderParameter;\n}",
      "replace": "private ListBuffer<JCExpression> getTypeParamExpressions(List<? extends JCTree> typeParams, JavacTreeMaker maker, JavacNode source) {\n\tListBuffer<JCExpression> typeParamsForBuilderParameter = new ListBuffer<JCExpression>();\n\tfor (JCTree typeParam : typeParams) {\n\t\tif (typeParam instanceof JCTypeParameter) {\n\t\t\ttypeParamsForBuilderParameter.append(maker.Ident(((JCTypeParameter)typeParam).getName()));\n\t\t} else if (typeParam instanceof JCIdent) {\n\t\t\ttypeParamsForBuilderParameter.append(maker.Ident(((JCIdent)typeParam).getName()));\n\t\t} else if (typeParam instanceof JCFieldAccess) {\n\t\t\ttypeParamsForBuilderParameter.append(copySelect(maker, (JCFieldAccess) typeParam));\n\t\t} else if (typeParam instanceof JCTypeApply) {\n\t\t\ttypeParamsForBuilderParameter.append(cloneType(maker, (JCTypeApply)typeParam, source));\n\t\t} else if (typeParam instanceof JCArrayTypeTree) {\n\t\t\tJCArrayTypeTree arrayType = (JCArrayTypeTree) typeParam;\n\t\t\tJCExpression elem = arrayType.elemtype;\n\t\t\tJCExpression clonedElem = cloneType(maker, elem, source);\n\t\t\tJCExpression arrayExpr = maker.TypeArray(clonedElem);\n\t\t\t// Handle multi‑dimensional arrays.\n\t\t\tfor (int i = 1; i < arrayType.dimensions; i++) {\n\t\t\t\tarrayExpr = maker.TypeArray(arrayExpr);\n\t\t\t}\n\t\t\ttypeParamsForBuilderParameter.append(arrayExpr);\n\t\t} else if (JCAnnotatedTypeReflect.is(typeParam)) {\n\t\t\ttypeParamsForBuilderParameter.append(cloneType(maker, (JCExpression)typeParam, source));\n\t\t}\n\t}\n\treturn typeParamsForBuilderParameter;\n}"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 1: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index d64daf3..a10a33b 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -43,6 +43,7 @@ import com.sun.tools.javac.tree.JCTree.JCExpression;
 import com.sun.tools.javac.tree.JCTree.JCExpressionStatement;
 import com.sun.tools.javac.tree.JCTree.JCFieldAccess;
 import com.sun.tools.javac.tree.JCTree.JCIdent;
+import com.sun.tools.javac.tree.JCTree.JCArrayTypeTree;
 import com.sun.tools.javac.tree.JCTree.JCMethodDecl;
 import com.sun.tools.javac.tree.JCTree.JCMethodInvocation;
 import com.sun.tools.javac.tree.JCTree.JCModifiers;
@@ -1097,23 +1098,33 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		return null;
 	}
 	
-	private ListBuffer<JCExpression> getTypeParamExpressions(List<? extends JCTree> typeParams, JavacTreeMaker maker, JavacNode source) {
-		ListBuffer<JCExpression> typeParamsForBuilderParameter = new ListBuffer<JCExpression>();
-		for (JCTree typeParam : typeParams) {
-			if (typeParam instanceof JCTypeParameter) {
-				typeParamsForBuilderParameter.append(maker.Ident(((JCTypeParameter)typeParam).getName()));
-			} else if (typeParam instanceof JCIdent) {
-				typeParamsForBuilderParameter.append(maker.Ident(((JCIdent)typeParam).getName()));
-			} else if (typeParam instanceof JCFieldAccess) {
-				typeParamsForBuilderParameter.append(copySelect(maker, (JCFieldAccess) typeParam));
-			} else if (typeParam instanceof JCTypeApply) {
-				typeParamsForBuilderParameter.append(cloneType(maker, (JCTypeApply)typeParam, source));
-			} else if (JCAnnotatedTypeReflect.is(typeParam)) {
-				typeParamsForBuilderParameter.append(cloneType(maker, (JCExpression)typeParam, source));
+private ListBuffer<JCExpression> getTypeParamExpressions(List<? extends JCTree> typeParams, JavacTreeMaker maker, JavacNode source) {
+	ListBuffer<JCExpression> typeParamsForBuilderParameter = new ListBuffer<JCExpression>();
+	for (JCTree typeParam : typeParams) {
+		if (typeParam instanceof JCTypeParameter) {
+			typeParamsForBuilderParameter.append(maker.Ident(((JCTypeParameter)typeParam).getName()));
+		} else if (typeParam instanceof JCIdent) {
+			typeParamsForBuilderParameter.append(maker.Ident(((JCIdent)typeParam).getName()));
+		} else if (typeParam instanceof JCFieldAccess) {
+			typeParamsForBuilderParameter.append(copySelect(maker, (JCFieldAccess) typeParam));
+		} else if (typeParam instanceof JCTypeApply) {
+			typeParamsForBuilderParameter.append(cloneType(maker, (JCTypeApply)typeParam, source));
+		} else if (typeParam instanceof JCArrayTypeTree) {
+			JCArrayTypeTree arrayType = (JCArrayTypeTree) typeParam;
+			JCExpression elem = arrayType.elemtype;
+			JCExpression clonedElem = cloneType(maker, elem, source);
+			JCExpression arrayExpr = maker.TypeArray(clonedElem);
+			// Handle multi‑dimensional arrays.
+			for (int i = 1; i < arrayType.dimensions; i++) {
+				arrayExpr = maker.TypeArray(arrayExpr);
 			}
+			typeParamsForBuilderParameter.append(arrayExpr);
+		} else if (JCAnnotatedTypeReflect.is(typeParam)) {
+			typeParamsForBuilderParameter.append(cloneType(maker, (JCExpression)typeParam, source));
 		}
-		return typeParamsForBuilderParameter;
 	}
+	return typeParamsForBuilderParameter;
+}
 
 	private JCExpression copySelect(JavacTreeMaker maker, JCFieldAccess typeParam) {
 		java.util.List<Name> chainNames = new ArrayList<Name>();
```
</details>

<details>
<summary><b>Attempt 1: Compile / Test Error</b></summary>

```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 1118)
			for (int i = 1; i < arrayType.dimensions; i++) {
			                              ^^^^^^^^^^
dimensions cannot be resolved or is not a field
----------
```
</details>

### Repair Attempt 2 (`compile_passed`)
<details>
<summary><b>Attempt 2: User Prompt</b></summary>

```text
Your patch failed repository compilation / Checkstyle verification inside the target build environment.
Build error output:
```text
Applied patch src/core/lombok/javac/handlers/HandleSuperBuilder.java cleanly.
Compile errors: 
----------
1. ERROR in /testbed/src/core/lombok/javac/handlers/HandleSuperBuilder.java (at line 1118)
			for (int i = 1; i < arrayType.dimensions; i++) {
			                              ^^^^^^^^^^
dimensions cannot be resolved or is not a field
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
      "search": "import com.sun.tools.javac.tree.JCTree.JCIdent;",
      "replace": "import com.sun.tools.javac.tree.JCTree.JCIdent;\nimport com.sun.tools.javac.tree.JCTree.JCArrayTypeTree;"
    },
    {
      "file": "src/core/lombok/javac/handlers/HandleSuperBuilder.java",
      "search": "private ListBuffer<JCExpression> getTypeParamExpressions(List<? extends JCTree> typeParams, JavacTreeMaker maker, JavacNode source) {\n\tListBuffer<JCExpression> typeParamsForBuilderParameter = new ListBuffer<JCExpression>();\n\tfor (JCTree typeParam : typeParams) {\n\t\tif (typeParam instanceof JCTypeParameter) {\n\t\t\ttypeParamsForBuilderParameter.append(maker.Ident(((JCTypeParameter)typeParam).getName()));\n\t\t} else if (typeParam instanceof JCIdent) {\n\t\t\ttypeParamsForBuilderParameter.append(maker.Ident(((JCIdent)typeParam).getName()));\n\t\t} else if (typeParam instanceof JCFieldAccess) {\n\t\t\ttypeParamsForBuilderParameter.append(copySelect(maker, (JCFieldAccess) typeParam));\n\t\t} else if (typeParam instanceof JCTypeApply) {\n\t\t\ttypeParamsForBuilderParameter.append(cloneType(maker, (JCTypeApply)typeParam, source));\n\t\t} else if (JCAnnotatedTypeReflect.is(typeParam)) {\n\t\t\ttypeParamsForBuilderParameter.append(cloneType(maker, (JCExpression)typeParam, source));\n\t\t}\n\t}\n\treturn typeParamsForBuilderParameter;\n}",
      "replace": "private ListBuffer<JCExpression> getTypeParamExpressions(List<? extends JCTree> typeParams, JavacTreeMaker maker, JavacNode source) {\n    ListBuffer<JCExpression> typeParamsForBuilderParameter = new ListBuffer<JCExpression>();\n    for (JCTree typeParam : typeParams) {\n        if (typeParam instanceof JCTypeParameter) {\n            typeParamsForBuilderParameter.append(maker.Ident(((JCTypeParameter)typeParam).getName()));\n        } else if (typeParam instanceof JCIdent) {\n            typeParamsForBuilderParameter.append(maker.Ident(((JCIdent)typeParam).getName()));\n        } else if (typeParam instanceof JCFieldAccess) {\n            typeParamsForBuilderParameter.append(copySelect(maker, (JCFieldAccess) typeParam));\n        } else if (typeParam instanceof JCTypeApply) {\n            typeParamsForBuilderParameter.append(cloneType(maker, (JCTypeApply)typeParam, source));\n        } else if (typeParam instanceof JCArrayTypeTree) {\n            JCArrayTypeTree arrayType = (JCArrayTypeTree) typeParam;\n            JCExpression elem = arrayType.elemtype;\n            JCExpression clonedElem = cloneType(maker, elem, source);\n            JCExpression arrayExpr = maker.TypeArray(clonedElem);\n            typeParamsForBuilderParameter.append(arrayExpr);\n        } else if (JCAnnotatedTypeReflect.is(typeParam)) {\n            typeParamsForBuilderParameter.append(cloneType(maker, (JCExpression)typeParam, source));\n        }\n    }\n    return typeParamsForBuilderParameter;\n}"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 2: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index d64daf3..aaa28be 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -43,6 +43,7 @@ import com.sun.tools.javac.tree.JCTree.JCExpression;
 import com.sun.tools.javac.tree.JCTree.JCExpressionStatement;
 import com.sun.tools.javac.tree.JCTree.JCFieldAccess;
 import com.sun.tools.javac.tree.JCTree.JCIdent;
+import com.sun.tools.javac.tree.JCTree.JCArrayTypeTree;
 import com.sun.tools.javac.tree.JCTree.JCMethodDecl;
 import com.sun.tools.javac.tree.JCTree.JCMethodInvocation;
 import com.sun.tools.javac.tree.JCTree.JCModifiers;
@@ -1097,23 +1098,29 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		return null;
 	}
 	
-	private ListBuffer<JCExpression> getTypeParamExpressions(List<? extends JCTree> typeParams, JavacTreeMaker maker, JavacNode source) {
-		ListBuffer<JCExpression> typeParamsForBuilderParameter = new ListBuffer<JCExpression>();
-		for (JCTree typeParam : typeParams) {
-			if (typeParam instanceof JCTypeParameter) {
-				typeParamsForBuilderParameter.append(maker.Ident(((JCTypeParameter)typeParam).getName()));
-			} else if (typeParam instanceof JCIdent) {
-				typeParamsForBuilderParameter.append(maker.Ident(((JCIdent)typeParam).getName()));
-			} else if (typeParam instanceof JCFieldAccess) {
-				typeParamsForBuilderParameter.append(copySelect(maker, (JCFieldAccess) typeParam));
-			} else if (typeParam instanceof JCTypeApply) {
-				typeParamsForBuilderParameter.append(cloneType(maker, (JCTypeApply)typeParam, source));
-			} else if (JCAnnotatedTypeReflect.is(typeParam)) {
-				typeParamsForBuilderParameter.append(cloneType(maker, (JCExpression)typeParam, source));
-			}
-		}
-		return typeParamsForBuilderParameter;
-	}
+private ListBuffer<JCExpression> getTypeParamExpressions(List<? extends JCTree> typeParams, JavacTreeMaker maker, JavacNode source) {
+    ListBuffer<JCExpression> typeParamsForBuilderParameter = new ListBuffer<JCExpression>();
+    for (JCTree typeParam : typeParams) {
+        if (typeParam instanceof JCTypeParameter) {
+            typeParamsForBuilderParameter.append(maker.Ident(((JCTypeParameter)typeParam).getName()));
+        } else if (typeParam instanceof JCIdent) {
+            typeParamsForBuilderParameter.append(maker.Ident(((JCIdent)typeParam).getName()));
+        } else if (typeParam instanceof JCFieldAccess) {
+            typeParamsForBuilderParameter.append(copySelect(maker, (JCFieldAccess) typeParam));
+        } else if (typeParam instanceof JCTypeApply) {
+            typeParamsForBuilderParameter.append(cloneType(maker, (JCTypeApply)typeParam, source));
+        } else if (typeParam instanceof JCArrayTypeTree) {
+            JCArrayTypeTree arrayType = (JCArrayTypeTree) typeParam;
+            JCExpression elem = arrayType.elemtype;
+            JCExpression clonedElem = cloneType(maker, elem, source);
+            JCExpression arrayExpr = maker.TypeArray(clonedElem);
+            typeParamsForBuilderParameter.append(arrayExpr);
+        } else if (JCAnnotatedTypeReflect.is(typeParam)) {
+            typeParamsForBuilderParameter.append(cloneType(maker, (JCExpression)typeParam, source));
+        }
+    }
+    return typeParamsForBuilderParameter;
+}
 
 	private JCExpression copySelect(JavacTreeMaker maker, JCFieldAccess typeParam) {
 		java.util.List<Name> chainNames = new ArrayList<Name>();
```
</details>

## Stage-3 Verification Attempts
| Verification Attempt | Feedback Mode | Applied | F2P | P2P | Resolved | Eval Latency |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `none (zero-oracle)` | ✅ Yes | 1/1 | 34/34 | ✅ Yes | 75.43s |

### Verification Attempt 1 (Resolved)
<details>
<summary><b>Verification Attempt 1: Evaluated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/HandleSuperBuilder.java b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
index d64daf3..aaa28be 100644
--- a/src/core/lombok/javac/handlers/HandleSuperBuilder.java
+++ b/src/core/lombok/javac/handlers/HandleSuperBuilder.java
@@ -43,6 +43,7 @@ import com.sun.tools.javac.tree.JCTree.JCExpression;
 import com.sun.tools.javac.tree.JCTree.JCExpressionStatement;
 import com.sun.tools.javac.tree.JCTree.JCFieldAccess;
 import com.sun.tools.javac.tree.JCTree.JCIdent;
+import com.sun.tools.javac.tree.JCTree.JCArrayTypeTree;
 import com.sun.tools.javac.tree.JCTree.JCMethodDecl;
 import com.sun.tools.javac.tree.JCTree.JCMethodInvocation;
 import com.sun.tools.javac.tree.JCTree.JCModifiers;
@@ -1097,23 +1098,29 @@ public class HandleSuperBuilder extends JavacAnnotationHandler<SuperBuilder> {
 		return null;
 	}
 	
-	private ListBuffer<JCExpression> getTypeParamExpressions(List<? extends JCTree> typeParams, JavacTreeMaker maker, JavacNode source) {
-		ListBuffer<JCExpression> typeParamsForBuilderParameter = new ListBuffer<JCExpression>();
-		for (JCTree typeParam : typeParams) {
-			if (typeParam instanceof JCTypeParameter) {
-				typeParamsForBuilderParameter.append(maker.Ident(((JCTypeParameter)typeParam).getName()));
-			} else if (typeParam instanceof JCIdent) {
-				typeParamsForBuilderParameter.append(maker.Ident(((JCIdent)typeParam).getName()));
-			} else if (typeParam instanceof JCFieldAccess) {
-				typeParamsForBuilderParameter.append(copySelect(maker, (JCFieldAccess) typeParam));
-			} else if (typeParam instanceof JCTypeApply) {
-				typeParamsForBuilderParameter.append(cloneType(maker, (JCTypeApply)typeParam, source));
-			} else if (JCAnnotatedTypeReflect.is(typeParam)) {
-				typeParamsForBuilderParameter.append(cloneType(maker, (JCExpression)typeParam, source));
-			}
-		}
-		return typeParamsForBuilderParameter;
-	}
+private ListBuffer<JCExpression> getTypeParamExpressions(List<? extends JCTree> typeParams, JavacTreeMaker maker, JavacNode source) {
+    ListBuffer<JCExpression> typeParamsForBuilderParameter = new ListBuffer<JCExpression>();
+    for (JCTree typeParam : typeParams) {
+        if (typeParam instanceof JCTypeParameter) {
+            typeParamsForBuilderParameter.append(maker.Ident(((JCTypeParameter)typeParam).getName()));
+        } else if (typeParam instanceof JCIdent) {
+            typeParamsForBuilderParameter.append(maker.Ident(((JCIdent)typeParam).getName()));
+        } else if (typeParam instanceof JCFieldAccess) {
+            typeParamsForBuilderParameter.append(copySelect(maker, (JCFieldAccess) typeParam));
+        } else if (typeParam instanceof JCTypeApply) {
+            typeParamsForBuilderParameter.append(cloneType(maker, (JCTypeApply)typeParam, source));
+        } else if (typeParam instanceof JCArrayTypeTree) {
+            JCArrayTypeTree arrayType = (JCArrayTypeTree) typeParam;
+            JCExpression elem = arrayType.elemtype;
+            JCExpression clonedElem = cloneType(maker, elem, source);
+            JCExpression arrayExpr = maker.TypeArray(clonedElem);
+            typeParamsForBuilderParameter.append(arrayExpr);
+        } else if (JCAnnotatedTypeReflect.is(typeParam)) {
+            typeParamsForBuilderParameter.append(cloneType(maker, (JCExpression)typeParam, source));
+        }
+    }
+    return typeParamsForBuilderParameter;
+}
 
 	private JCExpression copySelect(JavacTreeMaker maker, JCFieldAccess typeParam) {
 		java.util.List<Name> chainNames = new ArrayList<Name>();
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
### Base Commit: fdafa9a0a69009d508578287e53d9cb57edc5deb

### Problem Statement:
[BUG] SuperBuilder does not compile then binding generics to an array
**Describe the bug**
Using an array to bind a generic type in an abstract class with the SuperBuilder annotation results in a compile error.

**To Reproduce**
Create abstract class with generic type:
```java
@SuperBuilder
public abstract class AbstractGenericsClass<S extends Serializable> { }
```
Extend the class with an array-type for the generic:
```java
@SuperBuilder
public class GenericsClass extends AbstractGenericsClass<Integer[]> { }
```
The bug is not limited to Integer[] but occurs for arrays of any type.
Run maven clean install to compile the classes, this results in:
```
[ERROR] COMPILATION ERROR :
[INFO] -------------------------------------------------------------
[ERROR] /.../GenericsClass.java:[8,1] wrong number of type arguments; required 3
```

**Expected behavior**
The code should compile like with non-array-type generics.

**Version info (please complete the following information):**
 - Lombok 1.18.32
 - javac 17.0.10



### Deterministic Static Analysis Facts (SootUp Bytecode Extractor):
=== CLASS HIERARCHY FACT ===
Target: lombok.javac.JavacAnnotationHandler
Method Override Filter: info

Superclasses:
 - java.lang.Object

Subclasses:
 (Found 43 subclasses across 33 declaring files/containers; 0 declaring info):
 Declaring outer files/classes: lombok.javac.handlers.HandleAccessors, lombok.javac.handlers.HandleBuilder, lombok.javac.handlers.HandleBuilderDefault, lombok.javac.handlers.HandleBuilderDefaultRemove, lombok.javac.handlers.HandleBuilderRemove, lombok.javac.handlers.HandleCleanup, lombok.javac.handlers.HandleConstructor, lombok.javac.handlers.HandleData, lombok.javac.handlers.HandleDelegate, lombok.javac.handlers.HandleEqualsAndHashCode, lombok.javac.handlers.HandleExtensionMethod, lombok.javac.handlers.HandleFieldNameConstants, lombok.javac.handlers.HandleGetter, lombok.javac.handlers.HandleHelper, lombok.javac.handlers.HandleJacksonized, ... (+18 more)
 (No subclasses directly declare 'info'; omitted 33 detailed entries)

Implemented Interfaces:

=== CLASS HIERARCHY FACT ===
Target: lombok.eclipse.EclipseAnnotationHandler
Method Override Filter: info

Superclasses:
 - java.lang.Object

Subclasses:
 (Found 39 subclasses across 29 declaring files/containers; 0 declaring info):
 Declaring outer files/classes: lombok.eclipse.handlers.HandleAccessors, lombok.eclipse.handlers.HandleBuilder, lombok.eclipse.handlers.HandleBuilderDefault, lombok.eclipse.handlers.HandleCleanup, lombok.eclipse.handlers.HandleConstructor, lombok.eclipse.handlers.HandleData, lombok.eclipse.handlers.HandleDelegate, lombok.eclipse.handlers.HandleEqualsAndHashCode, lombok.eclipse.handlers.HandleExtensionMethod, lombok.eclipse.handlers.HandleFieldNameConstants, lombok.eclipse.handlers.HandleGetter, lombok.eclipse.handlers.HandleHelper, lombok.eclipse.handlers.HandleJacksonized, lombok.eclipse.handlers.HandleLocked, lombok.eclipse.handlers.HandleLockedRead, ... (+14 more)

 [Declared in file/class: lombok.eclipse.handlers.HandleAccessors] (1 subclasses):
   - lombok.eclipse.handlers.HandleAccessors

 [Declared in file/class: lombok.eclipse.handlers.HandleBuilder] (1 subclasses):
   - lombok.eclipse.handlers.HandleBuilder

 [Declared in file/class: lombok.eclipse.handlers.HandleBuilderDefault] (1 subclasses):
   - lombok.eclipse.handlers.HandleBuilderDefault

 [Declared in file/class: lombok.eclipse.handlers.HandleCleanup] (1 subclasses):
   - lombok.eclipse.handlers.HandleCleanup
  ... (truncated for conciseness)

=== INVOCATION SITE FACT ===
Target Method: *.info
Total Matches: 5 across 2 declaring files/containers
Containers summary: lombok.core.debug.HistogramTracker (3), lombok.core.debug.ProblemReporter (2)
Container sites overview:
 - lombok.core.debug.HistogramTracker: printReport:129, printInit:40, printInit:43 [ProblemReporter.info]
 - lombok.core.debug.ProblemReporter: info:37, info:40 [ProblemReporter$ErrorLogger.info]

--- Container: lombok.core.debug.HistogramTracker (3 matches) ---
Match Found:
 - Invokes: <lombok.core.debug.ProblemReporter: void info(java.lang.String,java.lang.Throwable)>
 - Enclosing Method: <lombok.core.debug.HistogramTracker: void printReport(int,long[])>
 - Source Line: 129
 - Jimple Stmt: staticinvoke <lombok.core.debug.ProblemReporter: void info(java.lang.String,java.lang.Throwable)>($stack47, null)

Match Found:
 - Invokes: <lombok.core.debug.ProblemReporter: void info(java.lang.String,java.lang.Throwable)>
 - Enclosing Method: <lombok.core.debug.HistogramTracker: void printInit()>
 - Source Line: 40
 - Jimple Stmt: staticinvoke <lombok.core.debug.ProblemReporter: void info(java.lang.String,java.lang.Throwable)>("Initialized histogram", null)

Match Found:
 - Invokes: <lombok.core.debug.ProblemReporter: void info(java.lang.String,java.lang.Throwable)>
 - Enclosing Method: <lombok.core.debug.HistogramTracker: void printInit()>
  ... (truncated for conciseness)

=== INVOCATION SITE FACT ===
Target Method: lombok.core.debug.HistogramTracker.end
Total Matches: 5 across 2 declaring files/containers
Containers summary: lombok.core.AST (4), lombok.eclipse.TransformEclipseAST (1)
Container sites overview:
 - lombok.core.AST: readConfigurationOr:454, readConfiguration:441 [HistogramTracker.end]
 - lombok.eclipse.TransformEclipseAST: transform:188 [HistogramTracker.end]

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
Target Method: lombok.core.debug.ProblemReporter.info
Total Matches: 3 across 1 declaring files/containers
Containers summary: lombok.core.debug.HistogramTracker (3)
Container sites overview:
 - lombok.core.debug.HistogramTracker: printReport:129, printInit:40, printInit:43 [ProblemReporter.info]

--- Container: lombok.core.debug.HistogramTracker (3 matches) ---
Match Found:
 - Invokes: <lombok.core.debug.ProblemReporter: void info(java.lang.String,java.lang.Throwable)>
 - Enclosing Method: <lombok.core.debug.HistogramTracker: void printReport(int,long[])>
 - Source Line: 129
 - Jimple Stmt: staticinvoke <lombok.core.debug.ProblemReporter: void info(java.lang.String,java.lang.Throwable)>($stack47, null)

Match Found:
 - Invokes: <lombok.core.debug.ProblemReporter: void info(java.lang.String,java.lang.Throwable)>
 - Enclosing Method: <lombok.core.debug.HistogramTracker: void printInit()>
 - Source Line: 40
 - Jimple Stmt: staticinvoke <lombok.core.debug.ProblemReporter: void info(java.lang.String,java.lang.Throwable)>("Initialized histogram", null)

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
