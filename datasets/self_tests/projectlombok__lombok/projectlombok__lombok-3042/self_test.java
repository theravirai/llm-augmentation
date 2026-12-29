package lombok.core;

import lombok.bytecode.TestClassFileMetaData;
import org.junit.Test;

import java.io.File;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;

public class TestSelfRepro_3042 {

    @Test
    public void testAllArgsConstructorWithArrayAnnotationCompiles() throws Exception {
        String source = ""
                + "import lombok.AllArgsConstructor;\n"
                + "\n"
                + "@AllArgsConstructor(onConstructor_ = @AnnotationWithArrayArgument({ \"test\" }))\n"
                + "class TestClass {\n"
                + "  public @interface AnnotationWithArrayArgument {\n"
                + "    String[] value();\n"
                + "  }\n"
                + "}\n";

        // Create a temporary Java source file
        File tempFile = File.createTempFile("TestClass", ".java");
        Files.write(tempFile.toPath(), source.getBytes(StandardCharsets.UTF_8));

        // Attempt to compile the source using Lombok's test compile utility.
        // The utility asserts successful compilation; any failure (e.g., NPE in Lombok) will cause this test to fail.
        TestClassFileMetaData.compile(tempFile);

        // Clean up the temporary file
        tempFile.delete();
    }
}
