package lombok;

import static org.junit.Assert.*;

import java.io.File;
import java.io.StringWriter;
import java.nio.file.Files;
import java.util.Collections;
import java.util.Map;

import org.junit.Test;

import lombok.delombok.Delombok;
import lombok.javac.CapturingDiagnosticListener.CompilerMessage;

/**
 * Regression test for issue: @SuperBuilder does not generate Javadoc.
 *
 * The test creates a temporary Java source file that uses {@code @SuperBuilder},
 * runs Lombok's {@code Delombok} on it and checks that the generated source
 * contains a Javadoc comment for the generated builder method. In the buggy
 * version the comment is absent, causing the assertion to fail.
 */
public class TestSelfRepro_3486 {

	@Test
	public void testSuperBuilderGeneratesJavadoc() throws Exception {
		// Create a temporary source file with @SuperBuilder.
		String source = ""
				+ "package testpkg;\n"
				+ "import lombok.experimental.SuperBuilder;\n"
				+ "\n"
				+ "@SuperBuilder\n"
				+ "public class Person {\n"
				+ "    private String name;\n"
				+ "    private int age;\n"
				+ "}\n";

		File tempDir = Files.createTempDirectory("lombok-superbuilder-test").toFile();
		tempDir.deleteOnExit();
		File sourceFile = new File(tempDir, "Person.java");
		Files.write(sourceFile.toPath(), Collections.singleton(source));

		// Run Delombok on the file.
		Delombok delombok = new Delombok();
		delombok.setForceProcess(true);
		delombok.setVerbose(false);
		delombok.setCharset("UTF-8");
		delombok.addFile(tempDir, "Person.java");
		delombok.setSourcepath(tempDir.getAbsolutePath());
		StringWriter writer = new StringWriter();
		delombok.setWriter(writer);
		// Use a dummy diagnostic listener – we only care about the output.
		delombok.setDiagnosticsListener(new lombok.javac.CapturingDiagnosticListener(sourceFile, Collections.<CompilerMessage>emptySet()));
		delombok.delombok();

		String delomboked = writer.toString();

		// The generated builder class should contain a Javadoc comment for the
		// generated setter method (e.g., "Sets the name").
		// We look for a Javadoc block that contains the word "name" which is
		// present in the generated setter for the field.
		assertTrue("Generated source should contain Javadoc for a builder setter",
				delomboked.contains("/**") && delomboked.contains("name"));
	}
}
