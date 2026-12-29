package lombok;

import static org.junit.Assert.assertTrue;
import static org.junit.Assert.fail;

import java.io.File;
import java.io.IOException;
import java.net.URI;
import java.util.Arrays;
import java.util.Collections;
import java.util.List;

import javax.tools.Diagnostic;
import javax.tools.DiagnosticListener;
import javax.tools.JavaCompiler;
import javax.tools.JavaCompiler.CompilationTask;
import javax.tools.JavaFileObject;
import javax.tools.SimpleJavaFileObject;
import javax.tools.ToolProvider;

import org.junit.Test;

/**
 * Reproduces Lombok issue where @SuperBuilder fails to compile when a generic type is bound to an array.
 * The test asserts that the snippet compiles without errors. On the buggy version the compilation fails,
 * causing the test to fail. After the fix the test passes.
 */
public class TestSelfRepro_3697 {

    private static final String SOURCE = ""
            + "import lombok.experimental.SuperBuilder;\n"
            + "import java.io.Serializable;\n"
            + "\n"
            + "@SuperBuilder\n"
            + "public abstract class AbstractGenericsClass<S extends Serializable> { }\n"
            + "\n"
            + "@SuperBuilder\n"
            + "public class GenericsClass extends AbstractGenericsClass<Integer[]> { }\n";

    @Test
    public void testSuperBuilderGenericsArrayCompiles() throws IOException {
        // Prepare a temporary directory for compiled classes
        File tempDir = new File(System.getProperty("java.io.tmpdir"), "lombok-superbuilder-test");
        if (!tempDir.mkdirs() && !tempDir.isDirectory()) {
            fail("Could not create temporary directory: " + tempDir.getAbsolutePath());
        }

        // Set up the Java compiler
        JavaCompiler compiler = ToolProvider.getSystemJavaCompiler();
        if (compiler == null) {
            // Fallback for JDKs where the tool is not on the default classpath
            try {
                compiler = (JavaCompiler) Class.forName("com.sun.tools.javac.api.JavacTool")
                        .getConstructor().newInstance();
            } catch (Exception e) {
                throw new IllegalStateException("No Java compiler available", e);
            }
        }

        // Capture diagnostics (errors/warnings)
        final StringBuilder diagnosticsBuilder = new StringBuilder();
        DiagnosticListener<JavaFileObject> diagnosticsListener = new DiagnosticListener<JavaFileObject>() {
            @Override
            public void report(Diagnostic<? extends JavaFileObject> diagnostic) {
                diagnosticsBuilder.append(diagnostic.getKind())
                        .append(": ")
                        .append(diagnostic.getMessage(null))
                        .append("\n");
            }
        };

        // Compiler options: use current classpath and output directory
        List<String> options = Arrays.asList(
                "-classpath", System.getProperty("java.class.path"),
                "-d", tempDir.getAbsolutePath()
        );

        // Create a JavaFileObject from the source string
        JavaFileObject compilationUnit = new SimpleJavaFileObject(
                URI.create("string:///SuperBuilderGenericsArrayTest.java"), JavaFileObject.Kind.SOURCE) {
            @Override
            public CharSequence getCharContent(boolean ignoreEncodingErrors) {
                return SOURCE;
            }
        };

        // Perform compilation
        CompilationTask task = compiler.getTask(
                null, // default Writer for output
                null, // default file manager
                diagnosticsListener,
                options,
                null, // no annotation processing classes specified
                Collections.singleton(compilationUnit)
        );

        Boolean result = task.call();

        // Assert compilation succeeded
        assertTrue("Compilation failed. Diagnostics:\n" + diagnosticsBuilder.toString(), Boolean.TRUE.equals(result));
    }
}
