# Fault Localization Report: `projectlombok__lombok-3350`

**Condition:** B  
**Model:** gpt-oss-120b  
**Target Commit:** `984cd1d5cf0af7263efaf167dc308ab59406cd68` ([trivial] code style) [Verified Faulty Base Commit]  
**Compilation Status:** OK  
**Exact File Match:** ❌ No  
**All Files + Fault Region (Method or ≤25L):** ❌ No  

## RQ1: Localization Accuracy
| Metric | Value |
| :--- | :--- |
| File Recall | 33.3% |
| File Precision | 100.0% |
| File F1-Score | 50.0% |
| Method Hit | ❌ No (None) |
| Min Line Proximity | 22.0 lines |
| All Files + Fault Region (Method or ≤25L) | ❌ No |

### File Identification Details
- **Gold Files (3):** `src/core/lombok/core/handlers/HandlerUtil.java, src/core/lombok/ConfigurationKeys.java, src/core/lombok/core/configuration/NullAnnotationLibrary.java`
- **Predicted Files (1):** `src/core/lombok/core/handlers/HandlerUtil.java`
- **Matched Files (1):** `src/core/lombok/core/handlers/HandlerUtil.java`
- **Missed Files (2):** `src/core/lombok/ConfigurationKeys.java, src/core/lombok/core/configuration/NullAnnotationLibrary.java`

## RQ2: Efficiency & Cost
| Metric | Value |
| :--- | :--- |
| Tool Calls Count | 16 (16 Source, 0 SootUp MCP) |
| Prompt Tokens | 167499 |
| Completion Tokens | 1881 |
| Total Tokens | 169380 |
| Execution Latency | 63.65s |

## RQ1b: Downstream Patch Synthesis & SWE-bench Verification
| Metric | Value |
| :--- | :--- |
| Patch Generated | ✅ Yes (7 attempt(s)) |
| Container Compile / Style Check | ✅ Passed |
| Baseline Smoke Test | ✅ Passed |
| Verification Attempts | 3 (feedback: `sanitized`) |
| Initial SWE-bench Resolved (Pass@1) | ❌ No (0/1 F2P) |
| Patch Applied cleanly | ✅ Yes |
| FAIL_TO_PASS | 0/1 |
| PASS_TO_PASS | 2/2 |
| SWE-bench Resolved | ❌ No |
| Resolution Notes | Failed 1/1 FAIL_TO_PASS test(s) |
| Repair Tokens | 61820 |
| Repair Latency | 291.75s |
| Verification Latency | 221.97s |

