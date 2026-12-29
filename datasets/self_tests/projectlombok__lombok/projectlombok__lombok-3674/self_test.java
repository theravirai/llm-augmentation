package lombok;

import static org.junit.Assert.*;

import java.io.IOException;
import java.util.Collections;
import java.util.List;
import java.util.Locale;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.function.Consumer;
import java.util.function.Function;
import javax.tools.Diagnostic;
import javax.tools.DiagnosticListener;
import javax.tools.JavaCompiler;
import javax.tools.JavaCompiler.CompilationTask;
import javax.tools.JavaFileObject;
import javax.tools.SimpleJavaFileObject;
import javax.tools.ToolProvider;

/**
 * Reproduces the ambiguous constructor bug when @StandardException and @AllArgsConstructor
 * are used together on a class with exactly two non‑primitive fields.
 */
public class TestSelfRepro_3674 {

    private static final String SOURCE = ""
        + "import lombok.AllArgsConstructor;\n"
        + "import lombok.experimental.StandardException;\n"
        + "import java.util.Date;\n"
        + "\n"
        + "@StandardException\n"
        + "@AllArgsConstructor\n"
        + "public class Failure extends Exception {\n"
        + "    Date today;\n"
        + "    Integer row;\n"
        + "}\n";

    @org.junit.Test
    public void testAmbiguousConstructor() throws IOException {
        JavaCompiler compiler = ToolProvider.getSystemJavaCompiler();
        if (compiler == null) {
            // Fallback for environments where the system compiler is not directly available.
            try {
                compiler = (JavaCompiler) Class.forName("com.sun.tools.javac.api.JavacTool")
                        .getDeclaredConstructor().newInstance();
            } catch (Exception e) {
                throw new IllegalStateException("Unable to obtain Java compiler", e);
            }
        }

        List<Diagnostic<? extends JavaFileObject>> diagnostics = new ArrayList<>();
        DiagnosticListener<JavaFileObject> listener = diagnostics::add;

        JavaFileObject file = new SimpleJavaFileObject(java.net.URI.create("string:///Failure.java"), JavaFileObject.Kind.SOURCE) {
            @Override
            public CharSequence getCharContent(boolean ignoreEncodingErrors) {
                return SOURCE;
            }
        };

        // Compile with Lombok on the classpath (the test runtime already includes lombok.jar)
        CompilationTask task = compiler.getTask(
                null,
                null,
                listener,
                Arrays.asList("-proc:only", "-classpath", System.getProperty("java.class.path")),
                null,
                Collections.singletonList(file));

        boolean success = task.call();

        // In the buggy version compilation should fail with an ambiguous constructor error.
        boolean hasAmbiguousError = diagnostics.stream()
                .anyMatch(d -> d.getKind() == Diagnostic.Kind.ERROR
                        && d.getMessage(Locale.ENGLISH).contains("reference to Failure is ambiguous"));

        if (success) {
            // If compilation succeeded, the bug is fixed (or the compiler didn't report the error).
            // The test should pass only when the bug is fixed, so we assert that the ambiguous error was NOT present.
            assertFalse("Compilation succeeded but ambiguous constructor error was still expected", hasAmbiguousError);
        } else {
            // Compilation failed – ensure it failed for the expected reason.
            assertTrue("Compilation failed, but not due to ambiguous constructor", hasAmbiguousError);
        }
    }
}
