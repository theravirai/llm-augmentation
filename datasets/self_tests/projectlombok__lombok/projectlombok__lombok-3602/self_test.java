package lombok.bytecode;

import static org.junit.Assert.*;

import java.io.File;
import java.io.IOException;

import lombok.core.DiagnosticsReceiver;
import lombok.core.PostCompiler;
import org.junit.Test;

/**
 * Reproduces the bug where {@code lombok.Lombok.sneakyThrow} remains in the constant pool
 * after the post‑compiler runs. The test asserts that the reference is removed.
 */
public class TestSelfRepro_3602 {

	/**
	 * Compiles a tiny class that uses @SneakyThrows and checks that the sneakyThrow call
	 * is eliminated from the constant pool after post‑compilation.
	 */
	@Test
	public void testSneakyThrowsConstantPoolCleanup() throws IOException {
		// Compile the source file that contains a @SneakyThrows method.
		// The resource file is part of the test suite and contains:
		//   import lombok.SneakyThrows;
		//   public class PostCompileSneaky {
		//       @SneakyThrows public void test() { throw new Exception(""); }
		//   }
		byte[] compiled = TestClassFileMetaData.compile(new File("test/bytecode/resource/PostCompileSneaky.java"));

		// Verify that before post‑compilation the class file indeed contains a reference
		// to lombok/Lombok.sneakyThrow (the bug manifests here).
		assertTrue("Before post compilation, expected lombok.Lombok.sneakyThrow() call in compiled code, but it's not there",
				new ClassFileMetaData(compiled).usesMethod("lombok/Lombok", "sneakyThrow"));

		// Apply the Lombok post‑compiler transformations.
		DiagnosticsReceiver receiver = new DiagnosticsReceiver() {
			@Override public void addWarning(String message) {
				// Any warning indicates unexpected behaviour.
				fail("Unexpected warning during post‑compilation: " + message);
			}
			@Override public void addError(String message) {
				fail("Unexpected error during post‑compilation: " + message);
			}
		};
		byte[] transformed = PostCompiler.applyTransformations(compiled, "PostCompileSneaky.java", receiver);

		// After transformation the sneakyThrow reference must be gone.
		assertFalse("After post compilation, lombok.Lombok.sneakyThrow should have been removed from the constant pool",
				new ClassFileMetaData(transformed).usesMethod("lombok/Lombok", "sneakyThrow"));
	}
}
