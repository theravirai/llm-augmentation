package lombok.bytecode;

import static org.junit.Assert.*;

import java.io.File;
import java.io.IOException;
import java.io.StringWriter;
import java.util.Arrays;
import java.util.Collections;
import java.util.List;

import javax.tools.Diagnostic;
import javax.tools.DiagnosticListener;
import javax.tools.JavaCompiler;
import javax.tools.JavaCompiler.CompilationTask;
import javax.tools.JavaFileObject;
import javax.tools.SimpleJavaFileObject;

import org.junit.Test;

/**
 * Regression test for the bug where {@code @Helper} placed directly inside a method body
 * is incorrectly rejected. The test compiles a small source snippet that uses {@code @Helper}
 * without an extra block and asserts that compilation succeeds.
 */
public class TestHelperDirectInMethod {

    /**
     * Compiles the given source string using the system Java compiler with the current
     * classpath (which includes lombok.jar). Returns {@code true} if compilation succeeded,
     * {@code false} otherwise.
     */
    private static boolean compile(String className, String source, StringBuilder errorOut) throws IOException {
        JavaCompiler compiler = javax.tools.ToolProvider.getSystemJavaCompiler();
        if (compiler == null) {
            // Fallback for JDKs where the tool is not on the system classpath.
            try {
                compiler = (JavaCompiler) Class.forName("com.sun.tools.javac.api.JavacTool")
                        .getDeclaredConstructor().newInstance();
            } catch (Exception e) {
                throw new RuntimeException("Unable to obtain Java compiler", e);
            }
        }

        // Use the same classpath as the test JVM so Lombok is available.
        String classpath = System.getProperty("java.class.path");
        List<String> options = Arrays.asList("-classpath", classpath, "-d", getTempDir().getAbsolutePath());

        StringWriter out = new StringWriter();
        StringBuilder diagnostics = new StringBuilder();

        DiagnosticListener<JavaFileObject> listener = diagnostic -> diagnostics.append(diagnostic.toString()).append('\n');

        JavaFileObject fileObject = new StringJavaFileObject(className.replace('.', '/') + ".java", source);
        CompilationTask task = compiler.getTask(out, null, listener, options, null, Collections.singletonList(fileObject));

        Boolean result = task.call();
        if (result != null && result) {
            return true;
        } else {
            errorOut.append(diagnostics);
            return false;
        }
    }

    private static File getTempDir() {
        File dir = new File(System.getProperty("java.io.tmpdir"), "lombok-helper-test");
        dir.mkdirs();
        return dir;
    }

    /**
     * The source that reproduces the bug. It uses @Helper directly inside a method body.
     */
    private static final String SOURCE = ""
            + "import lombok.experimental.Helper;\n"
            + "\n"
            + "public class L1 {\n"
            + "  int someMethod(int arg1) {\n"
            + "    int localVar = 5;\n"
            + "    @Helper class Helpers {\n"
            + "      int helperMethod(int arg) {\n"
            + "        return arg + localVar;\n"
            + "      }\n"
            + "    }\n"
            + "    return helperMethod(10);\n"
            + "  }\n"
            + "}\n";

    @Test
    public void testHelperDirectlyInMethodCompiles() throws Exception {
        StringBuilder errors = new StringBuilder();
        boolean ok = compile("L1", SOURCE, errors);
        if (!ok) {
            // The bug manifests as a compilation error with the message added by HandleHelper.
            // We assert failure with the captured diagnostics to make the test fail on the buggy version.
            fail("Compilation failed (expected success on fixed Lombok). Diagnostics:\n" + errors);
        }
    }

    /**
     * Simple in‑memory JavaFileObject backed by a string.
     */
    private static class StringJavaFileObject extends SimpleJavaFileObject {
        private final String content;

        protected StringJavaFileObject(String name, String content) {
            super(new File(name).toURI(), Kind.SOURCE);
            this.content = content;
        }

        @Override
        public CharSequence getCharContent(boolean ignoreEncodingErrors) {
            return content;
        }
    }
}
