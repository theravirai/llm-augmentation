# Fault Localization Report: `projectlombok__lombok-3371`

**Condition:** C  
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
| Method Hit | ✅ Yes (handle0) |
| Min Line Proximity | 0.0 lines |
| All Files + Fault Region (Method or ≤25L) | ✅ Yes |

### File Identification Details
- **Gold Files (2):** `src/core/lombok/eclipse/handlers/HandleNonNull.java, src/core/lombok/javac/handlers/HandleNonNull.java`
- **Predicted Files (2):** `src/core/lombok/javac/handlers/HandleNonNull.java, src/core/lombok/eclipse/handlers/HandleNonNull.java`
- **Matched Files (1):** `src/core/lombok/javac/handlers/HandleNonNull.java`

## RQ2: Efficiency & Cost
| Metric | Value |
| :--- | :--- |
| Tool Calls Count | 11 (10 Source, 1 SootUp MCP) |
| Prompt Tokens | 113541 |
| Completion Tokens | 3256 |
| Total Tokens | 116797 |
| Execution Latency | 47.77s |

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
| Repair Tokens | 9295 |
| Repair Latency | 50.39s |
| Verification Latency | 73.57s |

## Step-by-Step Tool Execution Trace
| Step | Tool Type | Tool Name | Arguments | Output Preview |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Source Tool | `search_source_code` | `{"query": "@NonNull", "path": "", "file_pattern": "*.java", "max_results": 20}` | === Search Results for '@NonNull' (20 matches) === src/eclipseAgent/lombok/eclipse/agent/EclipseP... |
| 2 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleNonNull.java", "start_lin...` | === File: src/core/lombok/javac/handlers/HandleNonNull.java (Lines 150-260 of 346) ===  150 \| 		... |
| 3 | Source Tool | `search_source_code` | `{"query": "generateNullCheck", "path": "src/core/lombok/javac/handlers", "fil...` | === Search Results for 'generateNullCheck' (11 matches) === src/core/lombok/javac/handlers/Handle... |
| 4 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/JavacHandlerUtil.java", "start_...` | === File: src/core/lombok/javac/handlers/JavacHandlerUtil.java (Lines 1780-1860 of 2455) === 1780... |
| 5 | SootUp MCP | `sootup_find_invocations` | `{"target_class": "lombok.javac.handlers.HandleNonNull", "target_method": "add...` | === INVOCATION SITE FACT === Target Method: lombok.javac.handlers.HandleNonNull.addNullCheckIfNee... |
| 6 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/eclipse/handlers/HandleNonNull.java", "start_l...` | === File: src/core/lombok/eclipse/handlers/HandleNonNull.java (Lines 200-260 of 426) ===  200 \| ... |
| 7 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/eclipse/handlers/HandleNonNull.java", "start_l...` | === File: src/core/lombok/eclipse/handlers/HandleNonNull.java (Lines 260-340 of 426) ===  260 \| ... |
| 8 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/eclipse/handlers/HandleNonNull.java", "start_l...` | === File: src/core/lombok/eclipse/handlers/HandleNonNull.java (Lines 340-420 of 426) ===  340 \| ... |
| 9 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/eclipse/handlers/HandleNonNull.java", "start_l...` | === File: src/core/lombok/eclipse/handlers/HandleNonNull.java (Lines 420-426 of 426) ===  420 \| ... |
| 10 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleNonNull.java", "start_lin...` | === File: src/core/lombok/javac/handlers/HandleNonNull.java (Lines 240-320 of 346) ===  240 \| 		... |
| 11 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/eclipse/handlers/HandleNonNull.java", "start_l...` | Already read lines 300-320 of 'src/core/lombok/eclipse/handlers/HandleNonNull.java' earlier in th... |

## LLM Model Final Diagnosis
```json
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
    "lombok.eclipse.handlers.HandleNonNull.handle0"
  ],
  "localized_lines": {
    "src/core/lombok/javac/handlers/HandleNonNull.java": [252, 253, 254, 255, 256, 257, 258, 259, 260],
    "src/core/lombok/eclipse/handlers/HandleNonNull.java": [306, 307, 308, 309, 310, 311]
  },
  "root_cause_explanation": "Both the Javac and Eclipse handlers for @NonNull treat a record component annotated with @NonNull as a normal field only when the annotation node’s parent kind is `FIELD`. When the annotation is placed on the array component type (e.g., `byte @NonNull [] bytes`), the annotation node’s parent is `TYPE_USE`. In `HandleNonNull.handle` (Javac) the code switches on the parent kind, maps `TYPE_USE` to the field node, but then immediately discards it because it expects the node kind to be `ARGUMENT` (line 260). Consequently the method returns without adding a null‑check. In the Eclipse version a similar path occurs: after handling `TYPE_USE` the code attempts to cast the field node to `Argument` (lines 306‑311). The cast fails, an exception is caught, and the method returns, again skipping the null‑check insertion. Because the null‑check generation is bypassed, the generated compact constructor for a record does not contain a `if (bytes == null) throw new NullPointerException(...)` statement, so `new NamedByteArray(\"name\", null)` does not throw as expected. The fix is to treat `TYPE_USE` on a record component the same as a `FIELD` case (or to adjust the logic to correctly locate the corresponding parameter/field and invoke `addNullCheckIfNeeded`)."
}
```

## Stage-2 Repair Attempts
| Attempt | Verification Round | Status | Compile Check | Tokens | Latency |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 1 | `compile_passed` | ✅ Passed | 9295 | 50.39s |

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



### Stage-1 Fault Localization (Condition C):
- Localized files: ['src/core/lombok/javac/handlers/HandleNonNull.java', 'src/core/lombok/eclipse/handlers/HandleNonNull.java']
- Localized methods: ['lombok.javac.handlers.HandleNonNull.handle', 'lombok.eclipse.handlers.HandleNonNull.handle0']
- Diagnosis summary: Both the Javac and Eclipse handlers for @NonNull treat a record component annotated with @NonNull as a normal field only when the annotation node’s parent kind is `FIELD`. When the annotation is placed on the array component type (e.g., `byte @NonNull [] bytes`), the annotation node’s parent is `TYPE_USE`. In `HandleNonNull.handle` (Javac) the code switches on the parent kind, maps `TYPE_USE` to the field node, but then immediately discards it because it expects the node kind to be `ARGUMENT` (line 260). Consequently the method returns without adding a null‑check. In the Eclipse version a similar path occurs: after handling `TYPE_USE` the code attempts to cast the field node to `Argument` (lines 306‑311). The cast fails, an exception is caught, and the method returns, again skipping the null‑check insertion. Because the null‑check generation is bypassed, the generated compact constructor for a record does not contain a `if (bytes == null) throw new NullPointerException(...)` statement, so `new NamedByteArray("name", null)` does not throw as expected. The fix is to treat `TYPE_USE` on a record component the same as a `FIELD` case (or to adjust the logic to correctly locate the corresponding parameter/field and invoke `addNullCheckIfNeeded`).

### Source Code (strictly scoped to localized files):
### File: `src/core/lombok/javac/handlers/HandleNonNull.java` (localized lines: [252, 253, 254, 255, 256, 257, 258, 259, 260])
Localized line anchors:
- Line 252: `case TYPE_USE:` [in `@Override public void handle(AnnotationValues<NonNull> annotation, JCAnnotation ast, Javac`]
- Line 253: `JavacNode typeNode = annotationNode.directUp();`
- Line 254: `paramNode = typeNode.directUp();`
- Line 255: `break;`
- Line 256: `default:`
- Line 257: `return;`
- Line 258: `}`
- Line 259: ``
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

// --- Lines 142-346 ---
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

### File: `src/core/lombok/eclipse/handlers/HandleNonNull.java` (localized lines: [306, 307, 308, 309, 310, 311])
Localized line anchors:
- Line 306: `try {`
- Line 307: `param = (Argument) paramNode.get();`
- Line 308: `declaration = (AbstractMethodDeclaration) paramNode.up().get();`
- Line 309: `} catch (Exception e) {`
- Line 310: `return;`
- Line 311: `}`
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

// --- Lines 196-421 ---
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
				if (!"==".equals(op)) return null;
			} else {
				if (!"!=".equals(op)) return null;
			}
			if (!(bin.left instanceof SingleNameReference)) return null;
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
      "search": "if (paramNode.getKind() != Kind.ARGUMENT) return;\n\t\ttry {\n\t\t\tdeclaration = (JCMethodDecl) paramNode.up().get();\n\t\t} catch (Exception e) {\n\t\t\treturn;\n\t\t}\n\n\t\tif (declaration.body == null) {\n\t\t\t// This used to be a warning, but as @NonNull also has a documentary purpose, better to not warn about this. Since 1.16.7\n\t\t\treturn;\n\t\t}\n\n\t\tif ((declaration.mods.flags & (GENERATED_MEMBER | COMPACT_RECORD_CONSTRUCTOR)) != 0) {\n\t\t\t// The 'real' annotations are on the `record Foo(@NonNull Obj x)` part and we just see these\n\t\t\t// syntax-sugared over. We deal with it on the field declaration variant, as those are always there,\n\t\t\t// not dependent on whether you write out the compact constructor or not.\n\t\t\treturn;\n\t\t}\n\n\t\taddNullCheckIfNeeded(declaration, paramNode, annotationNode);",
      "replace": "if (paramNode.getKind() == Kind.ARGUMENT) {\n\t\t\ttry {\n\t\t\t\tdeclaration = (JCMethodDecl) paramNode.up().get();\n\t\t\t} catch (Exception e) {\n\t\t\t\treturn;\n\t\t\t}\n\n\t\t\tif (declaration.body == null) {\n\t\t\t\t// This used to be a warning, but as @NonNull also has a documentary purpose, better to not warn about this. Since 1.16.7\n\t\t\t\treturn;\n\t\t\t}\n\n\t\t\tif ((declaration.mods.flags & (GENERATED_MEMBER | COMPACT_RECORD_CONSTRUCTOR)) != 0) {\n\t\t\t\t// The 'real' annotations are on the `record Foo(@NonNull Obj x)` part and we just see these\n\t\t\t\t// syntax-sugared over. We deal with it on the field declaration variant, as those are always there,\n\t\t\t\t// not dependent on whether you write out the compact constructor or not.\n\t\t\t\treturn;\n\t\t\t}\n\n\t\t\taddNullCheckIfNeeded(declaration, paramNode, annotationNode);\n\t\t} else if (paramNode.getKind() == Kind.FIELD) {\n\t\t\t// Record component annotated on the type use; treat it like a field annotation.\n\t\t\tList<JCMethodDecl> compactConstructors = addCompactConstructorIfNeeded(paramNode.up(), annotationNode);\n\t\t\tfor (JCMethodDecl ctr : compactConstructors) {\n\t\t\t\taddNullCheckIfNeeded(ctr, paramNode, annotationNode);\n\t\t\t}\n\t\t}\n"
    },
    {
      "file": "src/core/lombok/eclipse/handlers/HandleNonNull.java",
      "search": "try {\n\t\t\tparam = (Argument) paramNode.get();\n\t\t\tdeclaration = (AbstractMethodDeclaration) paramNode.up().get();\n\t\t} catch (Exception e) {\n\t\t\treturn;\n\t\t}\n\n\t\tif (!force && isGenerated(declaration)) return;\n\n\t\tif (declaration.isAbstract()) {\n\t\t\t// This used to be a warning, but as @NonNull also has a documentary purpose, better to not warn about this. Since 1.16.7\n\t\t\treturn;\n\t\t}\n\n\t\taddNullCheckIfNeeded(declaration, param, annotationNode);\n\t\tparamNode.up().rebuild();",
      "replace": "if (paramNode.getKind() == Kind.ARGUMENT) {\n\t\t\ttry {\n\t\t\t\tparam = (Argument) paramNode.get();\n\t\t\t\tdeclaration = (AbstractMethodDeclaration) paramNode.up().get();\n\t\t\t} catch (Exception e) {\n\t\t\t\treturn;\n\t\t\t}\n\n\t\t\tif (!force && isGenerated(declaration)) return;\n\n\t\t\tif (declaration.isAbstract()) {\n\t\t\t\t// This used to be a warning, but as @NonNull also has a documentary purpose, better to not warn about this. Since 1.16.7\n\t\t\t\treturn;\n\t\t\t}\n\n\t\t\taddNullCheckIfNeeded(declaration, param, annotationNode);\n\t\t\tparamNode.up().rebuild();\n\t\t} else if (paramNode.getKind() == Kind.FIELD) {\n\t\t\t// Record component annotated on the type use; treat it like a field annotation.\n\t\t\tEclipseNode typeNode = paramNode.up();\n\t\t\tEclipseNode compactConstructor = findCompactConstructor(typeNode);\n\t\t\tif (compactConstructor != null) {\n\t\t\t\taddNullCheckIfNeeded((AbstractMethodDeclaration) compactConstructor.get(),\n\t\t\t\t\t\t(AbstractVariableDeclaration) paramNode.get(), annotationNode);\n\t\t\t}\n\t\t}\n"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 1: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/eclipse/handlers/HandleNonNull.java b/src/core/lombok/eclipse/handlers/HandleNonNull.java
index 365eef3..82bc717 100644
--- a/src/core/lombok/eclipse/handlers/HandleNonNull.java
+++ b/src/core/lombok/eclipse/handlers/HandleNonNull.java
@@ -303,22 +303,32 @@ public class HandleNonNull extends EclipseAnnotationHandler<NonNull> {
 			return;
 		}
 		
-		try {
-			param = (Argument) paramNode.get();
-			declaration = (AbstractMethodDeclaration) paramNode.up().get();
-		} catch (Exception e) {
-			return;
-		}
-		
-		if (!force && isGenerated(declaration)) return;
-		
-		if (declaration.isAbstract()) {
-			// This used to be a warning, but as @NonNull also has a documentary purpose, better to not warn about this. Since 1.16.7
-			return;
+if (paramNode.getKind() == Kind.ARGUMENT) {
+			try {
+				param = (Argument) paramNode.get();
+				declaration = (AbstractMethodDeclaration) paramNode.up().get();
+			} catch (Exception e) {
+				return;
+			}
+
+			if (!force && isGenerated(declaration)) return;
+
+			if (declaration.isAbstract()) {
+				// This used to be a warning, but as @NonNull also has a documentary purpose, better to not warn about this. Since 1.16.7
+				return;
+			}
+
+			addNullCheckIfNeeded(declaration, param, annotationNode);
+			paramNode.up().rebuild();
+		} else if (paramNode.getKind() == Kind.FIELD) {
+			// Record component annotated on the type use; treat it like a field annotation.
+			EclipseNode typeNode = paramNode.up();
+			EclipseNode compactConstructor = findCompactConstructor(typeNode);
+			if (compactConstructor != null) {
+				addNullCheckIfNeeded((AbstractMethodDeclaration) compactConstructor.get(),
+						(AbstractVariableDeclaration) paramNode.get(), annotationNode);
+			}
 		}
-		
-		addNullCheckIfNeeded(declaration, param, annotationNode);
-		paramNode.up().rebuild();
 	}
 	
 	private void addNullCheckIfNeeded(AbstractMethodDeclaration declaration, AbstractVariableDeclaration param, EclipseNode annotationNode) {
diff --git a/src/core/lombok/javac/handlers/HandleNonNull.java b/src/core/lombok/javac/handlers/HandleNonNull.java
index 271bedb..85decd2 100644
--- a/src/core/lombok/javac/handlers/HandleNonNull.java
+++ b/src/core/lombok/javac/handlers/HandleNonNull.java
@@ -257,26 +257,33 @@ public class HandleNonNull extends JavacAnnotationHandler<NonNull> {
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
-			return;
-		}
-		
-		if ((declaration.mods.flags & (GENERATED_MEMBER | COMPACT_RECORD_CONSTRUCTOR)) != 0) {
-			// The 'real' annotations are on the `record Foo(@NonNull Obj x)` part and we just see these
-			// syntax-sugared over. We deal with it on the field declaration variant, as those are always there,
-			// not dependent on whether you write out the compact constructor or not.
-			return;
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
+		} else if (paramNode.getKind() == Kind.FIELD) {
+			// Record component annotated on the type use; treat it like a field annotation.
+			List<JCMethodDecl> compactConstructors = addCompactConstructorIfNeeded(paramNode.up(), annotationNode);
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
| 1 | `none (zero-oracle)` | ✅ Yes | 1/1 | 2/2 | ✅ Yes | 73.57s |

### Verification Attempt 1 (Resolved)
<details>
<summary><b>Verification Attempt 1: Evaluated Patch</b></summary>

```diff
diff --git a/src/core/lombok/eclipse/handlers/HandleNonNull.java b/src/core/lombok/eclipse/handlers/HandleNonNull.java
index 365eef3..82bc717 100644
--- a/src/core/lombok/eclipse/handlers/HandleNonNull.java
+++ b/src/core/lombok/eclipse/handlers/HandleNonNull.java
@@ -303,22 +303,32 @@ public class HandleNonNull extends EclipseAnnotationHandler<NonNull> {
 			return;
 		}
 		
-		try {
-			param = (Argument) paramNode.get();
-			declaration = (AbstractMethodDeclaration) paramNode.up().get();
-		} catch (Exception e) {
-			return;
-		}
-		
-		if (!force && isGenerated(declaration)) return;
-		
-		if (declaration.isAbstract()) {
-			// This used to be a warning, but as @NonNull also has a documentary purpose, better to not warn about this. Since 1.16.7
-			return;
+if (paramNode.getKind() == Kind.ARGUMENT) {
+			try {
+				param = (Argument) paramNode.get();
+				declaration = (AbstractMethodDeclaration) paramNode.up().get();
+			} catch (Exception e) {
+				return;
+			}
+
+			if (!force && isGenerated(declaration)) return;
+
+			if (declaration.isAbstract()) {
+				// This used to be a warning, but as @NonNull also has a documentary purpose, better to not warn about this. Since 1.16.7
+				return;
+			}
+
+			addNullCheckIfNeeded(declaration, param, annotationNode);
+			paramNode.up().rebuild();
+		} else if (paramNode.getKind() == Kind.FIELD) {
+			// Record component annotated on the type use; treat it like a field annotation.
+			EclipseNode typeNode = paramNode.up();
+			EclipseNode compactConstructor = findCompactConstructor(typeNode);
+			if (compactConstructor != null) {
+				addNullCheckIfNeeded((AbstractMethodDeclaration) compactConstructor.get(),
+						(AbstractVariableDeclaration) paramNode.get(), annotationNode);
+			}
 		}
-		
-		addNullCheckIfNeeded(declaration, param, annotationNode);
-		paramNode.up().rebuild();
 	}
 	
 	private void addNullCheckIfNeeded(AbstractMethodDeclaration declaration, AbstractVariableDeclaration param, EclipseNode annotationNode) {
diff --git a/src/core/lombok/javac/handlers/HandleNonNull.java b/src/core/lombok/javac/handlers/HandleNonNull.java
index 271bedb..85decd2 100644
--- a/src/core/lombok/javac/handlers/HandleNonNull.java
+++ b/src/core/lombok/javac/handlers/HandleNonNull.java
@@ -257,26 +257,33 @@ public class HandleNonNull extends JavacAnnotationHandler<NonNull> {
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
-			return;
-		}
-		
-		if ((declaration.mods.flags & (GENERATED_MEMBER | COMPACT_RECORD_CONSTRUCTOR)) != 0) {
-			// The 'real' annotations are on the `record Foo(@NonNull Obj x)` part and we just see these
-			// syntax-sugared over. We deal with it on the field declaration variant, as those are always there,
-			// not dependent on whether you write out the compact constructor or not.
-			return;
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
+		} else if (paramNode.getKind() == Kind.FIELD) {
+			// Record component annotated on the type use; treat it like a field annotation.
+			List<JCMethodDecl> compactConstructors = addCompactConstructorIfNeeded(paramNode.up(), annotationNode);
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
### Base Commit: 13642eb896ae6dbbaebab6df3c3758296102ead8
### Bytecode Analysis Scope: Pre-loaded in active SootUp MCP session (all application modules & dependencies ready; pass FQCN or simple class names directly)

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
