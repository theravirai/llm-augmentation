package lombok;

import static org.junit.Assert.fail;

import java.io.File;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Arrays;
import java.util.Locale;

import javax.tools.Diagnostic;
import javax.tools.DiagnosticCollector;
import javax.tools.JavaCompiler;
import javax.tools.JavaCompiler.CompilationTask;
import javax.tools.JavaFileObject;
import javax.tools.StandardJavaFileManager;
import javax.tools.ToolProvider;

import org.junit.Test;

/**
 * Reproduces the bug where {@code lombok.fieldDefaults.default*} settings are incorrectly applied to Java records.
 * The test creates a temporary directory containing a {@code lombok.config} file that enables defaultPrivate and
 * defaultFinal, then compiles a simple record. Compilation should succeed; on the buggy version it fails with
 * “@FieldDefaults is only supported on a class or an enum.”
 */
public class TestSelfRepro_3009 {

	@Test
	public void testRecordCompilesWithFieldDefaultsConfig() throws Exception {
		// Create a temporary directory that will act as the project root.
		Path tempDir = Files.createTempDirectory("lombok-test-");
		try {
			// Write lombok.config with the problematic settings.
			String configContent = ""
					+ "lombok.fieldDefaults.defaultPrivate = true\n"
					+ "lombok.fieldDefaults.defaultFinal = true\n";
			Files.writeString(tempDir.resolve("lombok.config"), configContent);

			// Write a simple record source file.
			String source = "public record Foo() {}\n";
			Path sourceFile = tempDir.resolve("Foo.java");
			Files.writeString(sourceFile, source);

			// Obtain a Java compiler (fallback to JavacTool if needed).
			JavaCompiler compiler = ToolProvider.getSystemJavaCompiler();
			if (compiler == null) {
				try {
					compiler = (JavaCompiler) Class.forName("com.sun.tools.javac.api.JavacTool")
							.getConstructor().newInstance();
				} catch (Exception e) {
					fail("No Java compiler available in this environment.");
					return;
				}
			}

			DiagnosticCollector<JavaFileObject> diagnostics = new DiagnosticCollector<>();
			StandardJavaFileManager fileManager = compiler.getStandardFileManager(diagnostics, null, null);

			// Ensure Lombok (the current classpath) is on the compiler classpath.
			String classpath = System.getProperty("java.class.path");
			Iterable<String> options = Arrays.asList("-classpath", classpath);

			Iterable<? extends JavaFileObject> compilationUnits = fileManager
					.getJavaFileObjectsFromFiles(Arrays.asList(sourceFile.toFile()));

			CompilationTask task = compiler.getTask(null, fileManager, diagnostics, options, null,
					compilationUnits);

			boolean success = task.call();
			fileManager.close();

			if (!success) {
				StringBuilder sb = new StringBuilder();
				for (Diagnostic<? extends JavaFileObject> d : diagnostics.getDiagnostics()) {
					sb.append(d.getKind()).append(": ").append(d.getMessage(Locale.ENGLISH)).append('\n');
				}
				fail("Compilation failed when it should have succeeded:\n" + sb.toString());
			}
		} finally {
			// Clean up the temporary directory.
			deleteRecursively(tempDir.toFile());
		}
	}

	private static void deleteRecursively(File file) {
		if (file.isDirectory()) {
			for (File child : file.listFiles()) {
				deleteRecursively(child);
			}
		}
		file.delete();
	}
}
