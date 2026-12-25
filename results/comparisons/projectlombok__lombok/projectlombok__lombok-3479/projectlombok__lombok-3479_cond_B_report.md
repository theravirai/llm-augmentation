# Fault Localization Report: `projectlombok__lombok-3479`

**Condition:** B  
**Model:** gpt-oss-120b  
**Target Commit:** `8e55a957589cf1a45d6c3890c1d5d0d1b51558b0` (Merge pull request #3478 from Rawi01/extensionmethod-widening) [Verified Faulty Base Commit]  
**Compilation Status:** OK  
**Exact File Match:** ✅ Yes  
**All Files + Fault Region (Method or ≤25L):** ✅ Yes  

## RQ1: Localization Accuracy
| Metric | Value |
| :--- | :--- |
| File Recall | 100.0% |
| File Precision | 100.0% |
| File F1-Score | 100.0% |
| Method Hit | ✅ Yes (handle, isClassOrEnumOrInterface) |
| Min Line Proximity | 0.0 lines |
| All Files + Fault Region (Method or ≤25L) | ✅ Yes |

### File Identification Details
- **Gold Files (2):** `src/core/lombok/javac/handlers/JavacHandlerUtil.java, src/core/lombok/javac/handlers/HandleExtensionMethod.java`
- **Predicted Files (2):** `src/core/lombok/javac/handlers/HandleExtensionMethod.java, src/core/lombok/javac/handlers/JavacHandlerUtil.java`
- **Matched Files (2):** `src/core/lombok/javac/handlers/HandleExtensionMethod.java, src/core/lombok/javac/handlers/JavacHandlerUtil.java`

## RQ2: Efficiency & Cost
| Metric | Value |
| :--- | :--- |
| Tool Calls Count | 8 (8 Source, 0 SootUp MCP) |
| Prompt Tokens | 52349 |
| Completion Tokens | 1418 |
| Total Tokens | 53767 |
| Execution Latency | 41.71s |

## RQ1b: Downstream Patch Synthesis & SWE-bench Verification
| Metric | Value |
| :--- | :--- |
| Patch Generated | ✅ Yes (1 attempt(s)) |
| Container Compile / Style Check | ✅ Passed |
| Baseline Smoke Test | ✅ Passed |
| Verification Attempts | 1 (feedback: `sanitized`) |
| Initial SWE-bench Resolved (Pass@1) | ✅ Yes (1/1 F2P) |
| Patch Applied cleanly | ✅ Yes |
| FAIL_TO_PASS | 1/1 |
| PASS_TO_PASS | 2/2 |
| SWE-bench Resolved | ✅ Yes |
| Repair Tokens | 7036 |
| Repair Latency | 21.28s |
| Verification Latency | 75.88s |

## Step-by-Step Tool Execution Trace
| Step | Tool Type | Tool Name | Arguments | Output Preview |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Source Tool | `search_source_code` | `{"query": "HandleExtensionMethod", "path": "", "file_pattern": "*.java", "max...` | === Search Results for 'HandleExtensionMethod' (2 matches) === src/core/lombok/javac/handlers/Han... |
| 2 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleExtensionMethod.java", "s...` | === File: src/core/lombok/javac/handlers/HandleExtensionMethod.java (Lines 1-200 of 231) ===    1... |
| 3 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleExtensionMethod.java", "s...` | === File: src/core/lombok/javac/handlers/HandleExtensionMethod.java (Lines 190-231 of 231) ===  1... |
| 4 | Source Tool | `search_source_code` | `{"query": "isClassOrEnumOrInterface", "path": "src/core/lombok/javac/handlers...` | === Search Results for 'isClassOrEnumOrInterface' (3 matches) === src/core/lombok/javac/handlers/... |
| 5 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/JavacHandlerUtil.java", "start_...` | === File: src/core/lombok/javac/handlers/JavacHandlerUtil.java (Lines 2100-2140 of 2448) === 2100... |
| 6 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/eclipse/handlers/HandleExtensionMethod.java", ...` | === File: src/core/lombok/eclipse/handlers/HandleExtensionMethod.java (Lines 1-66 of 66) ===    1... |
| 7 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleExtensionMethod.java", "s...` | === File: src/core/lombok/javac/handlers/HandleExtensionMethod.java (Lines 70-85 of 231) ===   70... |
| 8 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/JavacHandlerUtil.java", "start_...` | === File: src/core/lombok/javac/handlers/JavacHandlerUtil.java (Lines 2120-2130 of 2448) === 2120... |

## LLM Model Final Diagnosis
```json
Thus bug lines 2125-2127.

Now produce JSON with localized files list both paths, classes fully qualified: lombok.javac.handlers.HandleExtensionMethod, lombok.javac.handlers.JavacHandlerUtil. Methods: fully qualified method names: HandleExtensionMethod.handle, JavacHandlerUtil.isClassOrEnumOrInterface.

Lines: Provide arrays. For HandleExtensionMethod.java lines 74-80 (maybe include 76-80). Provide [74,75,76,77,78,79,80] but spec expects list of line numbers. We'll include 74-80. For util file lines 2125-2127.

Now root cause explanation: The validation method incorrectly excludes records by checking Flags.ANNOTATION | RECORD, causing Maven (javac) to reject @ExtensionMethod on records, while Eclipse handler doesn't have this restriction. The fix is to allow records.

Return JSON.
{
  "localized_files": [
    "src/core/lombok/javac/handlers/HandleExtensionMethod.java",
    "src/core/lombok/javac/handlers/JavacHandlerUtil.java"
  ],
  "localized_classes": [
    "lombok.javac.handlers.HandleExtensionMethod",
    "lombok.javac.handlers.JavacHandlerUtil"
  ],
  "localized_methods": [
    "lombok.javac.handlers.HandleExtensionMethod.handle",
    "lombok.javac.handlers.JavacHandlerUtil.isClassOrEnumOrInterface"
  ],
  "localized_lines": {
    "src/core/lombok/javac/handlers/HandleExtensionMethod.java": [74, 75, 76, 77, 78, 79, 80],
    "src/core/lombok/javac/handlers/JavacHandlerUtil.java": [2125, 2126, 2127]
  },
  "root_cause_explanation": "The javac annotation handler for @ExtensionMethod validates the target type using the utility method `isClassOrEnumOrInterface`. This method deliberately excludes RECORDs by checking `Flags.ANNOTATION | RECORD`. Consequently, when Lombok is run under Maven (javac), a record annotated with @ExtensionMethod triggers the error \"@ExtensionMethod can only be used on a class or an enum or an interface\". The Eclipse handler does not perform this exclusion, so the same code compiles in Eclipse. The root cause is the overly strict validation that treats records as illegal targets. Adjusting `isClassOrEnumOrInterface` to allow records (e.g., checking only `Flags.ANNOTATION`) or using `isClassEnumOrRecord` resolves the inconsistency."
}
```

## Stage-2 Repair Attempts
| Attempt | Verification Round | Status | Compile Check | Tokens | Latency |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 1 | `compile_passed` | ✅ Passed | 7036 | 21.28s |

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
[BUG] @ExtensionMethod on records
**Describe the bug**
The bug is a different behavior between the eclipse plugin and the maven one: on eclipse it seems possible (i get no errors) using `@ExtensionMethod` on a `record`, while on maven I get:
`@ExtensionMethod can only be used on a class or an enum or an interface`

Generally speaking I want to be able to use `ExtensionMethod` even on `record`s.

**To Reproduce**
A simple example of the scenario:

```java
import lombok.experimental.ExtensionMethod;

@ExtensionMethod(String.class) // access String.join(delimiter, ...) as delimiter.join(...)
public record MyRecord(String foo, String bar) {
    String baz() {
        return "\n".join(foo, bar);
    }
}
```

**Expected behavior**
I can use `mvn` to build. At the moment my project relies on the version 1.18.28 of lombok 




### Stage-1 Fault Localization (Condition B):
- Localized files: ['src/core/lombok/javac/handlers/HandleExtensionMethod.java', 'src/core/lombok/javac/handlers/JavacHandlerUtil.java']
- Localized methods: ['lombok.javac.handlers.HandleExtensionMethod.handle', 'lombok.javac.handlers.JavacHandlerUtil.isClassOrEnumOrInterface']
- Diagnosis summary: The javac annotation handler for @ExtensionMethod validates the target type using the utility method `isClassOrEnumOrInterface`. This method deliberately excludes RECORDs by checking `Flags.ANNOTATION | RECORD`. Consequently, when Lombok is run under Maven (javac), a record annotated with @ExtensionMethod triggers the error "@ExtensionMethod can only be used on a class or an enum or an interface". The Eclipse handler does not perform this exclusion, so the same code compiles in Eclipse. The root cause is the overly strict validation that treats records as illegal targets. Adjusting `isClassOrEnumOrInterface` to allow records (e.g., checking only `Flags.ANNOTATION`) or using `isClassEnumOrRecord` resolves the inconsistency.

### Source Code (strictly scoped to localized files):
### File: `src/core/lombok/javac/handlers/HandleExtensionMethod.java` (localized lines: [74, 75, 76, 77, 78, 79, 80])
Localized line anchors:
- Line 74: `deleteAnnotationIfNeccessary(annotationNode, ExtensionMethod.class);` [in `public void handle(final AnnotationValues<ExtensionMethod> annotation, final JCAnnotation `]
- Line 75: `JavacNode typeNode = annotationNode.up();` [in `public void handle(final AnnotationValues<ExtensionMethod> annotation, final JCAnnotation `]
- Line 76: `boolean isClassOrEnumOrInterface = isClassOrEnumOrInterface(typeNode);` [in `public void handle(final AnnotationValues<ExtensionMethod> annotation, final JCAnnotation `]
- Line 77: `` [in `public void handle(final AnnotationValues<ExtensionMethod> annotation, final JCAnnotation `]
- Line 78: `if (!isClassOrEnumOrInterface) {` [in `public void handle(final AnnotationValues<ExtensionMethod> annotation, final JCAnnotation `]
- Line 79: `annotationNode.addError("@ExtensionMethod can only be used on a class or an enum or an interface");` [in `public void handle(final AnnotationValues<ExtensionMethod> annotation, final JCAnnotation `]
- Line 80: `return;` [in `public void handle(final AnnotationValues<ExtensionMethod> annotation, final JCAnnotation `]
```java
// --- Lines 1-190 ---
/*
 * Copyright (C) 2012-2021 The Project Lombok Authors.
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

import static com.sun.tools.javac.code.Flags.*;
import static lombok.core.handlers.HandlerUtil.*;
import static lombok.javac.handlers.JavacHandlerUtil.*;
import static lombok.javac.handlers.JavacResolver.*;

import java.util.ArrayList;
import java.util.List;
import java.util.Map;

import javax.lang.model.element.ElementKind;

import lombok.ConfigurationKeys;
import lombok.core.AnnotationValues;
import lombok.core.HandlerPriority;
import lombok.experimental.ExtensionMethod;
import lombok.javac.JavacAnnotationHandler;
import lombok.javac.JavacNode;
import lombok.javac.JavacResolution;
import lombok.spi.Provides;

import com.sun.source.tree.MethodInvocationTree;
import com.sun.source.util.TreeScanner;
import com.sun.tools.javac.code.Symbol;
import com.sun.tools.javac.code.Symbol.ClassSymbol;
import com.sun.tools.javac.code.Symbol.MethodSymbol;
import com.sun.tools.javac.code.Symbol.TypeSymbol;
import com.sun.tools.javac.code.Type;
import com.sun.tools.javac.code.Type.ClassType;
import com.sun.tools.javac.code.Type.ErrorType;
import com.sun.tools.javac.code.Type.ForAll;
import com.sun.tools.javac.code.Type.MethodType;
import com.sun.tools.javac.code.Types;
import com.sun.tools.javac.tree.JCTree;
import com.sun.tools.javac.tree.JCTree.JCAnnotation;
import com.sun.tools.javac.tree.JCTree.JCClassDecl;
import com.sun.tools.javac.tree.JCTree.JCExpression;
import com.sun.tools.javac.tree.JCTree.JCFieldAccess;
import com.sun.tools.javac.tree.JCTree.JCIdent;
import com.sun.tools.javac.tree.JCTree.JCMethodInvocation;

/**
 * Handles the {@link ExtensionMethod} annotation for javac.
 */
@Provides
@HandlerPriority(66560) // 2^16 + 2^10; we must run AFTER HandleVal which is at 2^16
public class HandleExtensionMethod extends JavacAnnotationHandler<ExtensionMethod> {
	@Override
	public void handle(final AnnotationValues<ExtensionMethod> annotation, final JCAnnotation source, final JavacNode annotationNode) {
		handleExperimentalFlagUsage(annotationNode, ConfigurationKeys.EXTENSION_METHOD_FLAG_USAGE, "@ExtensionMethod");
		
		deleteAnnotationIfNeccessary(annotationNode, ExtensionMethod.class);
		JavacNode typeNode = annotationNode.up();
		boolean isClassOrEnumOrInterface = isClassOrEnumOrInterface(typeNode);
		
		if (!isClassOrEnumOrInterface) {
			annotationNode.addError("@ExtensionMethod can only be used on a class or an enum or an interface");
			return;
		}
		
		boolean suppressBaseMethods = annotation.getInstance().suppressBaseMethods();
		
		List<Object> extensionProviders = annotation.getActualExpressions("value");
		if (extensionProviders.isEmpty()) {
			annotationNode.addError(String.format("@%s has no effect since no extension types were specified.", ExtensionMethod.class.getName()));
			return;
		}
		final List<Extension> extensions = getExtensions(annotationNode, extensionProviders);
		if (extensions.isEmpty()) return;
		
		new ExtensionMethodReplaceVisitor(annotationNode, extensions, suppressBaseMethods).replace();
		
		annotationNode.rebuild();
	}
	
	
	public List<Extension> getExtensions(final JavacNode typeNode, final List<Object> extensionProviders) {
		List<Extension> extensions = new ArrayList<Extension>();
		for (Object extensionProvider : extensionProviders) {
			if (!(extensionProvider instanceof JCFieldAccess)) continue;
			JCFieldAccess provider = (JCFieldAccess) extensionProvider;
			if (!("class".equals(provider.name.toString()))) continue;
			Type providerType = CLASS.resolveMember(typeNode, provider.selected);
			if (providerType == null) continue;
			if ((providerType.tsym.flags() & (INTERFACE | ANNOTATION)) != 0) continue;
			
			extensions.add(getExtension(typeNode, (ClassType) providerType));
		}
		return extensions;
	}
	
	public Extension getExtension(final JavacNode typeNode, final ClassType extensionMethodProviderType) {
		List<MethodSymbol> extensionMethods = new ArrayList<MethodSymbol>();
		TypeSymbol tsym = extensionMethodProviderType.asElement();
		if (tsym != null) for (Symbol member : tsym.getEnclosedElements()) {
			if (member.getKind() != ElementKind.METHOD) continue;
			MethodSymbol method = (MethodSymbol) member;
			if ((method.flags() & STATIC) == 0) continue;
			if ((method.flags() & PUBLIC) == 0) continue;
			if (method.params().isEmpty()) continue;
			extensionMethods.add(method);
		}
		return new Extension(extensionMethods, tsym);
	}
	
	private static class Extension {
		final List<MethodSymbol> extensionMethods;
		final TypeSymbol extensionProvider;
		
		public Extension(List<MethodSymbol> extensionMethods, TypeSymbol extensionProvider) {
			this.extensionMethods = extensionMethods;
			this.extensionProvider = extensionProvider;
		}
	}
	
	private static class ExtensionMethodReplaceVisitor extends TreeScanner<Void, Void> {
		final JavacNode annotationNode;
		final List<Extension> extensions;
		final boolean suppressBaseMethods;
		
		public ExtensionMethodReplaceVisitor(JavacNode annotationNode, List<Extension> extensions, boolean suppressBaseMethods) {
			this.annotationNode = annotationNode;
			this.extensions = extensions;
			this.suppressBaseMethods = suppressBaseMethods;
		}
		
		public void replace() {
			annotationNode.up().get().accept(this, null);
		}
		
		@Override
		public Void visitMethodInvocation(final MethodInvocationTree tree, final Void p) {
			scan(tree.getTypeArguments(), p);
			scan(tree.getMethodSelect(), p);
			handleMethodCall((JCMethodInvocation) tree);
			scan(tree.getArguments(), p);
			return null;
		}
		
		private void handleMethodCall(final JCMethodInvocation methodCall) {
			JavacNode methodCallNode = annotationNode.getAst().get(methodCall);
			
			if (methodCallNode == null) {
				// This should mean the node does not exist in the source at all. This is the case for generated nodes, such as implicit super() calls.
				return;
			}
			
			JavacNode surroundingType = upToTypeNode(methodCallNode);
			
			TypeSymbol surroundingTypeSymbol = ((JCClassDecl)surroundingType.get()).sym;
			JCExpression receiver = receiverOf(methodCall);
			String methodName = methodNameOf(methodCall);
			
			if ("this".equals(receiver.toString()) || "this".equals(methodName) || "super".equals(methodName)) return;
			Map<JCTree, JCTree> resolution = new JavacResolution(methodCallNode.getContext()).resolveMethodMember(methodCallNode);
			
			JCTree resolvedMethodCall = resolution.get(methodCall);
			if (resolvedMethodCall == null || resolvedMethodCall.type == null) return;
			if (!suppressBaseMethods && !(resolvedMethodCall.type instanceof ErrorType)) return;
			
			JCTree resolvedReceiver = resolution.get(receiver);
			if (resolvedReceiver == null || resolvedReceiver.type == null) return;
			Type receiverType = resolvedReceiver.type;
			if (receiverType.isErroneous()) return;
			
			// Skip static method access
			Symbol sym = null;
			if (resolvedReceiver instanceof JCIdent) {
```

### File: `src/core/lombok/javac/handlers/JavacHandlerUtil.java` (localized lines: [2125, 2126, 2127])
Localized line anchors:
- Line 2125: `public static boolean isClassOrEnumOrInterface(JavacNode typeNode) {` [in `public static boolean isClassOrEnum(JavacNode typeNode) {`]
- Line 2126: `return isClassAndDoesNotHaveFlags(typeNode, Flags.ANNOTATION | RECORD);` [in `public static boolean isClassOrEnumOrInterface(JavacNode typeNode) {`]
- Line 2127: `}` [in `public static boolean isClassOrEnumOrInterface(JavacNode typeNode) {`]
```java
// --- Lines 1-45 ---
/*
 * Copyright (C) 2009-2022 The Project Lombok Authors.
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

import static com.sun.tools.javac.code.Flags.GENERATEDCONSTR;
import static lombok.core.handlers.HandlerUtil.*;
import static lombok.javac.Javac.*;
import static lombok.javac.JavacAugments.JCTree_generatedNode;

import java.lang.annotation.Annotation;
import java.lang.reflect.Constructor;
import java.lang.reflect.Field;
import java.lang.reflect.Method;
import java.lang.reflect.Modifier;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.HashMap;
import java.util.Map;
import java.util.regex.Pattern;

import com.sun.tools.javac.code.Attribute;
import com.sun.tools.javac.code.BoundKind;
import com.sun.tools.javac.code.Flags;
import com.sun.tools.javac.code.Scope;
import com.sun.tools.javac.code.Symbol;
import com.sun.tools.javac.code.Symbol.ClassSymbol;

// --- Lines 2015-2237 ---
			}
			out.append(maker.TypeParameter(tp.name, bounds));
		}
		return out.toList();
	}
	
	public static List<JCAnnotation> getTypeUseAnnotations(JCExpression from) {
		if (!JCAnnotatedTypeReflect.is(from)) return List.nil();
		return JCAnnotatedTypeReflect.getAnnotations(from);
	}
	
	public static JCExpression removeTypeUseAnnotations(JCExpression from) {
		if (!JCAnnotatedTypeReflect.is(from)) return from;
		return JCAnnotatedTypeReflect.getUnderlyingType(from);
	}
	
	public static JCExpression namePlusTypeParamsToTypeReference(JavacTreeMaker maker, JavacNode type, List<JCTypeParameter> params) {
		JCClassDecl td = (JCClassDecl) type.get();
		boolean instance = (td.mods.flags & Flags.STATIC) == 0;
		return namePlusTypeParamsToTypeReference(maker, type.up(), td.name, instance, params, List.<JCAnnotation>nil());
	}
	
	public static JCExpression namePlusTypeParamsToTypeReference(JavacTreeMaker maker, JavacNode type, List<JCTypeParameter> params, List<JCAnnotation> annotations) {
		JCClassDecl td = (JCClassDecl) type.get();
		boolean instance = (td.mods.flags & Flags.STATIC) == 0;
		return namePlusTypeParamsToTypeReference(maker, type.up(), td.name, instance, params, annotations);
	}
	
	public static JCExpression namePlusTypeParamsToTypeReference(JavacTreeMaker maker, JavacNode parentType, Name typeName, boolean instance, List<JCTypeParameter> params) {
		return namePlusTypeParamsToTypeReference(maker, parentType, typeName, instance, params, List.<JCAnnotation>nil());
	}
	
	public static JCExpression namePlusTypeParamsToTypeReference(JavacTreeMaker maker, JavacNode parentType, Name typeName, boolean instance, List<JCTypeParameter> params, List<JCAnnotation> annotations) {
		JCExpression r = null;
		if (parentType != null && parentType.getKind() == Kind.TYPE && !parentType.getName().isEmpty()) {
			JCClassDecl td = (JCClassDecl) parentType.get();
			boolean outerInstance = instance && ((td.mods.flags & Flags.STATIC) == 0);
			List<JCTypeParameter> outerParams = instance ? td.typarams : List.<JCTypeParameter>nil();
			r = namePlusTypeParamsToTypeReference(maker, parentType.up(), td.name, outerInstance, outerParams, List.<JCAnnotation>nil());
		}
		
		r = r == null ? maker.Ident(typeName) : maker.Select(r, typeName);
		if (!annotations.isEmpty()) r = JCAnnotatedTypeReflect.create(annotations, r);
		if (!params.isEmpty()) r = maker.TypeApply(r, typeParameterNames(maker, params));
		return r;
	}
	
	public static List<JCExpression> typeParameterNames(JavacTreeMaker maker, List<JCTypeParameter> params) {
		ListBuffer<JCExpression> typeArgs = new ListBuffer<JCExpression>();
		for (JCTypeParameter param : params) {
			typeArgs.append(maker.Ident(param.name));
		}
		return typeArgs.toList();
	}
	
	public static void sanityCheckForMethodGeneratingAnnotationsOnBuilderClass(JavacNode typeNode, JavacNode errorNode) {
		List<String> disallowed = List.nil();
		for (JavacNode child : typeNode.down()) {
			for (String annType : INVALID_ON_BUILDERS) {
				if (annotationTypeMatches(annType, child)) {
					int lastIndex = annType.lastIndexOf('.');
					disallowed = disallowed.append(lastIndex == -1 ? annType : annType.substring(lastIndex + 1));
				}
			}
		}
		
		int size = disallowed.size();
		if (size == 0) return;
		if (size == 1) {
			errorNode.addError("@" + disallowed.head + " is not allowed on builder classes.");
			return;
		}
		StringBuilder out = new StringBuilder();
		for (String a : disallowed) out.append("@").append(a).append(", ");
		out.setLength(out.length() - 2);
		errorNode.addError(out.append(" are not allowed on builder classes.").toString());
	}
	
	static List<JCAnnotation> copyAnnotations(List<? extends JCExpression> in) {
		ListBuffer<JCAnnotation> out = new ListBuffer<JCAnnotation>();
		for (JCExpression expr : in) {
			if (!(expr instanceof JCAnnotation)) continue;
			out.append((JCAnnotation) expr.clone());
		}
		return out.toList();
	}
	
	static List<JCAnnotation> mergeAnnotations(List<JCAnnotation> a, List<JCAnnotation> b) {
		if (a == null || a.isEmpty()) return b;
		if (b == null || b.isEmpty()) return a;
		ListBuffer<JCAnnotation> out = new ListBuffer<JCAnnotation>();
		for (JCAnnotation ann : a) out.append(ann);
		for (JCAnnotation ann : b) out.append(ann);
		return out.toList();
	}
	
	/**
	 * Returns {@code true} if the provided node is an actual class and not some other type declaration (so, not an annotation definition, interface, enum, or record).
	 */
	public static boolean isClass(JavacNode typeNode) {
		return isClassAndDoesNotHaveFlags(typeNode, Flags.INTERFACE | Flags.ENUM | Flags.ANNOTATION | RECORD);
	}
	
	/**
	 * Returns {@code true} if the provided node is an actual class or enum and not some other type declaration (so, not an annotation definition, interface, or record).
	 */
	public static boolean isClassOrEnum(JavacNode typeNode) {
		return isClassAndDoesNotHaveFlags(typeNode, Flags.INTERFACE | Flags.ANNOTATION | RECORD);
	}
	
	public static boolean isClassOrEnumOrInterface(JavacNode typeNode) {
		return isClassAndDoesNotHaveFlags(typeNode, Flags.ANNOTATION | RECORD);
	}
	
	/**
	 * Returns {@code true} if the provided node is an actual class, an enum or a record and not some other type declaration (so, not an annotation definition or interface).
	 */
	public static boolean isClassEnumOrRecord(JavacNode typeNode) {
		return isClassAndDoesNotHaveFlags(typeNode, Flags.INTERFACE | Flags.ANNOTATION);
	}
	
	/**
	 * Returns {@code true} if the provided node is a record declaration (so, not an annotation definition, interface, enum, or plain class).
	 */
	public static boolean isRecord(JavacNode typeNode) {
		return typeNode.getKind() == Kind.TYPE && (((JCClassDecl) typeNode.get()).mods.flags & RECORD) != 0;
	}
	
	public static boolean isClassAndDoesNotHaveFlags(JavacNode typeNode, long flags) {
		JCClassDecl typeDecl = null;
		if (typeNode.get() instanceof JCClassDecl) typeDecl = (JCClassDecl) typeNode.get();
		else return false;
		
		long typeDeclflags = typeDecl == null ? 0 : typeDecl.mods.flags;
		return (typeDeclflags & flags) == 0;
	}
	
	/**
	 * Returns {@code true} if the provided node supports static methods and types (top level or static class)
	 */
	public static boolean isStaticAllowed(JavacNode typeNode) {
		return typeNode.isStatic() || typeNode.up() == null || typeNode.up().getKind() == Kind.COMPILATION_UNIT || isRecord(typeNode);
	}
	
	public static JavacNode upToTypeNode(JavacNode node) {
		if (node == null) throw new NullPointerException("node");
		while ((node != null) && !(node.get() instanceof JCClassDecl)) node = node.up();
		
		return node;
	}
	
	public static List<JCExpression> cloneTypes(JavacTreeMaker maker, List<JCExpression> in, JavacNode source) {
		if (in.isEmpty()) return List.nil();
		if (in.size() == 1) return List.of(cloneType(maker, in.get(0), source));
		ListBuffer<JCExpression> lb = new ListBuffer<JCExpression>();
		for (JCExpression expr : in) lb.append(cloneType(maker, expr, source));
		return lb.toList();
	}
	
	/**
	 * Creates a full clone of a given javac AST type node. Every part is cloned (every identifier, every select, every wildcard, every type apply, every type_use annotation).
	 * 
	 * If there's any node in the tree that we don't know how to clone, that part isn't cloned. However, we wouldn't know what could possibly show up that we
	 * can't currently clone; that's just a safeguard.
	 * 
	 * This should be used if the type looks the same in the code, but resolves differently. For example, a static method that has some generics in it named after
	 * the class's own parameter, but as its a static method, the static method's notion of {@code T} is different from the class notion of {@code T}. If you're duplicating
	 * a type used in the class context, you need to use this method.
	 */
	public static JCExpression cloneType(JavacTreeMaker maker, JCExpression in, JavacNode source) {
		JCExpression out = cloneType0(maker, in);
		if (out != null) recursiveSetGeneratedBy(out, source);
		return out;
	}
	
	private static JCExpression cloneType0(JavacTreeMaker maker, JCTree in) {
		if (in == null) return null;
		
		if (in instanceof JCPrimitiveTypeTree) {
			return maker.TypeIdent(TypeTag.typeTag(in));
		}
		
		if (in instanceof JCIdent) {
			return maker.Ident(((JCIdent) in).name);
		}
		
		if (in instanceof JCFieldAccess) {
			JCFieldAccess fa = (JCFieldAccess) in;
			return maker.Select(cloneType0(maker, fa.selected), fa.name);
		}
		
		if (in instanceof JCArrayTypeTree) {
			JCArrayTypeTree att = (JCArrayTypeTree) in;
			return maker.TypeArray(cloneType0(maker, att.elemtype));
		}
		
		if (in instanceof JCTypeApply) {
			JCTypeApply ta = (JCTypeApply) in;
			ListBuffer<JCExpression> lb = new ListBuffer<JCExpression>();
			for (JCExpression typeArg : ta.arguments) {
				lb.append(cloneType0(maker, typeArg));
			}
			return maker.TypeApply(cloneType0(maker, ta.clazz), lb.toList());
		}
		
		if (in instanceof JCWildcard) {
			JCWildcard w = (JCWildcard) in;
			JCExpression newInner = cloneType0(maker, w.inner);
			TypeBoundKind newKind;
			switch (w.getKind()) {
			case SUPER_WILDCARD:
				newKind = maker.TypeBoundKind(BoundKind.SUPER);
				break;
			case EXTENDS_WILDCARD:
				newKind = maker.TypeBoundKind(BoundKind.EXTENDS);
				break;
			default:
			case UNBOUNDED_WILDCARD:
				newKind = maker.TypeBoundKind(BoundKind.UNBOUND);
				break;
			}
			return maker.Wildcard(newKind, newInner);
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
      "file": "src/core/lombok/javac/handlers/JavacHandlerUtil.java",
      "search": "public static boolean isClassOrEnumOrInterface(JavacNode typeNode) {\n\t\treturn isClassAndDoesNotHaveFlags(typeNode, Flags.ANNOTATION | RECORD);\n\t}",
      "replace": "public static boolean isClassOrEnumOrInterface(JavacNode typeNode) {\n\t\treturn isClassAndDoesNotHaveFlags(typeNode, Flags.ANNOTATION);\n\t}"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 1: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/JavacHandlerUtil.java b/src/core/lombok/javac/handlers/JavacHandlerUtil.java
index 84f106b..fc521ee 100644
--- a/src/core/lombok/javac/handlers/JavacHandlerUtil.java
+++ b/src/core/lombok/javac/handlers/JavacHandlerUtil.java
@@ -2123,7 +2123,7 @@ public class JavacHandlerUtil {
 	}
 	
 	public static boolean isClassOrEnumOrInterface(JavacNode typeNode) {
-		return isClassAndDoesNotHaveFlags(typeNode, Flags.ANNOTATION | RECORD);
+		return isClassAndDoesNotHaveFlags(typeNode, Flags.ANNOTATION);
 	}
 	
 	/**
```
</details>

## Stage-3 Verification Attempts
| Verification Attempt | Feedback Mode | Applied | F2P | P2P | Resolved | Eval Latency |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `none (zero-oracle)` | ✅ Yes | 1/1 | 2/2 | ✅ Yes | 75.88s |

### Verification Attempt 1 (Resolved)
<details>
<summary><b>Verification Attempt 1: Evaluated Patch</b></summary>

```diff
diff --git a/src/core/lombok/javac/handlers/JavacHandlerUtil.java b/src/core/lombok/javac/handlers/JavacHandlerUtil.java
index 84f106b..fc521ee 100644
--- a/src/core/lombok/javac/handlers/JavacHandlerUtil.java
+++ b/src/core/lombok/javac/handlers/JavacHandlerUtil.java
@@ -2123,7 +2123,7 @@ public class JavacHandlerUtil {
 	}
 	
 	public static boolean isClassOrEnumOrInterface(JavacNode typeNode) {
-		return isClassAndDoesNotHaveFlags(typeNode, Flags.ANNOTATION | RECORD);
+		return isClassAndDoesNotHaveFlags(typeNode, Flags.ANNOTATION);
 	}
 	
 	/**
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
### Base Commit: 8e55a957589cf1a45d6c3890c1d5d0d1b51558b0

### Problem Statement:
[BUG] @ExtensionMethod on records
**Describe the bug**
The bug is a different behavior between the eclipse plugin and the maven one: on eclipse it seems possible (i get no errors) using `@ExtensionMethod` on a `record`, while on maven I get:
`@ExtensionMethod can only be used on a class or an enum or an interface`

Generally speaking I want to be able to use `ExtensionMethod` even on `record`s.

**To Reproduce**
A simple example of the scenario:

```java
import lombok.experimental.ExtensionMethod;

@ExtensionMethod(String.class) // access String.join(delimiter, ...) as delimiter.join(...)
public record MyRecord(String foo, String bar) {
    String baz() {
        return "\n".join(foo, bar);
    }
}
```

**Expected behavior**
I can use `mvn` to build. At the moment my project relies on the version 1.18.28 of lombok 




### Deterministic Static Analysis Facts (SootUp Bytecode Extractor):
=== CLASS HIERARCHY FACT ===
Target: lombok.javac.JavacAnnotationHandler
Method Override Filter: join

Superclasses:
 - java.lang.Object

Subclasses:
 (Found 40 subclasses across 30 declaring files/containers; 0 declaring join):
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
Method Override Filter: join

Superclasses:
 - java.lang.Object

Subclasses:
 (Found 36 subclasses across 26 declaring files/containers; 0 declaring join):
 Declaring outer files/classes: lombok.eclipse.handlers.HandleAccessors, lombok.eclipse.handlers.HandleBuilder, lombok.eclipse.handlers.HandleBuilderDefault, lombok.eclipse.handlers.HandleCleanup, lombok.eclipse.handlers.HandleConstructor, lombok.eclipse.handlers.HandleData, lombok.eclipse.handlers.HandleDelegate, lombok.eclipse.handlers.HandleEqualsAndHashCode, lombok.eclipse.handlers.HandleExtensionMethod, lombok.eclipse.handlers.HandleFieldNameConstants, lombok.eclipse.handlers.HandleGetter, lombok.eclipse.handlers.HandleHelper, lombok.eclipse.handlers.HandleJacksonized, lombok.eclipse.handlers.HandleLog, lombok.eclipse.handlers.HandleNonNull, ... (+11 more)

 [Declared in file/class: lombok.eclipse.handlers.HandleAccessors] (1 subclasses):
   - lombok.eclipse.handlers.HandleAccessors

 [Declared in file/class: lombok.eclipse.handlers.HandleBuilder] (1 subclasses):
  ... (truncated for budget)

=== CLASS HIERARCHY FACT ===
Target: lombok.javac.handlers.HandleExtensionMethod
Method Override Filter: join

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