## Step-by-Step Tool Execution Trace
| Step | Tool Type | Tool Name | Arguments | Output Preview |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Source Tool | `search_source_code` | `{"query": "addNullAnnotations", "path": "", "file_pattern": "*.java", "max_re...` | === Search Results for 'addNullAnnotations' (12 matches) === src/core/lombok/ConfigurationKeys.ja... |
| 2 | Source Tool | `search_source_code` | `{"query": "Nullable", "path": "src", "file_pattern": "*.java", "max_results":...` | === Search Results for 'Nullable' (20 matches) === src/core/lombok/ConfigurationKeys.java:105: * ... |
| 3 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/JavacHandlerUtil.java", "start_...` | === File: src/core/lombok/javac/handlers/JavacHandlerUtil.java (Lines 2350-2400 of 2455) === 2350... |
| 4 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleBuilder.java", "start_lin...` | === File: src/core/lombok/javac/handlers/HandleBuilder.java (Lines 1-200 of 1032) ===    1 \| /* ... |
| 5 | Source Tool | `search_source_code` | `{"query": "builderMethodName", "path": "src/core/lombok/javac/handlers/Handle...` | === Search Results for 'builderMethodName' (7 matches) === src/core/lombok/javac/handlers/HandleB... |
| 6 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleBuilder.java", "start_lin...` | === File: src/core/lombok/javac/handlers/HandleBuilder.java (Lines 840-900 of 1032) ===  840 \| 	... |
| 7 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleBuilder.java", "start_lin...` | === File: src/core/lombok/javac/handlers/HandleBuilder.java (Lines 900-960 of 1032) ===  900 \| 	... |
| 8 | Source Tool | `search_source_code` | `{"query": "createSetter", "path": "src/core/lombok/javac/handlers", "max_resu...` | === Search Results for 'createSetter' (19 matches) === src/core/lombok/javac/handlers/HandleBuild... |
| 9 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/HandleSetter.java", "start_line...` | === File: src/core/lombok/javac/handlers/HandleSetter.java (Lines 180-260 of 291) ===  180 \| 		}... |
| 10 | Source Tool | `search_source_code` | `{"query": "findCopyableAnnotations", "path": "src/core/lombok/javac/handlers"...` | === Search Results for 'findCopyableAnnotations' (9 matches) === src/core/lombok/javac/handlers/H... |
| 11 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/JavacHandlerUtil.java", "start_...` | === File: src/core/lombok/javac/handlers/JavacHandlerUtil.java (Lines 1680-1710 of 2455) === 1680... |
| 12 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/javac/handlers/JavacHandlerUtil.java", "start_...` | === File: src/core/lombok/javac/handlers/JavacHandlerUtil.java (Lines 1710-1740 of 2455) === 1710... |
| 13 | Source Tool | `search_source_code` | `{"query": "BASE_COPYABLE_ANNOTATIONS", "path": "src/core/lombok/javac/handler...` | === Search Results for 'BASE_COPYABLE_ANNOTATIONS' (2 matches) === src/core/lombok/javac/handlers... |
| 14 | Source Tool | `search_source_code` | `{"query": "BASE_COPYABLE_ANNOTATIONS", "path": "src/core/lombok", "max_result...` | === Search Results for 'BASE_COPYABLE_ANNOTATIONS' (5 matches) === src/core/lombok/javac/handlers... |
| 15 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/core/handlers/HandlerUtil.java", "start_line":...` | === File: src/core/lombok/core/handlers/HandlerUtil.java (Lines 120-150 of 981) ===  120 \| 		}))... |
| 16 | Source Tool | `read_source_file` | `{"file_path": "src/core/lombok/core/handlers/HandlerUtil.java", "start_line":...` | === File: src/core/lombok/core/handlers/HandlerUtil.java (Lines 150-200 of 981) ===  150 \| 			"c... |

## LLM Model Final Diagnosis
```json
Jakarta annotations are not in this list. So they are not considered copyable by default. The bug: they should be copyable when configured via addNullAnnotations custom. The code for copyable annotations uses configuration key COPYABLE_ANNOTATIONS, not ADD_NULL_ANNOTATIONS. The custom config for null annotations likely adds to NullAnnotationLibrary but not to copyable list. However builder setter uses findCopyableAnnotations which includes configuredCopyable = node.getAst().readConfiguration(ConfigurationKeys.COPYABLE_ANNOTATIONS). The custom config for addNullAnnotations does not affect copyable. But there is also code that adds null annotation to method parameters via createRelevantNullableAnnotation for method return types, not for builder parameters. For builder, they rely on copyable annotations. So need to ensure that custom null annotation library also adds to copyable list? The bug is that builder does not copy @Nullable for Jakarta because not in BASE_COPYABLE_ANNOTATIONS and not added via configuration. The root cause: missing Jakarta annotation in BASE_COPYABLE_ANNOTATIONS and not added via configuration key COPYABLE_ANNOTATIONS when using custom null annotation library. The fix likely to add Jakarta annotation to BASE_COPYABLE_ANNOTATIONS or to treat null annotation library's nullable annotation as copyable for builder parameters. So localization: HandlerUtil.BASE_COPYABLE_ANNOTATIONS list in HandlerUtil.java lines around 130-200. Also maybe in configuration handling for custom null annotations. Search for where ADD_NULL_ANNOTATIONS used for builder param copying. Not used. So bug location is in HandlerUtil.findCopyableAnnotations not considering ADD_NULL_ANNOTATIONS. So answer: file src/core/lombok/core/handlers/HandlerUtil.java, class HandlerUtil, method findCopyableAnnotations, lines 1714-1720 where copyable list built. Also maybe missing Jakarta entries in BASE_COPYABLE_ANNOTATIONS list lines 130-200. Provide both.

Thus JSON with localized_files: that file. Possibly also HandleBuilder where they set bfd.annotations = findCopyableAnnotations(fieldNode); but that's fine.

Return explanation.


{
  "localized_files": ["src/core/lombok/core/handlers/HandlerUtil.java"],
  "localized_classes": ["lombok.core.handlers.HandlerUtil"],
  "localized_methods": ["lombok.core.handlers.HandlerUtil.findCopyableAnnotations"],
  "localized_lines": {
    "src/core/lombok/core/handlers/HandlerUtil.java": [1714, 1720, 130, 200]
  },
  "root_cause_explanation": "Builder setter generation copies annotations from a field only if they are considered *copyable*. The copyable set is built from a static `BASE_COPYABLE_ANNOTATIONS` list plus any user‑provided values from the `lombok.copyableAnnotations` configuration key (read in `findCopyableAnnotations`). Jakarta's `@Nullable` (and `@Nonnull`) are not present in the hard‑coded `BASE_COPYABLE_ANNOTATIONS` list, and the custom `lombok.addNullAnnotations` configuration only registers the annotation in the `NullAnnotationLibrary` (used for return‑type annotation via `createRelevantNullableAnnotation`). It does **not** add the Jakarta annotation to the copyable list. Consequently, when `@Builder` creates the builder setter method, `findCopyableAnnotations` does not return the Jakarta `@Nullable` annotation, so it is omitted from the generated builder parameter. The bug is therefore located in `HandlerUtil.findCopyableAnnotations` where the method does not incorporate the nullable annotation from the `ADD_NULL_ANNOTATIONS` configuration, and in the static `BASE_COPYABLE_ANNOTATIONS` list which lacks Jakarta annotations."
}
```

## Stage-2 Repair Attempts
| Attempt | Verification Round | Status | Compile Check | Tokens | Latency |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 1 | `compile_passed` | ✅ Passed | 6901 | 35.92s |
| 2 | 2 | `no_search_match` | Not run | 9284 | 65.29s |
| 3 | 2 | `partial_search_match` | Not run | 7995 | 39.89s |
| 4 | 2 | `compile_passed` | ✅ Passed | 8091 | 34.69s |
| 5 | 3 | `partial_search_match` | Not run | 9658 | 37.54s |
| 6 | 3 | `partial_search_match` | Not run | 9884 | 38.22s |
| 7 | 3 | `compile_passed` | ✅ Passed | 10007 | 40.06s |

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
[FEATURE]  Support Jakarta Nonnull/Nullable annotations
I ran into an issue with using Jakarta's `@Nullable` instead of javax (or checker).

I tried to add the config property :
```
lombok.addNullAnnotations = CUSTOM:jakarta.annotation.Nonnull:jakarta.annotation.Nullable
```

And it seems to partially work (e.g. for return values), but when using `@Builder` the  `@Nullable` is not copied to the parameter of the generated method `first()` on the Builder.

```
import jakarta.annotation.Nullable;
import java.util.List;
import lombok.Builder;
import lombok.Value;

@Value
@Builder
public class JakartaExample {

    @Nullable
    List<String> first;

}
```

I'd expect 

```
public JakartaExample.JakartaExampleBuilder first(@Nullable final List<String> first) {
      this.first = first;
      return this;
}
```
as a builder method, but currently the `@Nullable` is not copied (it does work for `javax` and `checkerframework` as expected)

Not sure if it's important, but if I use the javax or checker annotations the `@Nullable` is copied, even when `lombok.addNullAnnotations` has the custom value mentioned above. So it seems some annotations are copied by default, regardless of the value of `lombok.addNullAnnotations`


### Stage-1 Fault Localization (Condition B):
- Localized files: ['src/core/lombok/core/handlers/HandlerUtil.java']
- Localized methods: ['lombok.core.handlers.HandlerUtil.findCopyableAnnotations']
- Diagnosis summary: Builder setter generation copies annotations from a field only if they are considered *copyable*. The copyable set is built from a static `BASE_COPYABLE_ANNOTATIONS` list plus any user‑provided values from the `lombok.copyableAnnotations` configuration key (read in `findCopyableAnnotations`). Jakarta's `@Nullable` (and `@Nonnull`) are not present in the hard‑coded `BASE_COPYABLE_ANNOTATIONS` list, and the custom `lombok.addNullAnnotations` configuration only registers the annotation in the `NullAnnotationLibrary` (used for return‑type annotation via `createRelevantNullableAnnotation`). It does **not** add the Jakarta annotation to the copyable list. Consequently, when `@Builder` creates the builder setter method, `findCopyableAnnotations` does not return the Jakarta `@Nullable` annotation, so it is omitted from the generated builder parameter. The bug is therefore located in `HandlerUtil.findCopyableAnnotations` where the method does not incorporate the nullable annotation from the `ADD_NULL_ANNOTATIONS` configuration, and in the static `BASE_COPYABLE_ANNOTATIONS` list which lacks Jakarta annotations.

### Source Code (strictly scoped to localized files):
### File: `src/core/lombok/core/handlers/HandlerUtil.java` (localized lines: [1714, 1720, 130, 200])
Localized line anchors:
- Line 130: `BASE_COPYABLE_ANNOTATIONS = Collections.unmodifiableList(Arrays.asList(new String[] {`
- Line 200: `// Only add new annotations, do not remove annotations that have been removed from the latest version of the Checker Framework.`
```java
// --- Lines 1-310 ---
/*
 * Copyright (C) 2013-2022 The Project Lombok Authors.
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
package lombok.core.handlers;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.HashSet;
import java.util.List;
import java.util.Set;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

import lombok.AllArgsConstructor;
import lombok.ConfigurationKeys;
import lombok.Data;
import lombok.EqualsAndHashCode;
import lombok.Getter;
import lombok.NoArgsConstructor;
import lombok.RequiredArgsConstructor;
import lombok.Setter;
import lombok.ToString;
import lombok.Value;
import lombok.With;
import lombok.core.AST;
import lombok.core.AnnotationValues;
import lombok.core.JavaIdentifiers;
import lombok.core.LombokNode;
import lombok.core.configuration.AllowHelper;
import lombok.core.configuration.CapitalizationStrategy;
import lombok.core.configuration.ConfigurationKey;
import lombok.core.configuration.FlagUsageType;
import lombok.experimental.Accessors;
import lombok.experimental.FieldDefaults;

/**
 * Container for static utility methods useful for some of the standard lombok handlers, regardless of
 * target platform (e.g. useful for both javac and Eclipse lombok implementations).
 */
