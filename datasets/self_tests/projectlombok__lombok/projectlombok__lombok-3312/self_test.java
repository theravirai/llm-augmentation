package lombok;

import static org.junit.Assert.*;

import java.io.StringWriter;
import java.util.Collections;
import javax.tools.Diagnostic;
import javax.tools.DiagnosticListener;
import javax.tools.JavaCompiler;
import javax.tools.JavaCompiler.CompilationTask;
import javax.tools.JavaFileObject;
import javax.tools.SimpleJavaFileObject;
import javax.tools.ToolProvider;

import org.junit.Test;

public class TestSelfRepro_3312 {

    private static class StringJavaFileObject extends SimpleJavaFileObject {
        private final String content;

        protected StringJavaFileObject(String name, String content) {
            super(new java.io.File(name).toURI(), Kind.SOURCE);
            this.content = content;
        }

        @Override
        public CharSequence getCharContent(boolean ignoreEncodingErrors) {
            return content;
        }
    }

    @Test
    public void testExtensionMethodUnrelatedCallFails() {
        String source = ""
                + "import lombok.experimental.ExtensionMethod;\n"
                + "\n"
                + "@ExtensionMethod({java.lang.String.class, TestSelfRepro_3312.Extension.class})\n"
                + "public class Bug {\n"
                + "    public static void main(String[] args) {\n"
                + "        if (\"foo\".startsWith(\"f\")) System.exit(0);\n"
                + "    }\n"
                + "    public static class Extension {}\n"
                + "}\n";

        JavaCompiler compiler = ToolProvider.getSystemJavaCompiler();
        assertNotNull("Javac compiler not available", compiler);

        StringWriter out = new StringWriter();
        StringBuilder errorMessages = new StringBuilder();

        DiagnosticListener<JavaFileObject> listener = new DiagnosticListener<JavaFileObject>() {
            @Override
            public void report(Diagnostic<? extends JavaFileObject> diagnostic) {
                errorMessages.append(diagnostic.getMessage(null)).append("\n");
            }
        };

        CompilationTask task = compiler.getTask(out, null, listener, null, null,
                Collections.singletonList(new StringJavaFileObject("Bug.java", source)));

        boolean success = task.call();

        // In the buggy version compilation should fail with an incompatible types error.
        assertFalse("Compilation should fail due to erroneous ExtensionMethod transformation", success);
        assertTrue("Expected error about incompatible types", errorMessages.toString().contains("incompatible types"));
    }
}
