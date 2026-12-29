package lombok;

import java.io.IOException;
import java.net.URI;
import java.util.Arrays;
import java.util.Locale;
import javax.tools.Diagnostic;
import javax.tools.DiagnosticCollector;
import javax.tools.JavaCompiler;
import javax.tools.JavaFileObject;
import javax.tools.SimpleJavaFileObject;
import javax.tools.ToolProvider;

import org.junit.Assert;
import org.junit.Test;

/**
 * Regression test for the SuperBuilder generic‑type‑annotation bug.
 * The source should compile without errors. On the buggy base commit
 * compilation fails with “wrong number of type arguments; required 3”.
 */
public class TestSelfRepro_3594 {

    private static final String SOURCE = ""
            + "package testbug;\n"
            + "\n"
            + "import lombok.Getter;\n"
            + "import lombok.experimental.SuperBuilder;\n"
            + "import java.lang.annotation.*;\n"
            + "\n"
            + "@Documented\n"
            + "@Target({ElementType.TYPE_USE, ElementType.ANNOTATION_TYPE})\n"
            + "@Retention(RetentionPolicy.RUNTIME)\n"
            + "interface ValidDouble {}\n"
            + "\n"
            + "@Getter\n"
            + "@SuperBuilder\n"
            + "class Parent<T extends Comparable<T>> {\n"
            + "    private T value;\n"
            + "}\n"
            + "\n"
            + "@SuperBuilder\n"
            + "class ChildWithAnnotation extends Parent<@ValidDouble Double> {}\n";

    @Test
    public void testSuperBuilderWithAnnotatedGenericCompiles() throws IOException {
        JavaCompiler compiler = ToolProvider.getSystemJavaCompiler();
        Assert.assertNotNull("JDK compiler not available", compiler);

        DiagnosticCollector<JavaFileObject> diagnostics = new DiagnosticCollector<>();
        JavaFileObject file = new InMemoryJavaFileObject("testbug.TestClasses", SOURCE);

        JavaCompiler.CompilationTask task = compiler.getTask(
                null, // default writer (stderr)
                null, // default file manager
                diagnostics,
                null, // no special options
                null, // no classes to be annotated
                Arrays.asList(file));

        boolean success = task.call();

        if (!success) {
            StringBuilder sb = new StringBuilder();
            for (Diagnostic<? extends JavaFileObject> d : diagnostics.getDiagnostics()) {
                sb.append(String.format(Locale.ROOT, "Error on line %d: %s%n", d.getLineNumber(), d.getMessage(Locale.ROOT)));
            }
            Assert.fail("Compilation failed when it should succeed:\n" + sb);
        }
    }

    /**
     * Simple in‑memory representation of a Java source file.
     */
    private static class InMemoryJavaFileObject extends SimpleJavaFileObject {
        private final String code;

        InMemoryJavaFileObject(String className, String code) {
            super(URI.create("string:///" + className.replace('.', '/') + Kind.SOURCE.extension), Kind.SOURCE);
            this.code = code;
        }

        @Override
        public CharSequence getCharContent(boolean ignoreEncodingErrors) {
            return code;
        }
    }
}
