package lombok.transform;

import java.io.File;
import java.io.FileOutputStream;
import java.io.OutputStreamWriter;
import java.io.Writer;
import java.nio.charset.StandardCharsets;

import lombok.DirectoryRunner;
import org.junit.runner.RunWith;

/**
 * Reproduces the @Builder.Default generic type inference bug on Java 11.
 * The test writes a source file containing the problematic pattern to a temporary
 * directory and asks DirectoryRunner to compile it with Lombok's DELOMBOK
 * compiler. The compilation should succeed; on the buggy base commit it fails,
 * causing the test to fail.
 */
@RunWith(DirectoryRunner.class)
public class TestSelfRepro_3052 extends DirectoryRunner.TestParams {
	@Override
	public File getBeforeDirectory() {
		try {
			// Create a unique temporary directory for this test run.
			File dir = new File(System.getProperty("java.io.tmpdir"),
					"lombok_builder_default_test_" + System.nanoTime());
			if (!dir.mkdirs() && !dir.isDirectory()) {
				throw new RuntimeException("Failed to create temp directory: " + dir);
			}
			File src = new File(dir, "MyTest.java");
			try (Writer w = new OutputStreamWriter(new FileOutputStream(src), StandardCharsets.UTF_8)) {
				w.write("import lombok.Builder;\n");
				w.write("import lombok.Value;\n");
				w.write("@Builder\n");
				w.write("public class MyTest {\n");
				w.write("    @Builder.Default\n");
				w.write("    String foo = doSth(MyClass.myInt(), MyClass.myChar());\n");
				w.write("    @Value\n");
				w.write("    static class MyClass<T> {\n");
				w.write("        T value;\n");
				w.write("        static MyClass<Integer> myInt() { return new MyClass<>(42); }\n");
				w.write("        static MyClass<Character> myChar() { return new MyClass<>('A'); }\n");
				w.write("    }\n");
				w.write("    static String doSth(MyClass<Integer> i, MyClass<Character> c) {\n");
				w.write("        return i.value.toString() + c.value.toString();\n");
				w.write("    }\n");
				w.write("    public static void main(String... args) {\n");
				w.write("        MyTest test = MyTest.builder().build();\n");
				w.write("        System.out.println(test.foo);\n");
				w.write("    }\n");
				w.write("}\n");
			}
			return dir;
		} catch (Exception e) {
			throw new RuntimeException(e);
		}
	}

	@Override
	public File getAfterDirectory() {
		// No transformation comparison needed; reuse the before directory.
		return getBeforeDirectory();
	}

	@Override
	public File getMessagesDirectory() {
		// Use an existing messages directory; we expect no messages.
		return new File("test/transform/resource/messages-delombok");
	}

	@Override
	public DirectoryRunner.Compiler getCompiler() {
		return DirectoryRunner.Compiler.DELOMBOK;
	}

	@Override
	public boolean printErrors() {
		return true;
	}

	@Override
	public boolean expectChanges() {
		// The source should compile without any Lombok‑generated changes.
		return false;
	}
}