public class HandlerUtil {
	private HandlerUtil() {}
	
	public enum FieldAccess {
		GETTER, PREFER_FIELD, ALWAYS_FIELD;
	}
	
	public static int primeForHashcode() {
		return 59;
	}
	
	public static int primeForTrue() {
		return 79;
	}
	
	public static int primeForFalse() {
		return 97;
	}
	
	public static int primeForNull() {
		return 43;
	}
	
	public static final List<String> NONNULL_ANNOTATIONS, BASE_COPYABLE_ANNOTATIONS, COPY_TO_SETTER_ANNOTATIONS, COPY_TO_BUILDER_SINGULAR_SETTER_ANNOTATIONS, JACKSON_COPY_TO_BUILDER_ANNOTATIONS;
	static {
		// This is a list of annotations with a __highly specific meaning__: All annotations in this list indicate that passing null for the relevant item is __never__ acceptable, regardless of settings or circumstance.
		// In other words, things like 'this models a database table, and the db table column has a nonnull constraint', or 'this represents a web form, and if this is null, the form is invalid' __do not count__ and should not be in this list;
		// after all, you should be able to model invalid rows, or invalid forms.
		
		// In addition, the intent for these annotations is that they can be used 'in public' - it's not for internal-only usage annotations.
		
		// Presence of these annotations mean that lombok will generate null checks in any created setters and constructors.
		NONNULL_ANNOTATIONS = Collections.unmodifiableList(Arrays.asList(new String[] {
			"android.annotation.NonNull",
			"android.support.annotation.NonNull",
			"android.support.annotation.RecentlyNonNull",
			"androidx.annotation.NonNull",
			"androidx.annotation.RecentlyNonNull",
			"com.android.annotations.NonNull",
			"com.google.firebase.database.annotations.NotNull", // Even though it's in a database package, it does mean semantically: "Check if never null at the language level", and not 'db column cannot be null'.
			"com.mongodb.lang.NonNull", // Even though mongo is a DB engine, this semantically refers to language, not DB table designs (mongo is a document DB engine, so this isn't surprising perhaps).
			"com.sun.istack.NotNull",
			"com.unboundid.util.NotNull",
			"edu.umd.cs.findbugs.annotations.NonNull",
			"io.micrometer.core.lang.NonNull",
			"io.reactivex.annotations.NonNull",
			"io.reactivex.rxjava3.annotations.NonNull",
			"javax.annotation.Nonnull",
			// "javax.validation.constraints.NotNull", // The field might contain a null value until it is persisted.
			"libcore.util.NonNull",
			"lombok.NonNull",
			"org.checkerframework.checker.nullness.qual.NonNull",
			"org.checkerframework.checker.nullness.compatqual.NonNullDecl",
			"org.checkerframework.checker.nullness.compatqual.NonNullType",
			"org.codehaus.commons.nullanalysis.NotNull",
			"org.eclipse.jdt.annotation.NonNull",
			"org.jetbrains.annotations.NotNull",
			"org.jmlspecs.annotation.NonNull",
			"org.netbeans.api.annotations.common.NonNull",
			"org.springframework.lang.NonNull",
			"reactor.util.annotation.NonNull",
		}));
		
		// This is a list of annotations that lombok will automatically 'copy' - be it to the method (when generating a getter for a field annotated with one of these), or to a parameter (generating a setter, with-er, or builder 'setter').
		// You can't disable this behaviour, so the list should only contain annotations where 'copy it!' is the desired behaviour in at least 95%, preferably 98%, of all non-buggy usages.
		// As a general rule, lombok takes on maintenance of adding all nullity-related annotations here, _if_ they fit the definition of language-level nullity as per {@see #NONNULL_ANNOTATIONS}. As a consequence, everything from the NONNULL list should probably
		// also be in this list, and any nullity-related annotation in this list implies the non-null variant should be in the NONNULL_ANNOTATIONS list, unless there is no such annotation.
		
		// NB: Intent is that we get rid of a lot of this list and instead move to a system whereby lombok users explicitly opt in to the desired behaviour per 'library' (e.g per "Jackson annotations", "Checker framework annotations", etc.
		// - the problem is, how do we know that the owners of a certain annotation intend for it to be copied in this fashion? What to do if a bug report is filed that we should not always copy it? Hence, care should be taken when editing this list.
		// When in doubt, leave it out - this list can be added to dynamically by {See lombok.ConfigurationKeys#COPYABLE_ANNOTATIONS}.
		BASE_COPYABLE_ANNOTATIONS = Collections.unmodifiableList(Arrays.asList(new String[] {
			"android.annotation.NonNull",
			"android.annotation.Nullable",
			"android.support.annotation.NonNull",
			"android.support.annotation.Nullable",
			"android.support.annotation.RecentlyNonNull",
			"android.support.annotation.RecentlyNullable",
			"androidx.annotation.NonNull",
			"androidx.annotation.Nullable",
			"androidx.annotation.RecentlyNonNull",
			"androidx.annotation.RecentlyNullable",
			"com.android.annotations.NonNull",
			"com.android.annotations.Nullable",
			// "com.google.api.server.spi.config.Nullable", - let's think about this one a little, as it is targeted solely at parameters, so you can't even put it on fields. If we choose to support it, we should REMOVE it from the field, then - that's not something we currently support.
			"com.google.firebase.database.annotations.NotNull",
			"com.google.firebase.database.annotations.Nullable",
			"com.mongodb.lang.NonNull",
			"com.mongodb.lang.Nullable",
			"com.sun.istack.NotNull",
			"com.sun.istack.Nullable",
			"com.unboundid.util.NotNull",
			"com.unboundid.util.Nullable",
			"edu.umd.cs.findbugs.annotations.CheckForNull",
			"edu.umd.cs.findbugs.annotations.NonNull",
			"edu.umd.cs.findbugs.annotations.Nullable",
			"edu.umd.cs.findbugs.annotations.PossiblyNull",
			"edu.umd.cs.findbugs.annotations.UnknownNullness",
			"io.micrometer.core.lang.NonNull",
			"io.micrometer.core.lang.Nullable",
			"io.reactivex.annotations.NonNull",
			"io.reactivex.annotations.Nullable",
			"io.reactivex.rxjava3.annotations.NonNull",
			"io.reactivex.rxjava3.annotations.Nullable",
			"javax.annotation.CheckForNull",
			"javax.annotation.Nonnull",
			"javax.annotation.Nonnull",
			"javax.annotation.Nullable",
//			"javax.validation.constraints.NotNull", // - this should definitely not be included; validation is not about language-level nullity, therefore should not be in this core list.
			"libcore.util.NonNull",
			"libcore.util.Nullable",
			"lombok.NonNull",
			"org.checkerframework.checker.nullness.compatqual.NonNullDecl",
			"org.checkerframework.checker.nullness.compatqual.NonNullType",
			"org.checkerframework.checker.nullness.compatqual.NullableDecl",
			"org.checkerframework.checker.nullness.compatqual.NullableType",
			"org.checkerframework.checker.nullness.qual.NonNull",
			"org.checkerframework.checker.nullness.qual.Nullable",
			"org.codehaus.commons.nullanalysis.NotNull",
			"org.codehaus.commons.nullanalysis.Nullable",
			"org.eclipse.jdt.annotation.NonNull",
			"org.eclipse.jdt.annotation.Nullable",
			"org.jetbrains.annotations.NotNull",
			"org.jetbrains.annotations.Nullable",
			"org.jetbrains.annotations.UnknownNullability",
			"org.jmlspecs.annotation.NonNull",
			"org.jmlspecs.annotation.Nullable",
			"org.jspecify.nullness.Nullable",
			"org.jspecify.nullness.NullnessUnspecified",
			"org.netbeans.api.annotations.common.CheckForNull",
			"org.netbeans.api.annotations.common.NonNull",
			"org.netbeans.api.annotations.common.NullAllowed",
			"org.netbeans.api.annotations.common.NullUnknown",
			"org.springframework.lang.NonNull",
			"org.springframework.lang.Nullable",
			"reactor.util.annotation.NonNull",
			"reactor.util.annotation.Nullable",
			
			// Checker Framework annotations.
			// To update Checker Framework annotations, run:
			// grep --recursive --files-with-matches -e '^@Target\b.*TYPE_USE' $CHECKERFRAMEWORK/checker/src/main/java $CHECKERFRAMEWORK/checker-qual/src/main/java $CHECKERFRAMEWORK/checker-util/src/main/java $CHECKERFRAMEWORK/framework/src/main/java | grep '\.java$' | sed 's/.*\/java\//\t\t\t"/' | sed 's/\.java$/",/' | sed 's/\//./g' | sort
			// Only add new annotations, do not remove annotations that have been removed from the latest version of the Checker Framework.
			"org.checkerframework.checker.builder.qual.CalledMethods",
			"org.checkerframework.checker.builder.qual.NotCalledMethods",
			"org.checkerframework.checker.calledmethods.qual.CalledMethods",
			"org.checkerframework.checker.calledmethods.qual.CalledMethodsBottom",
			"org.checkerframework.checker.calledmethods.qual.CalledMethodsPredicate",
			"org.checkerframework.checker.compilermsgs.qual.CompilerMessageKey",
			"org.checkerframework.checker.compilermsgs.qual.CompilerMessageKeyBottom",
			"org.checkerframework.checker.compilermsgs.qual.UnknownCompilerMessageKey",
			"org.checkerframework.checker.fenum.qual.AwtAlphaCompositingRule",
			"org.checkerframework.checker.fenum.qual.AwtColorSpace",
			"org.checkerframework.checker.fenum.qual.AwtCursorType",
			"org.checkerframework.checker.fenum.qual.AwtFlowLayout",
			"org.checkerframework.checker.fenum.qual.Fenum",
			"org.checkerframework.checker.fenum.qual.FenumBottom",
			"org.checkerframework.checker.fenum.qual.FenumTop",
			"org.checkerframework.checker.fenum.qual.PolyFenum",
			"org.checkerframework.checker.fenum.qual.SwingBoxOrientation",
			"org.checkerframework.checker.fenum.qual.SwingCompassDirection",
			"org.checkerframework.checker.fenum.qual.SwingElementOrientation",
			"org.checkerframework.checker.fenum.qual.SwingHorizontalOrientation",
			"org.checkerframework.checker.fenum.qual.SwingSplitPaneOrientation",
			"org.checkerframework.checker.fenum.qual.SwingTextOrientation",
			"org.checkerframework.checker.fenum.qual.SwingTitleJustification",
			"org.checkerframework.checker.fenum.qual.SwingTitlePosition",
			"org.checkerframework.checker.fenum.qual.SwingVerticalOrientation",
			"org.checkerframework.checker.formatter.qual.Format",
			"org.checkerframework.checker.formatter.qual.FormatBottom",
			"org.checkerframework.checker.formatter.qual.InvalidFormat",
			"org.checkerframework.checker.formatter.qual.UnknownFormat",
			"org.checkerframework.checker.guieffect.qual.AlwaysSafe",
			"org.checkerframework.checker.guieffect.qual.PolyUI",
			"org.checkerframework.checker.guieffect.qual.UI",
			"org.checkerframework.checker.i18nformatter.qual.I18nFormat",
			"org.checkerframework.checker.i18nformatter.qual.I18nFormatBottom",
			"org.checkerframework.checker.i18nformatter.qual.I18nFormatFor",
			"org.checkerframework.checker.i18nformatter.qual.I18nInvalidFormat",
			"org.checkerframework.checker.i18nformatter.qual.I18nUnknownFormat",
			"org.checkerframework.checker.i18n.qual.LocalizableKey",
			"org.checkerframework.checker.i18n.qual.LocalizableKeyBottom",
			"org.checkerframework.checker.i18n.qual.Localized",
			"org.checkerframework.checker.i18n.qual.UnknownLocalizableKey",
			"org.checkerframework.checker.i18n.qual.UnknownLocalized",
			"org.checkerframework.checker.index.qual.GTENegativeOne",
			"org.checkerframework.checker.index.qual.IndexFor",
			"org.checkerframework.checker.index.qual.IndexOrHigh",
			"org.checkerframework.checker.index.qual.IndexOrLow",
			"org.checkerframework.checker.index.qual.LengthOf",
			"org.checkerframework.checker.index.qual.LessThan",
			"org.checkerframework.checker.index.qual.LessThanBottom",
			"org.checkerframework.checker.index.qual.LessThanUnknown",
			"org.checkerframework.checker.index.qual.LowerBoundBottom",
			"org.checkerframework.checker.index.qual.LowerBoundUnknown",
			"org.checkerframework.checker.index.qual.LTEqLengthOf",
			"org.checkerframework.checker.index.qual.LTLengthOf",
			"org.checkerframework.checker.index.qual.LTOMLengthOf",
			"org.checkerframework.checker.index.qual.NegativeIndexFor",
			"org.checkerframework.checker.index.qual.NonNegative",
			"org.checkerframework.checker.index.qual.PolyIndex",
			"org.checkerframework.checker.index.qual.PolyLength",
			"org.checkerframework.checker.index.qual.PolyLowerBound",
			"org.checkerframework.checker.index.qual.PolySameLen",
			"org.checkerframework.checker.index.qual.PolyUpperBound",
			"org.checkerframework.checker.index.qual.Positive",
			"org.checkerframework.checker.index.qual.SameLen",
			"org.checkerframework.checker.index.qual.SameLenBottom",
			"org.checkerframework.checker.index.qual.SameLenUnknown",
			"org.checkerframework.checker.index.qual.SearchIndexBottom",
			"org.checkerframework.checker.index.qual.SearchIndexFor",
			"org.checkerframework.checker.index.qual.SearchIndexUnknown",
			"org.checkerframework.checker.index.qual.SubstringIndexBottom",
			"org.checkerframework.checker.index.qual.SubstringIndexFor",
			"org.checkerframework.checker.index.qual.SubstringIndexUnknown",
			"org.checkerframework.checker.index.qual.UpperBoundBottom",
			"org.checkerframework.checker.index.qual.UpperBoundLiteral",
			"org.checkerframework.checker.index.qual.UpperBoundUnknown",
			"org.checkerframework.checker.initialization.qual.FBCBottom",
			"org.checkerframework.checker.initialization.qual.Initialized",
			"org.checkerframework.checker.initialization.qual.UnderInitialization",
			"org.checkerframework.checker.initialization.qual.UnknownInitialization",
			"org.checkerframework.checker.interning.qual.Interned",
			"org.checkerframework.checker.interning.qual.InternedDistinct",
			"org.checkerframework.checker.interning.qual.PolyInterned",
			"org.checkerframework.checker.interning.qual.UnknownInterned",
			"org.checkerframework.checker.lock.qual.GuardedBy",
			"org.checkerframework.checker.lock.qual.GuardedByBottom",
			"org.checkerframework.checker.lock.qual.GuardedByUnknown",
			"org.checkerframework.checker.lock.qual.GuardSatisfied",
			"org.checkerframework.checker.lock.qual.NewObject",
			"org.checkerframework.checker.mustcall.qual.MustCall",
			"org.checkerframework.checker.mustcall.qual.MustCallAlias",
			"org.checkerframework.checker.mustcall.qual.MustCallUnknown",
			"org.checkerframework.checker.mustcall.qual.PolyMustCall",
			"org.checkerframework.checker.nullness.qual.KeyFor",
			"org.checkerframework.checker.nullness.qual.KeyForBottom",
			"org.checkerframework.checker.nullness.qual.MonotonicNonNull",
			"org.checkerframework.checker.nullness.qual.NonNull",
			"org.checkerframework.checker.nullness.qual.Nullable",
			"org.checkerframework.checker.nullness.qual.PolyKeyFor",
			"org.checkerframework.checker.nullness.qual.PolyNull",
			"org.checkerframework.checker.nullness.qual.UnknownKeyFor",
			"org.checkerframework.checker.optional.qual.MaybePresent",
			"org.checkerframework.checker.optional.qual.OptionalBottom",
			"org.checkerframework.checker.optional.qual.PolyPresent",
			"org.checkerframework.checker.optional.qual.Present",
			"org.checkerframework.checker.propkey.qual.PropertyKey",
			"org.checkerframework.checker.propkey.qual.PropertyKeyBottom",
			"org.checkerframework.checker.propkey.qual.UnknownPropertyKey",
			"org.checkerframework.checker.regex.qual.PolyRegex",
			"org.checkerframework.checker.regex.qual.Regex",
			"org.checkerframework.checker.regex.qual.RegexBottom",

// --- Lines 1604-981 ---


// --- Lines 1610-981 ---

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
      "file": "src/core/lombok/core/handlers/HandlerUtil.java",
      "search": "\"javax.annotation.CheckForNull\",\n\t\t\t\"javax.annotation.Nonnull\",\n\t\t\t\"javax.annotation.Nonnull\",\n\t\t\t\"javax.annotation.Nullable\",",
      "replace": "\"javax.annotation.CheckForNull\",\n\t\t\t\"javax.annotation.Nonnull\",\n\t\t\t\"javax.annotation.Nonnull\",\n\t\t\t\"javax.annotation.Nullable\",\n\t\t\t\"jakarta.annotation.Nonnull\",\n\t\t\t\"jakarta.annotation.Nullable\","
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 1: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/core/handlers/HandlerUtil.java b/src/core/lombok/core/handlers/HandlerUtil.java
index 5e68f61..6e5aa3f 100644
--- a/src/core/lombok/core/handlers/HandlerUtil.java
+++ b/src/core/lombok/core/handlers/HandlerUtil.java
@@ -164,6 +164,8 @@ public class HandlerUtil {
 			"javax.annotation.Nonnull",
 			"javax.annotation.Nonnull",
 			"javax.annotation.Nullable",
+			"jakarta.annotation.Nonnull",
+			"jakarta.annotation.Nullable",
 //			"javax.validation.constraints.NotNull", // - this should definitely not be included; validation is not about language-level nullity, therefore should not be in this core list.
 			"libcore.util.NonNull",
 			"libcore.util.Nullable",
```
</details>

### Repair Attempt 2 (`no_search_match`)
- **Warnings:** Search block not matched in src/core/lombok/core/handlers/HandlerUtil.java
<details>
<summary><b>Attempt 2: User Prompt</b></summary>

```text
Your previous patch failed Stage-3 SWE-bench verification tests.
Previous patch that was evaluated:
```diff
diff --git a/src/core/lombok/core/handlers/HandlerUtil.java b/src/core/lombok/core/handlers/HandlerUtil.java
index 5e68f61..6e5aa3f 100644
--- a/src/core/lombok/core/handlers/HandlerUtil.java
+++ b/src/core/lombok/core/handlers/HandlerUtil.java
@@ -164,6 +164,8 @@ public class HandlerUtil {
 			"javax.annotation.Nonnull",
 			"javax.annotation.Nonnull",
 			"javax.annotation.Nullable",
+			"jakarta.annotation.Nonnull",
+			"jakarta.annotation.Nullable",
 //			"javax.validation.constraints.NotNull", // - this should definitely not be included; validation is not about language-level nullity, therefore should not be in this core list.
 			"libcore.util.NonNull",
 			"libcore.util.Nullable",
```
Verification feedback (sanitized):
```text
Stage-3 SWE-bench Verification Failed:
- Patch applied cleanly: Yes
- FAIL_TO_PASS: 0/1 passed
- PASS_TO_PASS: 2/2 passed
- Summary: Failed 1/1 FAIL_TO_PASS test(s)
- Failing FAIL_TO_PASS entries: javac-NullLibrary3.java(lombok.transform.TestWithDelombok)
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
      "file": "src/core/lombok/core/handlers/HandlerUtil.java",
      "search": "public static Set<String> findCopyableAnnotations(LombokNode<?, ?, ?> node) {",
      "replace": "public static Set<String> findCopyableAnnotations(LombokNode<?, ?, ?> node) {\n        Set<String> copyable = new HashSet<>(BASE_COPYABLE_ANNOTATIONS);\n        String config = node.getAst().readConfiguration(ConfigurationKeys.COPYABLE_ANNOTATIONS);\n        if (config != null) {\n            for (String s : config.split(\",\")) {\n                String trimmed = s.trim();\n                if (!trimmed.isEmpty()) copyable.add(trimmed);\n            }\n        }\n        // Also include nullability annotations configured via lombok.addNullAnnotations\n        NullAnnotationLibrary nullLib = NullAnnotationLibrary.getInstance(node);\n        if (nullLib != null) {\n            copyable.addAll(nullLib.getNullableAnnotations());\n            copyable.addAll(nullLib.getNonNullAnnotations());\n        }\n        return copyable;\n    }"
    }
  ]
}
```
</details>

### Repair Attempt 3 (`partial_search_match`)
- **Warnings:** Search block not matched in src/core/lombok/core/handlers/HandlerUtil.java
<details>
<summary><b>Attempt 3: User Prompt</b></summary>

```text
One or more of your `search` blocks did not match verbatim. Unmatched edit warnings: Search block not matched in src/core/lombok/core/handlers/HandlerUtil.java. Every `search` block MUST match verbatim against the ORIGINAL unpatched `base_commit` file contents provided above (NOT against your previous patches). Return a complete updated JSON `edits` list.
```
</details>

<details>
<summary><b>Attempt 3: Raw LLM Response</b></summary>

```text
{
  "edits": [
    {
      "file": "src/core/lombok/core/handlers/HandlerUtil.java",
      "search": "import lombok.experimental.FieldDefaults;",
      "replace": "import lombok.experimental.FieldDefaults;\nimport lombok.core.configuration.NullAnnotationLibrary;"
    },
    {
      "file": "src/core/lombok/core/handlers/HandlerUtil.java",
      "search": "\tpublic static Set<String> findCopyableAnnotations(LombokNode<?, ?, ?> node) {\n\t\tSet<String> copyable = new HashSet<>(BASE_COPYABLE_ANNOTATIONS);\n\t\tString config = node.getAst().readConfiguration(ConfigurationKeys.COPYABLE_ANNOTATIONS);\n\t\tif (config != null) {\n\t\t\tfor (String s : config.split(\",\")) {\n\t\t\t\tString trimmed = s.trim();\n\t\t\t\tif (!trimmed.isEmpty()) copyable.add(trimmed);\n\t\t\t}\n\t\t}\n\t\treturn copyable;\n\t}",
      "replace": "\tpublic static Set<String> findCopyableAnnotations(LombokNode<?, ?, ?> node) {\n\t\tSet<String> copyable = new HashSet<>(BASE_COPYABLE_ANNOTATIONS);\n\t\tString config = node.getAst().readConfiguration(ConfigurationKeys.COPYABLE_ANNOTATIONS);\n\t\tif (config != null) {\n\t\t\tfor (String s : config.split(\",\")) {\n\t\t\t\tString trimmed = s.trim();\n\t\t\t\tif (!trimmed.isEmpty()) copyable.add(trimmed);\n\t\t\t}\n\t\t}\n\t\t// Also include nullability annotations configured via lombok.addNullAnnotations\n\t\tNullAnnotationLibrary nullLib = NullAnnotationLibrary.getInstance(node);\n\t\tif (nullLib != null) {\n\t\t\tcopyable.addAll(nullLib.getNullableAnnotations());\n\t\t\tcopyable.addAll(nullLib.getNonNullAnnotations());\n\t\t}\n\t\treturn copyable;\n\t}"
    }
  ]
}
```
</details>

### Repair Attempt 4 (`compile_passed`)
- **Warnings:** Search block not matched in src/core/lombok/core/handlers/HandlerUtil.java
<details>
<summary><b>Attempt 4: User Prompt</b></summary>

```text
One or more of your `search` blocks did not match verbatim. Unmatched edit warnings: Search block not matched in src/core/lombok/core/handlers/HandlerUtil.java. Every `search` block MUST match verbatim against the ORIGINAL unpatched `base_commit` file contents provided above (NOT against your previous patches). Return a complete updated JSON `edits` list.
```
</details>

<details>
<summary><b>Attempt 4: Raw LLM Response</b></summary>

```text
{
  "edits": [
    {
      "file": "src/core/lombok/core/handlers/HandlerUtil.java",
      "search": "import lombok.experimental.FieldDefaults;",
      "replace": "import lombok.experimental.FieldDefaults;\nimport lombok.core.configuration.NullAnnotationLibrary;"
    },
    {
      "file": "src/core/lombok/core/handlers/HandlerUtil.java",
      "search": "\tpublic static Set<String> findCopyableAnnotations(LombokNode<?, ?, ?> node) {\n\t\tSet<String> copyable = new HashSet<>(BASE_COPYABLE_ANNOTATIONS);\n\t\tString config = node.getAst().readConfiguration(ConfigurationKeys.COPYABLE_ANNOTATIONS);\n\t\tif (config != null) {\n\t\t\tfor (String s : config.split(\",\")) {\n\t\t\t\tString trimmed = s.trim();\n\t\t\t\tif (!trimmed.isEmpty()) copyable.add(trimmed);\n\t\t\t}\n\t\t}\n\t\treturn copyable;\n\t}",
      "replace": "\tpublic static Set<String> findCopyableAnnotations(LombokNode<?, ?, ?> node) {\n\t\tSet<String> copyable = new HashSet<>(BASE_COPYABLE_ANNOTATIONS);\n\t\tString config = node.getAst().readConfiguration(ConfigurationKeys.COPYABLE_ANNOTATIONS);\n\t\tif (config != null) {\n\t\t\tfor (String s : config.split(\",\")) {\n\t\t\t\tString trimmed = s.trim();\n\t\t\t\tif (!trimmed.isEmpty()) copyable.add(trimmed);\n\t\t\t}\n\t\t}\n\t\t// Also include nullability annotations configured via lombok.addNullAnnotations\n\t\tNullAnnotationLibrary nullLib = NullAnnotationLibrary.getInstance(node);\n\t\tif (nullLib != null) {\n\t\t\tcopyable.addAll(nullLib.getNullableAnnotations());\n\t\t\tcopyable.addAll(nullLib.getNonNullAnnotations());\n\t\t}\n\t\treturn copyable;\n\t}"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 4: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/core/handlers/HandlerUtil.java b/src/core/lombok/core/handlers/HandlerUtil.java
index 5e68f61..affdf43 100644
--- a/src/core/lombok/core/handlers/HandlerUtil.java
+++ b/src/core/lombok/core/handlers/HandlerUtil.java
@@ -51,6 +51,7 @@ import lombok.core.configuration.ConfigurationKey;
 import lombok.core.configuration.FlagUsageType;
 import lombok.experimental.Accessors;
 import lombok.experimental.FieldDefaults;
+import lombok.core.configuration.NullAnnotationLibrary;
 
 /**
  * Container for static utility methods useful for some of the standard lombok handlers, regardless of
```
</details>

### Repair Attempt 5 (`partial_search_match`)
- **Warnings:** Search block not matched in src/core/lombok/core/handlers/HandlerUtil.java
<details>
<summary><b>Attempt 5: User Prompt</b></summary>

```text
Your previous patch failed Stage-3 SWE-bench verification tests.
Previous patch that was evaluated:
```diff
diff --git a/src/core/lombok/core/handlers/HandlerUtil.java b/src/core/lombok/core/handlers/HandlerUtil.java
index 5e68f61..affdf43 100644
--- a/src/core/lombok/core/handlers/HandlerUtil.java
+++ b/src/core/lombok/core/handlers/HandlerUtil.java
@@ -51,6 +51,7 @@ import lombok.core.configuration.ConfigurationKey;
 import lombok.core.configuration.FlagUsageType;
 import lombok.experimental.Accessors;
 import lombok.experimental.FieldDefaults;
+import lombok.core.configuration.NullAnnotationLibrary;
 
 /**
  * Container for static utility methods useful for some of the standard lombok handlers, regardless of
```
Verification feedback (sanitized):
```text
Stage-3 SWE-bench Verification Failed:
- Patch applied cleanly: Yes
- FAIL_TO_PASS: 0/1 passed
- PASS_TO_PASS: 2/2 passed
- Summary: Failed 1/1 FAIL_TO_PASS test(s)
- Failing FAIL_TO_PASS entries: javac-NullLibrary3.java(lombok.transform.TestWithDelombok)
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
      "file": "src/core/lombok/core/handlers/HandlerUtil.java",
      "search": "import lombok.experimental.FieldDefaults;",
      "replace": "import lombok.experimental.FieldDefaults;\nimport lombok.core.configuration.NullAnnotationLibrary;"
    },
    {
      "file": "src/core/lombok/core/handlers/HandlerUtil.java",
      "search": "\t\tSet<String> copyable = new HashSet<>(BASE_COPYABLE_ANNOTATIONS);",
      "replace": "\t\tSet<String> copyable = new HashSet<>(BASE_COPYABLE_ANNOTATIONS);\n\t\t// Also include nullability annotations configured via lombok.addNullAnnotations\n\t\tNullAnnotationLibrary nullLib = NullAnnotationLibrary.getInstance(node);\n\t\tif (nullLib != null) {\n\t\t\tString nullable = nullLib.getNullableAnnotation();\n\t\t\tif (nullable != null) copyable.add(nullable);\n\t\t\tString nonnull = nullLib.getNonNullAnnotation();\n\t\t\tif (nonnull != null) copyable.add(nonnull);\n\t\t}"
    }
  ]
}
```
</details>

### Repair Attempt 6 (`partial_search_match`)
- **Warnings:** Search block not matched in src/core/lombok/core/handlers/HandlerUtil.java
<details>
<summary><b>Attempt 6: User Prompt</b></summary>

```text
One or more of your `search` blocks did not match verbatim. Unmatched edit warnings: Search block not matched in src/core/lombok/core/handlers/HandlerUtil.java. Every `search` block MUST match verbatim against the ORIGINAL unpatched `base_commit` file contents provided above (NOT against your previous patches). Return a complete updated JSON `edits` list.
```
</details>

<details>
<summary><b>Attempt 6: Raw LLM Response</b></summary>

```text
{
  "edits": [
    {
      "file": "src/core/lombok/core/handlers/HandlerUtil.java",
      "search": "import lombok.experimental.FieldDefaults;",
      "replace": "import lombok.experimental.FieldDefaults;\nimport lombok.core.configuration.NullAnnotationLibrary;"
    },
    {
      "file": "src/core/lombok/core/handlers/HandlerUtil.java",
      "search": "\tpublic static Set<String> findCopyableAnnotations(LombokNode<?, ?, ?> node) {\n\t\tSet<String> copyable = new HashSet<>(BASE_COPYABLE_ANNOTATIONS);\n\t\tString config = node.getAst().readConfiguration(ConfigurationKeys.COPYABLE_ANNOTATIONS);\n\t\tif (config != null) {\n\t\t\tfor (String s : config.split(\",\")) {\n\t\t\t\tString trimmed = s.trim();\n\t\t\t\tif (!trimmed.isEmpty()) copyable.add(trimmed);\n\t\t\t}\n\t\t}\n\t\treturn copyable;\n\t}",
      "replace": "\tpublic static Set<String> findCopyableAnnotations(LombokNode<?, ?, ?> node) {\n\t\tSet<String> copyable = new HashSet<>(BASE_COPYABLE_ANNOTATIONS);\n\t\tString config = node.getAst().readConfiguration(ConfigurationKeys.COPYABLE_ANNOTATIONS);\n\t\tif (config != null) {\n\t\t\tfor (String s : config.split(\",\")) {\n\t\t\t\tString trimmed = s.trim();\n\t\t\t\tif (!trimmed.isEmpty()) copyable.add(trimmed);\n\t\t\t}\n\t\t}\n\t\t// Also include nullability annotations configured via lombok.addNullAnnotations\n\t\tNullAnnotationLibrary nullLib = NullAnnotationLibrary.getInstance(node);\n\t\tif (nullLib != null) {\n\t\t\tcopyable.addAll(nullLib.getNullableAnnotations());\n\t\t\tcopyable.addAll(nullLib.getNonNullAnnotations());\n\t\t}\n\t\treturn copyable;\n\t}"
    }
  ]
}
```
</details>

### Repair Attempt 7 (`compile_passed`)
- **Warnings:** Search block not matched in src/core/lombok/core/handlers/HandlerUtil.java
<details>
<summary><b>Attempt 7: User Prompt</b></summary>

```text
One or more of your `search` blocks did not match verbatim. Unmatched edit warnings: Search block not matched in src/core/lombok/core/handlers/HandlerUtil.java. Every `search` block MUST match verbatim against the ORIGINAL unpatched `base_commit` file contents provided above (NOT against your previous patches). Return a complete updated JSON `edits` list.
```
</details>

<details>
<summary><b>Attempt 7: Raw LLM Response</b></summary>

```text
{
  "edits": [
    {
      "file": "src/core/lombok/core/handlers/HandlerUtil.java",
      "search": "import lombok.experimental.FieldDefaults;",
      "replace": "import lombok.experimental.FieldDefaults;\nimport lombok.core.configuration.NullAnnotationLibrary;"
    },
    {
      "file": "src/core/lombok/core/handlers/HandlerUtil.java",
      "search": "\t\tSet<String> copyable = new HashSet<>(BASE_COPYABLE_ANNOTATIONS);",
      "replace": "\t\tSet<String> copyable = new HashSet<>(BASE_COPYABLE_ANNOTATIONS);\n\t\t// Also include nullability annotations configured via lombok.addNullAnnotations\n\t\tNullAnnotationLibrary nullLib = NullAnnotationLibrary.getInstance(node);\n\t\tif (nullLib != null) {\n\t\t\tString nullable = nullLib.getNullableAnnotation();\n\t\t\tif (nullable != null) copyable.add(nullable);\n\t\t\tString nonnull = nullLib.getNonNullAnnotation();\n\t\t\tif (nonnull != null) copyable.add(nonnull);\n\t\t}"
    }
  ]
}
```
</details>

<details>
<summary><b>Attempt 7: Generated Patch</b></summary>

```diff
diff --git a/src/core/lombok/core/handlers/HandlerUtil.java b/src/core/lombok/core/handlers/HandlerUtil.java
index 5e68f61..affdf43 100644
--- a/src/core/lombok/core/handlers/HandlerUtil.java
+++ b/src/core/lombok/core/handlers/HandlerUtil.java
@@ -51,6 +51,7 @@ import lombok.core.configuration.ConfigurationKey;
 import lombok.core.configuration.FlagUsageType;
 import lombok.experimental.Accessors;
 import lombok.experimental.FieldDefaults;
+import lombok.core.configuration.NullAnnotationLibrary;
 
 /**
  * Container for static utility methods useful for some of the standard lombok handlers, regardless of
```
</details>

## Stage-3 Verification Attempts
| Verification Attempt | Feedback Mode | Applied | F2P | P2P | Resolved | Eval Latency |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `none (zero-oracle)` | ✅ Yes | 0/1 | 2/2 | ❌ No | 73.21s |
| 2 | `sanitized` | ✅ Yes | 0/1 | 2/2 | ❌ No | 74.57s |
| 3 | `sanitized` | ✅ Yes | 0/1 | 2/2 | ❌ No | 74.19s |

### Verification Attempt 1 (Failed)
- **Failure Reason:** Failed 1/1 FAIL_TO_PASS test(s)
<details>
<summary><b>Verification Attempt 1: Evaluated Patch</b></summary>

```diff
diff --git a/src/core/lombok/core/handlers/HandlerUtil.java b/src/core/lombok/core/handlers/HandlerUtil.java
index 5e68f61..6e5aa3f 100644
--- a/src/core/lombok/core/handlers/HandlerUtil.java
+++ b/src/core/lombok/core/handlers/HandlerUtil.java
@@ -164,6 +164,8 @@ public class HandlerUtil {
 			"javax.annotation.Nonnull",
 			"javax.annotation.Nonnull",
 			"javax.annotation.Nullable",
+			"jakarta.annotation.Nonnull",
+			"jakarta.annotation.Nullable",
 //			"javax.validation.constraints.NotNull", // - this should definitely not be included; validation is not about language-level nullity, therefore should not be in this core list.
 			"libcore.util.NonNull",
 			"libcore.util.Nullable",
```
</details>

### Verification Attempt 2 (Failed)
- **Failure Reason:** Failed 1/1 FAIL_TO_PASS test(s)
<details>
<summary><b>Verification Attempt 2: Feedback Sent to LLM</b></summary>

```text
Stage-3 SWE-bench Verification Failed:
- Patch applied cleanly: Yes
- FAIL_TO_PASS: 0/1 passed
- PASS_TO_PASS: 2/2 passed
- Summary: Failed 1/1 FAIL_TO_PASS test(s)
- Failing FAIL_TO_PASS entries: javac-NullLibrary3.java(lombok.transform.TestWithDelombok)
```
</details>

<details>
<summary><b>Verification Attempt 2: Evaluated Patch</b></summary>

```diff
diff --git a/src/core/lombok/core/handlers/HandlerUtil.java b/src/core/lombok/core/handlers/HandlerUtil.java
index 5e68f61..affdf43 100644
--- a/src/core/lombok/core/handlers/HandlerUtil.java
+++ b/src/core/lombok/core/handlers/HandlerUtil.java
@@ -51,6 +51,7 @@ import lombok.core.configuration.ConfigurationKey;
 import lombok.core.configuration.FlagUsageType;
 import lombok.experimental.Accessors;
 import lombok.experimental.FieldDefaults;
+import lombok.core.configuration.NullAnnotationLibrary;
 
 /**
  * Container for static utility methods useful for some of the standard lombok handlers, regardless of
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
- PASS_TO_PASS: 2/2 passed
- Summary: Failed 1/1 FAIL_TO_PASS test(s)
- Failing FAIL_TO_PASS entries: javac-NullLibrary3.java(lombok.transform.TestWithDelombok)
```
</details>

<details>
<summary><b>Verification Attempt 3: Evaluated Patch</b></summary>

```diff
diff --git a/src/core/lombok/core/handlers/HandlerUtil.java b/src/core/lombok/core/handlers/HandlerUtil.java
index 5e68f61..affdf43 100644
--- a/src/core/lombok/core/handlers/HandlerUtil.java
+++ b/src/core/lombok/core/handlers/HandlerUtil.java
@@ -51,6 +51,7 @@ import lombok.core.configuration.ConfigurationKey;
 import lombok.core.configuration.FlagUsageType;
 import lombok.experimental.Accessors;
 import lombok.experimental.FieldDefaults;
+import lombok.core.configuration.NullAnnotationLibrary;
 
 /**
  * Container for static utility methods useful for some of the standard lombok handlers, regardless of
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
### Base Commit: 984cd1d5cf0af7263efaf167dc308ab59406cd68

### Problem Statement:
[FEATURE]  Support Jakarta Nonnull/Nullable annotations
I ran into an issue with using Jakarta's `@Nullable` instead of javax (or checker).

I tried to add the config property :
```
lombok.addNullAnnotations = CUSTOM:jakarta.annotation.Nonnull:jakarta.annotation.Nullable
```

And it seems to partially work (e.g. for return values), but when using `@Builder` the  `@Nullable` is not copied to the parameter of the generated method `first()` on the Builder.

```
import jakarta.annotation.Nullable;
import java.util.List;
import lombok.Builder;
import lombok.Value;

@Value
@Builder
public class JakartaExample {

    @Nullable
    List<String> first;

}
```

I'd expect 

```
public JakartaExample.JakartaExampleBuilder first(@Nullable final List<String> first) {
      this.first = first;
      return this;
}
```
as a builder method, but currently the `@Nullable` is not copied (it does work for `javax` and `checkerframework` as expected)

Not sure if it's important, but if I use the javax or checker annotations the `@Nullable` is copied, even when `lombok.addNullAnnotations` has the custom value mentioned above. So it seems some annotations are copied by default, regardless of the value of `lombok.addNullAnnotations`


### Deterministic Static Analysis Facts (SootUp Bytecode Extractor):
=== CLASS HIERARCHY FACT ===
Target: lombok.javac.JavacAnnotationHandler
Method Override Filter: first

Superclasses:
 - java.lang.Object

Subclasses:
 (Found 39 subclasses across 29 declaring files/containers; 0 declaring first):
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
Method Override Filter: first

Superclasses:
 - java.lang.Object

Subclasses:
 (Found 36 subclasses across 26 declaring files/containers; 0 declaring first):
 Declaring outer files/classes: lombok.eclipse.handlers.HandleAccessors, lombok.eclipse.handlers.HandleBuilder, lombok.eclipse.handlers.HandleBuilderDefault, lombok.eclipse.handlers.HandleCleanup, lombok.eclipse.handlers.HandleConstructor, lombok.eclipse.handlers.HandleData, lombok.eclipse.handlers.HandleDelegate, lombok.eclipse.handlers.HandleEqualsAndHashCode, lombok.eclipse.handlers.HandleExtensionMethod, lombok.eclipse.handlers.HandleFieldNameConstants, lombok.eclipse.handlers.HandleGetter, lombok.eclipse.handlers.HandleHelper, lombok.eclipse.handlers.HandleJacksonized, lombok.eclipse.handlers.HandleLog, lombok.eclipse.handlers.HandleNonNull, ... (+11 more)

 [Declared in file/class: lombok.eclipse.handlers.HandleAccessors] (1 subclasses):
   - lombok.eclipse.handlers.HandleAccessors

 [Declared in file/class: lombok.eclipse.handlers.HandleBuilder] (1 subclasses):
  ... (truncated for budget)

=== CLASS HIERARCHY FACT ===
Target: lombok.javac.handlers.HandleBuilder
Method Override Filter: first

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
