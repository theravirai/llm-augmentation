# Fault Localization Report: `projectlombok__lombok-3371`

**Condition:** A  
**Model:** gpt-oss-120b  
**Target Commit:** `13642eb896ae6dbbaebab6df3c3758296102ead8` ([fixes #3332] Prepend jdt.core SCL to compiler SCL) [Verified Faulty Base Commit]  
**Compilation Status:** OK  
**Exact File Match:** ✅ Yes  
**All Files + Fault Region (Method or ≤25L):** ✅ Yes  

## RQ1: Localization Accuracy
| Metric | Value |
| :--- | :--- |
| File Recall | 100.0% |
| File Precision | 100.0% |
| File F1-Score | 100.0% |
| Method Hit | ❌ No (None) |
| Min Line Proximity | 0.0 lines |
| All Files + Fault Region (Method or ≤25L) | ✅ Yes |

### File Identification Details
- **Gold Files (2):** `src/core/lombok/eclipse/handlers/HandleNonNull.java, src/core/lombok/javac/handlers/HandleNonNull.java`
- **Predicted Files (2):** `src/core/lombok/javac/handlers/HandleNonNull.java, src/core/lombok/eclipse/handlers/HandleNonNull.java`
- **Matched Files (1):** `src/core/lombok/javac/handlers/HandleNonNull.java`

## RQ2: Efficiency & Cost
| Metric | Value |
| :--- | :--- |
| Tool Calls Count | 20 (20 Source, 0 SootUp MCP) |
| Prompt Tokens | 236403 |
| Completion Tokens | 3625 |
| Total Tokens | 240028 |
| Execution Latency | 89.22s |

## RQ1b: Downstream Patch Synthesis & SWE-bench Verification
| Metric | Value |
| :--- | :--- |
| Patch Generated | ✅ Yes (2 attempt(s)) |
| Container Compile / Style Check | ✅ Passed |
| Baseline Smoke Test | ✅ Passed |
| Verification Attempts | 2 (feedback: `sanitized`) |
| Initial SWE-bench Resolved (Pass@1) | ❌ No (0/1 F2P) |
| Patch Applied cleanly | ✅ Yes |
| FAIL_TO_PASS | 1/1 |
| PASS_TO_PASS | 2/2 |
| SWE-bench Resolved | ✅ Yes |
| Repair Tokens | 19080 |
| Repair Latency | 90.00s |
| Verification Latency | 151.81s |

## Step-by-Step Tool Execution Trace
| Step | Tool Type | Tool Name | Arguments | Output Preview |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Source Tool | `search_source_code` | `{"query": "@NonNull", "path": "", "file_pattern": "*.java", "max_results": 20}` | === Search Results for '@NonNull' (20 matches) === src/eclipseAgent/lombok/eclipse/agent/EclipseP... |
| 2 | Source Tool | `search_source_code` | `{"query": "record", "path": "src/core/lombok/javac/handlers", "file_pattern":...` | === Search Results for 'record' (20 matches) === src/core/lombok/javac/handlers/JavacHandlerUtil.... |
| 3 | Source Tool | `search_source_code` | `{"query": "record component @NonNull", "path": "src/core/lombok/javac/handler...` | No matches found for query 'record component @NonNull' under 'src/core/lombok/javac/handlers' acr... |
| 4 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleNonNull.java", "start_lin...` | === File: src/core/lombok/javac/handlers/HandleNonNull.java (Lines 1-250 of 346) ===    1 \| /*  ... |
| 5 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleNonNull.java", "start_lin...` | === File: src/core/lombok/javac/handlers/HandleNonNull.java (Lines 251-346 of 346) ===  251 \| 		... |
| 6 | Source Tool | `search_source_code` | `{"query": "generateNullCheck", "path": "src/core/lombok/javac/handlers", "max...` | === Search Results for 'generateNullCheck' (11 matches) === src/core/lombok/javac/handlers/Handle... |
| 7 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/JavacHandlerUtil.java", "start_...` | === File: src/core/lombok/javac/handlers/JavacHandlerUtil.java (Lines 1750-1880 of 2455) === 1750... |
| 8 | Source Tool | `search_source_code` | `{"query": "isPrimitive(", "path": "src/core/lombok/javac/handlers", "max_resu...` | === Search Results for 'isPrimitive(' (2 matches) === src/core/lombok/javac/handlers/JavacHandler... |
| 9 | Source Tool | `search_source_code` | `{"query": "boolean isPrimitive", "path": "src/core/lombok/javac/handlers", "m...` | === Search Results for 'boolean isPrimitive' (1 matches) === src/core/lombok/javac/handlers/Handl... |
| 10 | Source Tool | `search_source_code` | `{"query": "isPrimitive(", "path": "src/core/lombok/javac", "max_results": 20}` | === Search Results for 'isPrimitive(' (6 matches) === src/core/lombok/javac/JavacResolution.java:... |
| 11 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/JavacHandlerUtil.java", "start_...` | === File: src/core/lombok/javac/handlers/JavacHandlerUtil.java (Lines 1700-1760 of 2455) === 1700... |
| 12 | Source Tool | `search_source_code` | `{"query": "isPrimitive(JCTree", "path": "src/core/lombok/javac/handlers", "ma...` | No matches found for query 'isPrimitive(JCTree' under 'src/core/lombok/javac/handlers' across *.j... |
| 13 | Source Tool | `search_source_code` | `{"query": "isPrimitive(", "path": "src/core/lombok/javac/handlers", "max_resu...` | === Search Results for 'isPrimitive(' (2 matches) === src/core/lombok/javac/handlers/JavacHandler... |
| 14 | Source Tool | `search_source_code` | `{"query": "boolean isPrimitive", "path": "src/core/lombok", "max_results": 20}` | === Search Results for 'boolean isPrimitive' (5 matches) === src/core/lombok/eclipse/EclipseNode.... |
| 15 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/JavacNode.java", "start_line": 300, "end...` | === File: src/core/lombok/javac/JavacNode.java (Lines 300-360 of 380) ===  300 \| 		if (node inst... |
| 16 | Source Tool | `search_source_code` | `{"query": "HandleNonNull", "path": "src/core/lombok/eclipse/handlers", "max_r...` | === Search Results for 'HandleNonNull' (8 matches) === src/core/lombok/eclipse/handlers/HandleNon... |
| 17 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/eclipse/handlers/HandleNonNull.java", "start_l...` | === File: src/core/lombok/eclipse/handlers/HandleNonNull.java (Lines 200-300 of 426) ===  200 \| ... |
| 18 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/eclipse/handlers/HandleNonNull.java", "start_l...` | === File: src/core/lombok/eclipse/handlers/HandleNonNull.java (Lines 300-380 of 426) ===  300 \| ... |
| 19 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleNonNull.java", "start_lin...` | === File: src/core/lombok/javac/handlers/HandleNonNull.java (Lines 240-270 of 346) ===  240 \| 		... |
| 20 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/eclipse/handlers/HandleNonNull.java", "start_l...` | === File: src/core/lombok/eclipse/handlers/HandleNonNull.java (Lines 280-320 of 426) ===  280 \| ... |

## LLM Model Final Diagnosis
```json
Bug: after switch, they don't check kind; they directly use paramNode as argument. However they later assume paramNode is argument; but for TYPE_USE case, paramNode is field node, not argument, leading to cast exception? Actually they cast to Argument, which will fail and be caught, returning. So null check not added.

Thus root cause lines 286-306.

Now produce JSON.

Localized files: both files.

Classes: lombok.javac.handlers.HandleNonNull, lombok.eclipse.handlers.HandleNonNull.

Methods: handle (the method) in both classes. Fully qualified names: lombok.javac.handlers.HandleNonNull.handle, lombok.eclipse.handlers.HandleNonNull.handle (or handle0?). The bug is in handle method.

Line ranges: for javac file lines 248-260 (or 252-260). Provide range [248,260]. For eclipse file lines 286-306.

Now craft explanation.


{
  "localized_files": [
    "src/core/lombok/javac/handlers/HandleNonNull.java",
    "src/core/lombok/eclipse/handlers/HandleNonNull.java"
  ],
  "localized_classes": [
    "lombok.javac.handlers.HandleNonNull",
    "lombok.eclipse.handlers.HandleNonNull"
  ],
  "localized_methods": [
    "lombok.javac.handlers.HandleNonNull.handle",
    "lombok.eclipse.handlers.HandleNonNull.handle"
  ],
  "localized_lines": {
    "src/core/lombok/javac/handlers/HandleNonNull.java": [248, 260],
    "src/core/lombok/eclipse/handlers/HandleNonNull.java": [286, 306]
  },
  "root_cause_explanation": "The `@NonNull` handler treats annotations placed on a type use (e.g., `byte @NonNull [] bytes`) as `TYPE_USE` nodes. In both the Javac and Eclipse handlers, after the `TYPE_USE` case the code assigns `paramNode = typeNode.directUp();` (the field node) but then immediately checks `if (paramNode.getKind() != Kind.ARGUMENT) return;` (Javac) or casts `paramNode.get()` to `Argument` (Eclipse). Because a record component annotated on the array element is a field, not a method argument, the check fails and the handler returns without generating a null‑check statement. Consequently, the generated compact constructor for a record does not contain the expected NPE guard for a null primitive array. The fix is to allow `FIELD` (or record component) nodes in this path, treating them the same way as arguments when generating null checks for records."
}
```

## Stage-2 Repair Attempts
| Attempt | Verification Round | Status | Compile Check | Tokens | Latency |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 1 | `compile_passed` | ✅ Passed | 8102 | 33.16s |
| 2 | 2 | `compile_passed` | ✅ Passed | 10978 | 56.84s |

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
[BUG] @NonNull on a primitive array field on a record isn't working
**Describe the bug**
@ NonNull on a primitive array field on a record isn't working

**To Reproduce**
NamedByteArray.java
```
public record NamedByteArray(
        @NonNull String name,
        byte @NonNull[] bytes) {
}
```

NamedByteArrayTest.java
```
class NamedByteArrayTest {

    @Test void testConstructorDoesNotAcceptNulls() {
        assertThrows(NullPointerException.class, () -> new NamedByteArray(null, new byte[0]));
        // THIS ONE IS NOT WORKING!!!! NullPointerException is not thrown.
        assertThrows(NullPointerException.class, () -> new NamedByteArray("name", null));
    }

}
```

**Expected behavior**
@NonNull should throws NPE on primitive array field on a record if it is null.

**Version info:**
 - Lombok version 1.18.26
 - Java 19

**Additional information:**
If you decompile the NamedByteArray.class:
```
public record NamedByteArray(@NonNull String name, byte @NonNull [] bytes) {
    public NamedByteArray(@NonNull String name, byte @NonNull [] bytes) {
        if (name == null) {
            throw new NullPointerException("name is marked non-null but is null");
        } else {
            this.name = name;
            this.bytes = bytes;
        }
    }

.
.
.



```



### Stage-1 Fault Localization (Condition A):
- Localized files: ['src/core/lombok/javac/handlers/HandleNonNull.java', 'src/core/lombok/eclipse/handlers/HandleNonNull.java']
- Localized methods: ['lombok.javac.handlers.HandleNonNull.handle', 'lombok.eclipse.handlers.HandleNonNull.handle']
- Diagnosis summary: The `@NonNull` handler treats annotations placed on a type use (e.g., `byte @NonNull [] bytes`) as `TYPE_USE` nodes. In both the Javac and Eclipse handlers, after the `TYPE_USE` case the code assigns `paramNode = typeNode.directUp();` (the field node) but then immediately checks `if (paramNode.getKind() != Kind.ARGUMENT) return;` (Javac) or casts `paramNode.get()` to `Argument` (Eclipse). Because a record component annotated on the array element is a field, not a method argument, the check fails and the handler returns without generating a null‑check statement. Consequently, the generated compact constructor for a record does not contain the expected NPE guard for a null primitive array. The fix is to allow `FIELD` (or record component) nodes in this path, treating them the same way as arguments when generating null checks for records.

### Source Code (strictly scoped to localized files):
### File: `src/core/lombok/javac/handlers/HandleNonNull.java` (localized lines: [248, 260])
Localized line anchors:
- Line 248: `switch (annotationNode.up().getKind()) {` [in `@Override public void handle(AnnotationValues<NonNull> annotation, JCAnnotation ast, Javac`]
- Line 260: `if (paramNode.getKind() != Kind.ARGUMENT) return;`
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

import static lombok.core.handlers.HandlerUtil.handleFlagUsage;
import static lombok.javac.Javac.*;
import static lombok.javac.JavacTreeMaker.TreeTag.treeTag;
import static lombok.javac.JavacTreeMaker.TypeTag.typeTag;
import static lombok.javac.handlers.JavacHandlerUtil.*;

import java.util.ArrayList;

import com.sun.tools.javac.code.Flags;
import com.sun.tools.javac.tree.JCTree;
import com.sun.tools.javac.tree.JCTree.JCAnnotation;
import com.sun.tools.javac.tree.JCTree.JCAssert;
import com.sun.tools.javac.tree.JCTree.JCAssign;
import com.sun.tools.javac.tree.JCTree.JCBinary;
import com.sun.tools.javac.tree.JCTree.JCBlock;
import com.sun.tools.javac.tree.JCTree.JCClassDecl;
import com.sun.tools.javac.tree.JCTree.JCExpression;
import com.sun.tools.javac.tree.JCTree.JCExpressionStatement;
import com.sun.tools.javac.tree.JCTree.JCFieldAccess;
import com.sun.tools.javac.tree.JCTree.JCIdent;
import com.sun.tools.javac.tree.JCTree.JCIf;
import com.sun.tools.javac.tree.JCTree.JCLiteral;

// --- Lines 138-346 ---
						if (!isTolerate(typeNode, md)) {
							if ((md.mods.flags & COMPACT_RECORD_CONSTRUCTOR) != 0) {
								generateConstructor = false;
								answer = answer.prepend(md);
							}
						}
					}
				}
			}
		}
		
		if (generateConstructor) {
			JCMethodDecl ctr;
			if (existingCtr != null) {
				ctr = createRecordArgslessConstructor(typeNode, source, existingCtr);
			} else {
				ctr = createRecordArgslessConstructor(typeNode, source, null);
				injectMethod(typeNode, ctr);
			}
			answer = answer.prepend(ctr);
		}
		
		return answer;
	}
	
	private void addNullCheckIfNeeded(JCMethodDecl method, JavacNode paramNode, JavacNode source) {
		// Possibly, if 'declaration instanceof ConstructorDeclaration', fetch declaration.constructorCall, search it for any references to our parameter,
		// and if they exist, create a new method in the class: 'private static <T> T lombok$nullCheck(T expr, String msg) {if (expr == null) throw NPE; return expr;}' and
		// wrap all references to it in the super/this to a call to this method.
		
		JCStatement nullCheck = recursiveSetGeneratedBy(generateNullCheck(source.getTreeMaker(), paramNode, source), source);
		
		if (nullCheck == null) {
			// @NonNull applied to a primitive. Kinda pointless. Let's generate a warning.
			source.addWarning("@NonNull is meaningless on a primitive.");
			return;
		}
		
		List<JCStatement> statements = method.body.stats;
		
		String expectedName = paramNode.getName();
		
		/* Abort if the null check is already there, delving into try and synchronized statements */ {
			List<JCStatement> stats = statements;
			int idx = 0;
			while (stats.size() > idx) {
				JCStatement stat = stats.get(idx++);
				if (JavacHandlerUtil.isConstructorCall(stat)) continue;
				if (stat instanceof JCTry) {
					stats = ((JCTry) stat).body.stats;
					idx = 0;
					continue;
				}
				if (stat instanceof JCSynchronized) {
					stats = ((JCSynchronized) stat).body.stats;
					idx = 0;
					continue;
				}
				String varNameOfNullCheck = returnVarNameIfNullCheck(stat);
				if (varNameOfNullCheck == null) break;
				if (varNameOfNullCheck.equals(expectedName)) return;
			}
		}
		
		List<JCStatement> tail = statements;
		List<JCStatement> head = List.nil();
		for (JCStatement stat : statements) {
			if (JavacHandlerUtil.isConstructorCall(stat) || (JavacHandlerUtil.isGenerated(stat) && isNullCheck(stat))) {
				tail = tail.tail;
				head = head.prepend(stat);
				continue;
			}
			break;
		}
		
		List<JCStatement> newList = tail.prepend(nullCheck);
		for (JCStatement stat : head) newList = newList.prepend(stat);
		method.body.stats = newList;
		source.getAst().setChanged();
	}
	
	@Override public void handle(AnnotationValues<NonNull> annotation, JCAnnotation ast, JavacNode annotationNode) {
		handleFlagUsage(annotationNode, ConfigurationKeys.NON_NULL_FLAG_USAGE, "@NonNull");
		if (annotationNode.up().getKind() == Kind.FIELD) {
			// This is meaningless unless the field is used to generate a method (@Setter, @RequiredArgsConstructor, etc),
			// but in that case those handlers will take care of it. However, we DO check if the annotation is applied to
			// a primitive, because those handlers trigger on any annotation named @NonNull and we only want the warning
			// behaviour on _OUR_ 'lombok.NonNull'.
			
			try {
				if (isPrimitive(((JCVariableDecl) annotationNode.up().get()).vartype)) {
					annotationNode.addWarning("@NonNull is meaningless on a primitive.");
				}
			} catch (Exception ignore) {}
			
			JCVariableDecl fDecl = (JCVariableDecl) annotationNode.up().get();
			if ((fDecl.mods.flags & RECORD) != 0) {
				// well, these kinda double as parameters (of the compact constructor), so we do some work here.
				
				List<JCMethodDecl> compactConstructors = addCompactConstructorIfNeeded(annotationNode.up().up(), annotationNode);
				for (JCMethodDecl ctr : compactConstructors) {
					addNullCheckIfNeeded(ctr, annotationNode.up(), annotationNode);
				}
			}
			return;
		}
		
		JCMethodDecl declaration;
		JavacNode paramNode;
		
		switch (annotationNode.up().getKind()) {
		case ARGUMENT:
			paramNode = annotationNode.up();
			break;
		case TYPE_USE:
			JavacNode typeNode = annotationNode.directUp();
			paramNode = typeNode.directUp();
			break;
		default:
			return;
		}
		
		if (paramNode.getKind() != Kind.ARGUMENT) return;
		try {
			declaration = (JCMethodDecl) paramNode.up().get();
		} catch (Exception e) {
			return;
		}
		
		if (declaration.body == null) {
			// This used to be a warning, but as @NonNull also has a documentary purpose, better to not warn about this. Since 1.16.7
			return;
		}
		
		if ((declaration.mods.flags & (GENERATED_MEMBER | COMPACT_RECORD_CONSTRUCTOR)) != 0) {
			// The 'real' annotations are on the `record Foo(@NonNull Obj x)` part and we just see these
			// syntax-sugared over. We deal with it on the field declaration variant, as those are always there,
			// not dependent on whether you write out the compact constructor or not.
			return;
		}
		
		addNullCheckIfNeeded(declaration, paramNode, annotationNode);
	}
	
	public boolean isNullCheck(JCStatement stat) {
		return returnVarNameIfNullCheck(stat) != null;
	}
	
	/**
	 * Checks if the statement is of the form 'if (x == null) {throw WHATEVER;}' or 'assert x != null;',
	 * where the block braces are optional. If it is of this form, returns "x".
	 * If it is not of this form, returns null.
	 */
	public String returnVarNameIfNullCheck(JCStatement stat) {
		boolean isIf = stat instanceof JCIf;
		boolean isExpression = stat instanceof JCExpressionStatement;
		if (!isIf && !(stat instanceof JCAssert) && !isExpression) return null;
		
		if (isExpression) {
			/* Check if the statements contains a call to checkNotNull or requireNonNull */
			JCExpression expression = ((JCExpressionStatement) stat).expr;
			if (expression instanceof JCAssign) expression = ((JCAssign) expression).rhs;
			if (!(expression instanceof JCMethodInvocation)) return null;
			
			JCMethodInvocation invocation = (JCMethodInvocation) expression;
			JCExpression method = invocation.meth;
			Name name = null;
			if (method instanceof JCFieldAccess) {
				name = ((JCFieldAccess) method).name;
			} else if (method instanceof JCIdent) {
				name = ((JCIdent) method).name;
			}
			if (name == null || (!name.contentEquals("checkNotNull") && !name.contentEquals("requireNonNull"))) return null;
			
			if (invocation.args.isEmpty()) return null;
			JCExpression firstArgument = invocation.args.head;
			if (!(firstArgument instanceof JCIdent)) return null;
			return ((JCIdent) firstArgument).toString();
		}
		
		if (isIf) {
			/* Check that the if's statement is a throw statement, possibly in a block. */
			JCStatement then = ((JCIf) stat).thenpart;
			if (then instanceof JCBlock) {
				List<JCStatement> stats = ((JCBlock) then).stats;
				if (stats.length() == 0) return null;
				then = stats.get(0);
			}
			if (!(then instanceof JCThrow)) return null;
		}
		
		/* Check that the if's conditional is like 'x == null'. Return from this method (don't generate
		   a nullcheck) if 'x' is equal to our own variable's name: There's already a nullcheck here. */ {
			JCExpression cond = isIf ? ((JCIf) stat).cond : ((JCAssert) stat).cond;
			while (cond instanceof JCParens) cond = ((JCParens) cond).expr;
			if (!(cond instanceof JCBinary)) return null;
			JCBinary bin = (JCBinary) cond;
			if (isIf) {
				if (!CTC_EQUAL.equals(treeTag(bin))) return null;
			} else {
				if (!CTC_NOT_EQUAL.equals(treeTag(bin))) return null;
			}
			if (!(bin.lhs instanceof JCIdent)) return null;
			if (!(bin.rhs instanceof JCLiteral)) return null;
			if (!CTC_BOT.equals(typeTag(bin.rhs))) return null;
			return ((JCIdent) bin.lhs).name.toString();
		}
	}
}
```

### File: `src/core/lombok/eclipse/handlers/HandleNonNull.java` (localized lines: [286, 306])
Localized line anchors:
- Line 286: `switch (annotationNode.up().getKind()) {`
- Line 306: `try {`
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

import static lombok.core.handlers.HandlerUtil.handleFlagUsage;
import static lombok.eclipse.Eclipse.*;
import static lombok.eclipse.handlers.EclipseHandlerUtil.*;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

import org.eclipse.jdt.internal.compiler.ast.ASTNode;
import org.eclipse.jdt.internal.compiler.ast.AbstractMethodDeclaration;
import org.eclipse.jdt.internal.compiler.ast.AbstractVariableDeclaration;
import org.eclipse.jdt.internal.compiler.ast.Annotation;
import org.eclipse.jdt.internal.compiler.ast.Argument;
import org.eclipse.jdt.internal.compiler.ast.AssertStatement;
import org.eclipse.jdt.internal.compiler.ast.Assignment;
import org.eclipse.jdt.internal.compiler.ast.Block;
import org.eclipse.jdt.internal.compiler.ast.CompilationUnitDeclaration;
import org.eclipse.jdt.internal.compiler.ast.ConstructorDeclaration;
import org.eclipse.jdt.internal.compiler.ast.EqualExpression;
import org.eclipse.jdt.internal.compiler.ast.ExplicitConstructorCall;
import org.eclipse.jdt.internal.compiler.ast.Expression;
import org.eclipse.jdt.internal.compiler.ast.FieldDeclaration;

// --- Lines 176-416 ---
		}
		
		ConstructorDeclaration cd = new ConstructorDeclaration(((CompilationUnitDeclaration) typeNode.top().get()).compilationResult);
		cd.modifiers = ClassFileConstants.AccPublic;
		cd.bits = ASTNode.Bit32 | ECLIPSE_DO_NOT_TOUCH_FLAG | IsCanonicalConstructor;
		cd.selector = td.name;
		cd.constructorCall = new ExplicitConstructorCall(ExplicitConstructorCall.ImplicitSuper);
		if (recordComponents == null) recordComponents = getRecordComponents(typeNode);
		cd.arguments = new Argument[recordComponents.size()];
		cd.statements = new Statement[recordComponents.size()];
		cd.bits = IsCanonicalConstructor;
		
		for (int i = 0; i < cd.arguments.length; i++) {
			FieldDeclaration cmp = recordComponents.get(i);
			cd.arguments[i] = new Argument(cmp.name, cmp.sourceStart, cmp.type, 0);
			cd.arguments[i].bits = ASTNode.IsArgument | ASTNode.IgnoreRawTypeCheck | ASTNode.IsReachable;
			FieldReference lhs = new FieldReference(cmp.name, 0);
			lhs.receiver = new ThisReference(0, 0);
			SingleNameReference rhs = new SingleNameReference(cmp.name, 0);
			cd.statements[i] = new Assignment(lhs, rhs, cmp.sourceEnd);
		}
		
		setGeneratedBy(cd, annotationNode.get());
		for (int i = 0; i < cd.arguments.length; i++) {
			FieldDeclaration cmp = recordComponents.get(i);
			cd.arguments[i].sourceStart = cmp.sourceStart;
			cd.arguments[i].sourceEnd = cmp.sourceStart;
			cd.arguments[i].declarationSourceEnd = cmp.sourceStart;
			cd.arguments[i].declarationEnd = cmp.sourceStart;
		}
		
		td.methods[posToInsert] = cd;
		cd.annotations = addSuppressWarningsAll(typeNode, cd, cd.annotations);
		cd.annotations = addGenerated(typeNode, cd, cd.annotations);
		return typeNode.add(cd, Kind.METHOD);
	}
	
	private static char[][] getRawTypeName(TypeReference a) {
		if (a instanceof QualifiedTypeReference) return ((QualifiedTypeReference) a).tokens;
		if (a instanceof SingleTypeReference) return new char[][] {((SingleTypeReference) a).token};
		return null;
	}
	
	@Override public void handle(AnnotationValues<NonNull> annotation, Annotation ast, EclipseNode annotationNode) {
		// Generating new methods is only possible during diet parse but modifying existing methods requires a full parse.
		// As we need both for @NonNull we reset the handled flag during diet parse.
		
		if (!annotationNode.isCompleteParse()) {
			if (annotationNode.up().getKind() == Kind.FIELD) {
				//Check if this is a record and we need to generate the compact form constructor.
				EclipseNode typeNode = annotationNode.up().up();
				if (typeNode.getKind() == Kind.TYPE) {
					if (isRecord(typeNode)) {
						addCompactConstructorIfNeeded(typeNode, annotationNode);
					}
				}
			}
			
			EcjAugments.ASTNode_handled.clear(ast);
			return;
		}
		
		handle0(ast, annotationNode, false);
	}
	
	private EclipseNode findCompactConstructor(EclipseNode typeNode) {
		for (EclipseNode child : typeNode.down()) {
			if (!(child.get() instanceof ConstructorDeclaration)) continue;
			ConstructorDeclaration cd = (ConstructorDeclaration) child.get();
			if ((cd.bits & IsCanonicalConstructor) != 0 && (cd.bits & IsImplicit) == 0) return child;
		}
		
		return null;
	}
	
	private void handle0(Annotation ast, EclipseNode annotationNode, boolean force) {
		handleFlagUsage(annotationNode, ConfigurationKeys.NON_NULL_FLAG_USAGE, "@NonNull");
		
		if (annotationNode.up().getKind() == Kind.FIELD) {
			// This is meaningless unless the field is used to generate a method (@Setter, @RequiredArgsConstructor, etc),
			// but in that case those handlers will take care of it. However, we DO check if the annotation is applied to
			// a primitive, because those handlers trigger on any annotation named @NonNull and we only want the warning
			// behaviour on _OUR_ 'lombok.NonNull'.
			EclipseNode fieldNode = annotationNode.up();
			EclipseNode typeNode = fieldNode.up();
			
			try {
				if (isPrimitive(((AbstractVariableDeclaration) annotationNode.up().get()).type)) {
					annotationNode.addWarning("@NonNull is meaningless on a primitive.");
					return;
				}
			} catch (Exception ignore) {}
			
			if (isRecord(typeNode)) {
				// well, these kinda double as parameters (of the compact constructor), so we do some work here.
				// NB:Tthe diet parse run already added an explicit compact constructor if we need to take any actions.
				EclipseNode compactConstructor = findCompactConstructor(typeNode);
				
				if (compactConstructor != null) {
					addNullCheckIfNeeded((AbstractMethodDeclaration) compactConstructor.get(), (AbstractVariableDeclaration) fieldNode.get(), annotationNode);
				}
			}
			
			return;
		}
		
		Argument param;
		EclipseNode paramNode;
		AbstractMethodDeclaration declaration;
		
		switch (annotationNode.up().getKind()) {
		case ARGUMENT:
			paramNode = annotationNode.up();
			break;
		case TYPE_USE:
			EclipseNode typeNode = annotationNode.directUp();
			boolean ok = false;
			ASTNode astNode = typeNode.get();
			if (astNode instanceof TypeReference) {
				Annotation[] anns = EclipseAST.getTopLevelTypeReferenceAnnotations((TypeReference) astNode);
				if (anns == null) return;
				for (Annotation ann : anns) if (ast == ann) ok = true;
			}
			if (!ok) return;
			paramNode = typeNode.directUp();
			break;
		default:
			return;
		}
		
		try {
			param = (Argument) paramNode.get();
			declaration = (AbstractMethodDeclaration) paramNode.up().get();
		} catch (Exception e) {
			return;
		}
		
		if (!force && isGenerated(declaration)) return;
		
		if (declaration.isAbstract()) {
			// This used to be a warning, but as @NonNull also has a documentary purpose, better to not warn about this. Since 1.16.7
			return;
		}
		
		addNullCheckIfNeeded(declaration, param, annotationNode);
		paramNode.up().rebuild();
	}
	
	private void addNullCheckIfNeeded(AbstractMethodDeclaration declaration, AbstractVariableDeclaration param, EclipseNode annotationNode) {
		// Possibly, if 'declaration instanceof ConstructorDeclaration', fetch declaration.constructorCall, search it for any references to our parameter,
		// and if they exist, create a new method in the class: 'private static <T> T lombok$nullCheck(T expr, String msg) {if (expr == null) throw NPE; return expr;}' and
		// wrap all references to it in the super/this to a call to this method.
		
		Statement nullCheck = generateNullCheck(param, annotationNode, null);
		
		if (nullCheck == null) {
			// @NonNull applied to a primitive. Kinda pointless. Let's generate a warning.
			annotationNode.addWarning("@NonNull is meaningless on a primitive.");
			return;
		}
		
		if (declaration.statements == null) {
			declaration.statements = new Statement[] {nullCheck};
		} else {
			char[] expectedName = param.name;
			/* Abort if the null check is already there, delving into try and synchronized statements */ {
				Statement[] stats = declaration.statements;
				int idx = 0;
				while (stats != null && stats.length > idx) {
					Statement stat = stats[idx++];
					if (stat instanceof TryStatement) {
						stats = ((TryStatement) stat).tryBlock.statements;
						idx = 0;
						continue;
					}
					if (stat instanceof SynchronizedStatement) {
						stats = ((SynchronizedStatement) stat).block.statements;
						idx = 0;
						continue;
					}
					char[] varNameOfNullCheck = returnVarNameIfNullCheck(stat);
					if (varNameOfNullCheck == null) break;
					if (Arrays.equals(varNameOfNullCheck, expectedName)) return;
				}
			}
			
			Statement[] newStatements = new Statement[declaration.statements.length + 1];
			int skipOver = 0;
			for (Statement stat : declaration.statements) {
				if (isGenerated(stat) && isNullCheck(stat)) skipOver++;
				else break;
			}
			System.arraycopy(declaration.statements, 0, newStatements, 0, skipOver);
			System.arraycopy(declaration.statements, skipOver, newStatements, skipOver + 1, declaration.statements.length - skipOver);
			newStatements[skipOver] = nullCheck;
			declaration.statements = newStatements;
		}
	}
	
	public boolean isNullCheck(Statement stat) {
		return returnVarNameIfNullCheck(stat) != null;
	}
	
	public char[] returnVarNameIfNullCheck(Statement stat) {
		boolean isIf = stat instanceof IfStatement;
		boolean isExpression = stat instanceof Expression;
		if (!isIf && !(stat instanceof AssertStatement) && !isExpression) return null;
		
		if (isExpression) {
			/* Check if the statements contains a call to checkNotNull or requireNonNull */
			Expression expression = (Expression) stat;
			if (expression instanceof Assignment) expression = ((Assignment) expression).expression;
			if (!(expression instanceof MessageSend)) return null;
			
			MessageSend invocation = (MessageSend) expression;
			if (!Arrays.equals(invocation.selector, CHECK_NOT_NULL) && !Arrays.equals(invocation.selector, REQUIRE_NON_NULL)) return null;
			if (invocation.arguments == null || invocation.arguments.length == 0) return null;
			Expression firstArgument = invocation.arguments[0];
			if (!(firstArgument instanceof SingleNameReference)) return null;
			return ((SingleNameReference) firstArgument).token;
		}
		
		if (isIf) {
			/* Check that the if's statement is a throw statement, possibly in a block. */
			Statement then = ((IfStatement) stat).thenStatement;
			if (then instanceof Block) {
				Statement[] blockStatements = ((Block) then).statements;
				if (blockStatements == null || blockStatements.length == 0) return null;
				then = blockStatements[0];
			}
			
			if (!(then instanceof ThrowStatement)) return null;
		}
		
		/* Check that the if's conditional is like 'x == null'. Return from this method (don't generate
		   a nullcheck) if 'x' is equal to our own variable's name: There's already a nullcheck here. */ {
			Expression cond = isIf ? ((IfStatement) stat).condition : ((AssertStatement) stat).assertExpression;
			if (!(cond instanceof EqualExpression)) return null;
			EqualExpression bin = (EqualExpression) cond;
			String op = bin.operatorToString();
			if (isIf) {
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
      "file": "src/core/lombok/javac/handlers/HandleNonNull.java",
      "search": "if (paramNode.getKind() != Kind.ARGUMENT) return;",
      "replace": "if (paramNode.getKind() != Kind.ARGUMENT && paramNode.getKind() != Kind.FIELD) return;"
    },
    {
      "file": "src/core/lombok/eclipse/handlers/HandleNonNull.java",
      "search": "try {\n            param = (Argument) paramNode.get();\n            declaration = (AbstractMethodDeclaration) paramNode.up().get();\n        } catch (Exception e) {\n            return;\n        }",
      "replace": "if (paramNode.getKind() == Kind.FIELD) {\n            AbstractVariableDeclaration fieldVar = (AbstractVariableDeclaration) paramNode.get();\n            EclipseNode compactConstructor = findCompactConstructor(paramNode.up());\n            if (compactConstructor != null) {\n                addNullCheckIfNeeded((AbstractMethodDeclaration) compactConstructor.get(), fieldVar, annotationNode);\n            }\n            return;\n        }\n        try {\n            param = (Argument) paramNode.get();\n            declaration = (AbstractMethodDeclaration) paramNode.up().get();\n        } catch (Exception e) {\n            return;\n        }"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 1: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/eclipse/handlers/HandleNonNull.java b/src/core/lombok/eclipse/handlers/HandleNonNull.java
index 365eef3..a5538b2 100644
--- a/src/core/lombok/eclipse/handlers/HandleNonNull.java
+++ b/src/core/lombok/eclipse/handlers/HandleNonNull.java
@@ -303,12 +303,20 @@ public class HandleNonNull extends EclipseAnnotationHandler<NonNull> {
 			return;
 		}
 		
-		try {
-			param = (Argument) paramNode.get();
-			declaration = (AbstractMethodDeclaration) paramNode.up().get();
-		} catch (Exception e) {
-			return;
-		}
+if (paramNode.getKind() == Kind.FIELD) {
+            AbstractVariableDeclaration fieldVar = (AbstractVariableDeclaration) paramNode.get();
+            EclipseNode compactConstructor = findCompactConstructor(paramNode.up());
+            if (compactConstructor != null) {
+                addNullCheckIfNeeded((AbstractMethodDeclaration) compactConstructor.get(), fieldVar, annotationNode);
+            }
+            return;
+        }
+        try {
+            param = (Argument) paramNode.get();
+            declaration = (AbstractMethodDeclaration) paramNode.up().get();
+        } catch (Exception e) {
+            return;
+        }
 		
 		if (!force && isGenerated(declaration)) return;
 		
diff --git a/src/core/lombok/javac/handlers/HandleNonNull.java b/src/core/lombok/javac/handlers/HandleNonNull.java
index 271bedb..078e8d0 100644
--- a/src/core/lombok/javac/handlers/HandleNonNull.java
+++ b/src/core/lombok/javac/handlers/HandleNonNull.java
@@ -257,7 +257,7 @@ public class HandleNonNull extends JavacAnnotationHandler<NonNull> {
 			return;
 		}
 		
-		if (paramNode.getKind() != Kind.ARGUMENT) return;
+		if (paramNode.getKind() != Kind.ARGUMENT && paramNode.getKind() != Kind.FIELD) return;
 		try {
 			declaration = (JCMethodDecl) paramNode.up().get();
 		} catch (Exception e) {
```
</details>

### Repair Attempt 2 (`compile_passed`)
<details>
<summary><b>Attempt 2: User Prompt</b></summary>

```text
Your previous patch failed Stage-3 SWE-bench verification tests.
Previous patch that was evaluated:
```diff
diff --git a/src/core/lombok/eclipse/handlers/HandleNonNull.java b/src/core/lombok/eclipse/handlers/HandleNonNull.java
index 365eef3..a5538b2 100644
--- a/src/core/lombok/eclipse/handlers/HandleNonNull.java
+++ b/src/core/lombok/eclipse/handlers/HandleNonNull.java
@@ -303,12 +303,20 @@ public class HandleNonNull extends EclipseAnnotationHandler<NonNull> {
 			return;
 		}
 		
-		try {
-			param = (Argument) paramNode.get();
-			declaration = (AbstractMethodDeclaration) paramNode.up().get();
-		} catch (Exception e) {
-			return;
-		}
+if (paramNode.getKind() == Kind.FIELD) {
+            AbstractVariableDeclaration fieldVar = (AbstractVariableDeclaration) paramNode.get();
+            EclipseNode compactConstructor = findCompactConstructor(paramNode.up());
+            if (compactConstructor != null) {
+                addNullCheckIfNeeded((AbstractMethodDeclaration) compactConstructor.get(), fieldVar, annotationNode);
+            }
+            return;
+        }
+        try {
+            param = (Argument) paramNode.get();
+            declaration = (AbstractMethodDeclaration) paramNode.up().get();
+        } catch (Exception e) {
+            return;
+        }
 		
 		if (!force && isGenerated(declaration)) return;
 		
diff --git a/src/core/lombok/javac/handlers/HandleNonNull.java b/src/core/lombok/javac/handlers/HandleNonNull.java
index 271bedb..078e8d0 100644
--- a/src/core/lombok/javac/handlers/HandleNonNull.java
+++ b/src/core/lombok/javac/handlers/HandleNonNull.java
@@ -257,7 +257,7 @@ public class HandleNonNull extends JavacAnnotationHandler<NonNull> {
 			return;
 		}
 		
-		if (paramNode.getKind() != Kind.ARGUMENT) return;
+		if (paramNode.getKind() != Kind.ARGUMENT && paramNode.getKind() != Kind.FIELD) return;
 		try {
 			declaration = (JCMethodDecl) paramNode.up().get();
 		} catch (Exception e) {
```
Verification feedback (sanitized):
```text
Stage-3 SWE-bench Verification Failed:
- Patch applied cleanly: Yes
- FAIL_TO_PASS: 0/1 passed
- PASS_TO_PASS: 2/2 passed
- Summary: Failed 1/1 FAIL_TO_PASS test(s)
- Failing FAIL_TO_PASS entries: javac-NonNullOnRecordTypeUse.java(lombok.transform.TestWithDelombok)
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
      "file": "src/core/lombok/javac/handlers/HandleNonNull.java",
      "search": "if (paramNode.getKind() != Kind.ARGUMENT) return;\n\t\ttry {\n\t\t\tdeclaration = (JCMethodDecl) paramNode.up().get();\n\t\t} catch (Exception e) {\n\t\t\treturn;\n\t\t}\n\n\t\tif (declaration.body == null) {\n\t\t\t// This used to be a warning, but as @NonNull also has a documentary purpose, better to not warn about this. Since 1.16.7\n\t\t\treturn;\n\t\t}\n\n\t\tif ((declaration.mods.flags & (GENERATED_MEMBER | COMPACT_RECORD_CONSTRUCTOR)) != 0) {\n\t\t\t// The 'real' annotations are on the `record Foo(@NonNull Obj x)` part and we just see these\n\t\t\t// syntax-sugared over. We deal with it on the field declaration variant, as those are always there,\n\t\t\t// not dependent on whether you write out the compact constructor or not.\n\t\t\treturn;\n\t\t}\n\n\t\taddNullCheckIfNeeded(declaration, paramNode, annotationNode);",
      "replace": "if (paramNode.getKind() == Kind.ARGUMENT) {\n\t\t\ttry {\n\t\t\t\tdeclaration = (JCMethodDecl) paramNode.up().get();\n\t\t\t} catch (Exception e) {\n\t\t\t\treturn;\n\t\t\t}\n\n\t\t\tif (declaration.body == null) {\n\t\t\t\t// This used to be a warning, but as @NonNull also has a documentary purpose, better to not warn about this. Since 1.16.7\n\t\t\t\treturn;\n\t\t\t}\n\n\t\t\tif ((declaration.mods.flags & (GENERATED_MEMBER | COMPACT_RECORD_CONSTRUCTOR)) != 0) {\n\t\t\t\t// The 'real' annotations are on the `record Foo(@NonNull Obj x)` part and we just see these\n\t\t\t\t// syntax-sugared over. We deal with it on the field declaration variant, as those are always there,\n\t\t\t\t// not dependent on whether you write out the compact constructor or not.\n\t\t\t\treturn;\n\t\t\t}\n\n\t\t\taddNullCheckIfNeeded(declaration, paramNode, annotationNode);\n\t\t\treturn;\n\t\t}\n\t\tif (paramNode.getKind() == Kind.FIELD) {\n\t\t\t// Record component field annotated via TYPE_USE – add null‑check to the compact constructor(s).\n\t\t\tJavacNode typeNode = paramNode.up();\n\t\t\tList<JCMethodDecl> compactConstructors = addCompactConstructorIfNeeded(typeNode, annotationNode);\n\t\t\tfor (JCMethodDecl ctr : compactConstructors) {\n\t\t\t\taddNullCheckIfNeeded(ctr, paramNode, annotationNode);\n\t\t\t}\n\t\t}"
    },
    {
      "file": "src/core/lombok/eclipse/handlers/HandleNonNull.java",
      "search": "try {\n\t\t\tparam = (Argument) paramNode.get();\n\t\t\tdeclaration = (AbstractMethodDeclaration) paramNode.up().get();\n\t\t} catch (Exception e) {\n\t\t\treturn;\n\t\t}",
      "replace": "if (paramNode.getKind() == Kind.FIELD) {\n\t\t\tAbstractVariableDeclaration fieldVar = (AbstractVariableDeclaration) paramNode.get();\n\t\t\tEclipseNode compactConstructor = findCompactConstructor(paramNode.up());\n\t\t\tif (compactConstructor != null) {\n\t\t\t\taddNullCheckIfNeeded((AbstractMethodDeclaration) compactConstructor.get(), fieldVar, annotationNode);\n\t\t\t}\n\t\t\treturn;\n\t\t}\n\t\ttry {\n\t\t\tparam = (Argument) paramNode.get();\n\t\t\tdeclaration = (AbstractMethodDeclaration) paramNode.up().get();\n\t\t} catch (Exception e) {\n\t\t\treturn;\n\t\t}"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 2: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/eclipse/handlers/HandleNonNull.java b/src/core/lombok/eclipse/handlers/HandleNonNull.java
index 365eef3..b1a2f11 100644
--- a/src/core/lombok/eclipse/handlers/HandleNonNull.java
+++ b/src/core/lombok/eclipse/handlers/HandleNonNull.java
@@ -303,6 +303,14 @@ public class HandleNonNull extends EclipseAnnotationHandler<NonNull> {
 			return;
 		}
 		
+		if (paramNode.getKind() == Kind.FIELD) {
+			AbstractVariableDeclaration fieldVar = (AbstractVariableDeclaration) paramNode.get();
+			EclipseNode compactConstructor = findCompactConstructor(paramNode.up());
+			if (compactConstructor != null) {
+				addNullCheckIfNeeded((AbstractMethodDeclaration) compactConstructor.get(), fieldVar, annotationNode);
+			}
+			return;
+		}
 		try {
 			param = (Argument) paramNode.get();
 			declaration = (AbstractMethodDeclaration) paramNode.up().get();
diff --git a/src/core/lombok/javac/handlers/HandleNonNull.java b/src/core/lombok/javac/handlers/HandleNonNull.java
index 271bedb..02ede95 100644
--- a/src/core/lombok/javac/handlers/HandleNonNull.java
+++ b/src/core/lombok/javac/handlers/HandleNonNull.java
@@ -257,26 +257,36 @@ public class HandleNonNull extends JavacAnnotationHandler<NonNull> {
 			return;
 		}
 		
-		if (paramNode.getKind() != Kind.ARGUMENT) return;
-		try {
-			declaration = (JCMethodDecl) paramNode.up().get();
-		} catch (Exception e) {
-			return;
-		}
-		
-		if (declaration.body == null) {
-			// This used to be a warning, but as @NonNull also has a documentary purpose, better to not warn about this. Since 1.16.7
+if (paramNode.getKind() == Kind.ARGUMENT) {
+			try {
+				declaration = (JCMethodDecl) paramNode.up().get();
+			} catch (Exception e) {
+				return;
+			}
+
+			if (declaration.body == null) {
+				// This used to be a warning, but as @NonNull also has a documentary purpose, better to not warn about this. Since 1.16.7
+				return;
+			}
+
+			if ((declaration.mods.flags & (GENERATED_MEMBER | COMPACT_RECORD_CONSTRUCTOR)) != 0) {
+				// The 'real' annotations are on the `record Foo(@NonNull Obj x)` part and we just see these
+				// syntax-sugared over. We deal with it on the field declaration variant, as those are always there,
+				// not dependent on whether you write out the compact constructor or not.
+				return;
+			}
+
+			addNullCheckIfNeeded(declaration, paramNode, annotationNode);
 			return;
 		}
-		
-		if ((declaration.mods.flags & (GENERATED_MEMBER | COMPACT_RECORD_CONSTRUCTOR)) != 0) {
-			// The 'real' annotations are on the `record Foo(@NonNull Obj x)` part and we just see these
-			// syntax-sugared over. We deal with it on the field declaration variant, as those are always there,
-			// not dependent on whether you write out the compact constructor or not.
-			return;
+		if (paramNode.getKind() == Kind.FIELD) {
+			// Record component field annotated via TYPE_USE – add null‑check to the compact constructor(s).
+			JavacNode typeNode = paramNode.up();
+			List<JCMethodDecl> compactConstructors = addCompactConstructorIfNeeded(typeNode, annotationNode);
+			for (JCMethodDecl ctr : compactConstructors) {
+				addNullCheckIfNeeded(ctr, paramNode, annotationNode);
+			}
 		}
-		
-		addNullCheckIfNeeded(declaration, paramNode, annotationNode);
 	}
 	
 	public boolean isNullCheck(JCStatement stat) {
```
</details>

## Stage-3 Verification Attempts
| Verification Attempt | Feedback Mode | Applied | F2P | P2P | Resolved | Eval Latency |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `none (zero-oracle)` | ✅ Yes | 0/1 | 2/2 | ❌ No | 75.25s |
| 2 | `sanitized` | ✅ Yes | 1/1 | 2/2 | ✅ Yes | 76.55s |

### Verification Attempt 1 (Failed)
- **Failure Reason:** Failed 1/1 FAIL_TO_PASS test(s)
<details>
<summary><b>Verification Attempt 1: Evaluated Patch</b></summary>

```diff
diff --git a/src/core/lombok/eclipse/handlers/HandleNonNull.java b/src/core/lombok/eclipse/handlers/HandleNonNull.java
index 365eef3..a5538b2 100644
--- a/src/core/lombok/eclipse/handlers/HandleNonNull.java
+++ b/src/core/lombok/eclipse/handlers/HandleNonNull.java
@@ -303,12 +303,20 @@ public class HandleNonNull extends EclipseAnnotationHandler<NonNull> {
 			return;
 		}
 		
-		try {
-			param = (Argument) paramNode.get();
-			declaration = (AbstractMethodDeclaration) paramNode.up().get();
-		} catch (Exception e) {
-			return;
-		}
+if (paramNode.getKind() == Kind.FIELD) {
+            AbstractVariableDeclaration fieldVar = (AbstractVariableDeclaration) paramNode.get();
+            EclipseNode compactConstructor = findCompactConstructor(paramNode.up());
+            if (compactConstructor != null) {
+                addNullCheckIfNeeded((AbstractMethodDeclaration) compactConstructor.get(), fieldVar, annotationNode);
+            }
+            return;
+        }
+        try {
+            param = (Argument) paramNode.get();
+            declaration = (AbstractMethodDeclaration) paramNode.up().get();
+        } catch (Exception e) {
+            return;
+        }
 		
 		if (!force && isGenerated(declaration)) return;
 		
diff --git a/src/core/lombok/javac/handlers/HandleNonNull.java b/src/core/lombok/javac/handlers/HandleNonNull.java
index 271bedb..078e8d0 100644
--- a/src/core/lombok/javac/handlers/HandleNonNull.java
+++ b/src/core/lombok/javac/handlers/HandleNonNull.java
@@ -257,7 +257,7 @@ public class HandleNonNull extends JavacAnnotationHandler<NonNull> {
 			return;
 		}
 		
-		if (paramNode.getKind() != Kind.ARGUMENT) return;
+		if (paramNode.getKind() != Kind.ARGUMENT && paramNode.getKind() != Kind.FIELD) return;
 		try {
 			declaration = (JCMethodDecl) paramNode.up().get();
 		} catch (Exception e) {
```
</details>

### Verification Attempt 2 (Resolved)
<details>
<summary><b>Verification Attempt 2: Feedback Sent to LLM</b></summary>

```text
Stage-3 SWE-bench Verification Failed:
- Patch applied cleanly: Yes
- FAIL_TO_PASS: 0/1 passed
- PASS_TO_PASS: 2/2 passed
- Summary: Failed 1/1 FAIL_TO_PASS test(s)
- Failing FAIL_TO_PASS entries: javac-NonNullOnRecordTypeUse.java(lombok.transform.TestWithDelombok)
```
</details>

<details>
<summary><b>Verification Attempt 2: Evaluated Patch</b></summary>

```diff
diff --git a/src/core/lombok/eclipse/handlers/HandleNonNull.java b/src/core/lombok/eclipse/handlers/HandleNonNull.java
index 365eef3..b1a2f11 100644
--- a/src/core/lombok/eclipse/handlers/HandleNonNull.java
+++ b/src/core/lombok/eclipse/handlers/HandleNonNull.java
@@ -303,6 +303,14 @@ public class HandleNonNull extends EclipseAnnotationHandler<NonNull> {
 			return;
 		}
 		
+		if (paramNode.getKind() == Kind.FIELD) {
+			AbstractVariableDeclaration fieldVar = (AbstractVariableDeclaration) paramNode.get();
+			EclipseNode compactConstructor = findCompactConstructor(paramNode.up());
+			if (compactConstructor != null) {
+				addNullCheckIfNeeded((AbstractMethodDeclaration) compactConstructor.get(), fieldVar, annotationNode);
+			}
+			return;
+		}
 		try {
 			param = (Argument) paramNode.get();
 			declaration = (AbstractMethodDeclaration) paramNode.up().get();
diff --git a/src/core/lombok/javac/handlers/HandleNonNull.java b/src/core/lombok/javac/handlers/HandleNonNull.java
index 271bedb..02ede95 100644
--- a/src/core/lombok/javac/handlers/HandleNonNull.java
+++ b/src/core/lombok/javac/handlers/HandleNonNull.java
@@ -257,26 +257,36 @@ public class HandleNonNull extends JavacAnnotationHandler<NonNull> {
 			return;
 		}
 		
-		if (paramNode.getKind() != Kind.ARGUMENT) return;
-		try {
-			declaration = (JCMethodDecl) paramNode.up().get();
-		} catch (Exception e) {
-			return;
-		}
-		
-		if (declaration.body == null) {
-			// This used to be a warning, but as @NonNull also has a documentary purpose, better to not warn about this. Since 1.16.7
+if (paramNode.getKind() == Kind.ARGUMENT) {
+			try {
+				declaration = (JCMethodDecl) paramNode.up().get();
+			} catch (Exception e) {
+				return;
+			}
+
+			if (declaration.body == null) {
+				// This used to be a warning, but as @NonNull also has a documentary purpose, better to not warn about this. Since 1.16.7
+				return;
+			}
+
+			if ((declaration.mods.flags & (GENERATED_MEMBER | COMPACT_RECORD_CONSTRUCTOR)) != 0) {
+				// The 'real' annotations are on the `record Foo(@NonNull Obj x)` part and we just see these
+				// syntax-sugared over. We deal with it on the field declaration variant, as those are always there,
+				// not dependent on whether you write out the compact constructor or not.
+				return;
+			}
+
+			addNullCheckIfNeeded(declaration, paramNode, annotationNode);
 			return;
 		}
-		
-		if ((declaration.mods.flags & (GENERATED_MEMBER | COMPACT_RECORD_CONSTRUCTOR)) != 0) {
-			// The 'real' annotations are on the `record Foo(@NonNull Obj x)` part and we just see these
-			// syntax-sugared over. We deal with it on the field declaration variant, as those are always there,
-			// not dependent on whether you write out the compact constructor or not.
-			return;
+		if (paramNode.getKind() == Kind.FIELD) {
+			// Record component field annotated via TYPE_USE – add null‑check to the compact constructor(s).
+			JavacNode typeNode = paramNode.up();
+			List<JCMethodDecl> compactConstructors = addCompactConstructorIfNeeded(typeNode, annotationNode);
+			for (JCMethodDecl ctr : compactConstructors) {
+				addNullCheckIfNeeded(ctr, paramNode, annotationNode);
+			}
 		}
-		
-		addNullCheckIfNeeded(declaration, paramNode, annotationNode);
 	}
 	
 	public boolean isNullCheck(JCStatement stat) {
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
### Base Commit: 13642eb896ae6dbbaebab6df3c3758296102ead8

### Problem Statement:
[BUG] @NonNull on a primitive array field on a record isn't working
**Describe the bug**
@ NonNull on a primitive array field on a record isn't working

**To Reproduce**
NamedByteArray.java
```
public record NamedByteArray(
        @NonNull String name,
        byte @NonNull[] bytes) {
}
```

NamedByteArrayTest.java
```
class NamedByteArrayTest {

    @Test void testConstructorDoesNotAcceptNulls() {
        assertThrows(NullPointerException.class, () -> new NamedByteArray(null, new byte[0]));
        // THIS ONE IS NOT WORKING!!!! NullPointerException is not thrown.
        assertThrows(NullPointerException.class, () -> new NamedByteArray("name", null));
    }

}
```

**Expected behavior**
@NonNull should throws NPE on primitive array field on a record if it is null.

**Version info:**
 - Lombok version 1.18.26
 - Java 19

**Additional information:**
If you decompile the NamedByteArray.class:
```
public record NamedByteArray(@NonNull String name, byte @NonNull [] bytes) {
    public NamedByteArray(@NonNull String name, byte @NonNull [] bytes) {
        if (name == null) {
            throw new NullPointerException("name is marked non-null but is null");
        } else {
            this.name = name;
            this.bytes = bytes;
        }
    }

.
.
.



```



### Task Instructions:
Analyze the Java source code for the reported issue above.
Use the repository navigation and inspection tools (find_files, list_directory, search_source_code, read_source_file) to explore and inspect the relevant classes and methods.
Determine the exact root-cause bug locations across the repository.
Remember that bugs in object-oriented Java may span multiple files and classes.
Produce your localization diagnosis in the required JSON format.
```
</details>
