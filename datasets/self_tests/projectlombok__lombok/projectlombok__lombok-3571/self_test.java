package lombok;

import org.junit.Assert;
import org.junit.Test;

import javax.tools.*;
import java.util.Arrays;
import java.util.List;

/**
 * Reproduces the issue where a nested record annotated with @Builder inside a generic class
 * fails to compile because the generated builder incorrectly references the outer class's type
 * parameters. The test asserts that compilation succeeds; on the buggy version it will fail.
 */
public class TestSelfRepro_3571 {

    @Test
    public void testBuilderOnNestedRecordInGenericClassCompiles() throws Exception {
        String source = ""
                + "import lombok.Builder;\n"
                + "public class Reproducer<T> {\n"
                + "    @Builder\n"
                + "    public record NestedRecord(String value) {}\n"
                + "}\n";

        JavaCompiler compiler = ToolProvider.getSystemJavaCompiler();
        Assert.assertNotNull("JavaCompiler not available (running on a JRE without tools.jar?)", compiler);

        DiagnosticCollector<JavaFileObject> diagnostics = new DiagnosticCollector<>();
        JavaFileObject file = new JavaSourceFromString("Reproducer", source);
        Iterable<? extends JavaFileObject> compilationUnits = Arrays.asList(file);

        // Use Lombok's annotation processor directly.
        List<String> options = Arrays.asList(
                "-proc:only",
                "-processor", "lombok.launch.AnnotationProcessor$AnnotationProcessor",
                "-source", "17",
                "-target", "17"
        );

        JavaCompiler.CompilationTask task = compiler.getTask(
                null, null, diagnostics, options, null, compilationUnits);

        boolean success = task.call();

        // The test should pass only when compilation succeeds (i.e., the bug is fixed).
        Assert.assertTrue(
                "Compilation failed (bug present). Diagnostics: " + diagnostics.getDiagnostics(),
                success);
    }

    /**
     * Simple {@link JavaFileObject} implementation that holds source code in a string.
     */
    static class JavaSourceFromString extends SimpleJavaFileObject {
        final String code;

        JavaSourceFromString(String name, String code) {
            super(java.net.URI.create("string:///" + name.replace('.', '/') + Kind.SOURCE.extension), Kind.SOURCE);
            this.code = code;
        }

        @Override
        public CharSequence getCharContent(boolean ignoreEncodingErrors) {
            return code;
        }
    }
}
