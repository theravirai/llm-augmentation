package lombok.transform;

import static org.junit.Assert.assertTrue;
import static org.junit.Assert.assertNotNull;

import org.junit.Test;

import javax.tools.*;
import java.io.IOException;
import java.nio.file.*;
import java.util.*;

public class TestSelfRepro_3326 {

    @Test
    public void testUtilityClassWithGenericsCompiles() throws IOException {
        // Create a temporary directory for the source file.
        Path tempDir = Files.createTempDirectory("lombok-test-");
        tempDir.toFile().deleteOnExit();

        // Source code reproducing the issue.
        String source = ""
                + "import lombok.experimental.UtilityClass;\n"
                + "\n"
                + "@UtilityClass\n"
                + "class Converter {\n"
                + "    <T> T convertValue(Class<T> toValueType) { return null; }\n"
                + "    DTO convert(Object json) { return convertValue(DTO.class); }\n"
                + "    Object convert(DTO dto) { return null; }\n"
                + "    class DTO {}\n"
                + "}\n";

        Path sourceFile = tempDir.resolve("Converter.java");
        Files.write(sourceFile, source.getBytes());
        sourceFile.toFile().deleteOnExit();

        // Obtain the system Java compiler.
        JavaCompiler compiler = ToolProvider.getSystemJavaCompiler();
        assertNotNull("System JavaCompiler not available (JDK required)", compiler);

        // Prepare compilation.
        DiagnosticCollector<JavaFileObject> diagnostics = new DiagnosticCollector<>();
        StandardJavaFileManager fileManager = compiler.getStandardFileManager(diagnostics, null, null);

        // Use the current classpath so Lombok's annotation processor is available.
        String classpath = System.getProperty("java.class.path");
        Iterable<String> options = Arrays.asList("-classpath", classpath);

        Iterable<? extends JavaFileObject> compilationUnits =
                fileManager.getJavaFileObjectsFromFiles(Collections.singletonList(sourceFile.toFile()));

        JavaCompiler.CompilationTask task = compiler.getTask(
                null, fileManager, diagnostics, options, null, compilationUnits);

        // Perform compilation and assert success.
        boolean success = task.call();
        fileManager.close();

        assertTrue("Compilation failed; Lombok @UtilityClass with generics should compile without error.", success);
    }
}
