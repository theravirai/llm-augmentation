package lombok;

import static org.junit.Assert.*;

import java.lang.annotation.Annotation;
import java.lang.reflect.Method;
import java.lang.reflect.Parameter;

import jakarta.annotation.Nullable;
import lombok.Builder;
import lombok.Value;

/**
 * Regression test for issue: Builder setter does not copy @Nullable from field when using
 * a custom null‑annotation library (jakarta.annotation.Nullable).
 *
 * The test relies on Lombok's configuration file {@code lombok.config} being present at the project root.
 * The file must contain the line:
 *
 *   lombok.addNullAnnotations = CUSTOM:jakarta.annotation.Nonnull:jakarta.annotation.Nullable
 *
 * This mirrors the configuration described in the issue report.
 *
 * The test compiles a simple class with a @Builder and a field annotated with @Nullable,
 * then uses reflection to verify that the generated builder method's parameter carries the same
 * @Nullable annotation.
 */
public class TestSelfRepro_3350 {

    @Value
    @Builder
    public static class JakartaExample {
        @Nullable
        java.util.List<String> first;
    }

    @org.junit.Test
    public void testBuilderCopiesJakartaNullable() throws Exception {
        // The builder class is generated as JakartaExample.JakartaExampleBuilder
        Class<?> builderClass = Class.forName("lombok.TestSelfRepro_3350$JakartaExample$JakartaExampleBuilder");

        // Find the builder setter method for the field 'first'
        Method setter = null;
        for (Method m : builderClass.getDeclaredMethods()) {
            if (m.getName().equals("first") && m.getParameterCount() == 1) {
                setter = m;
                break;
            }
        }
        assertNotNull("Builder should have a method named 'first' with one parameter", setter);

        // Verify that the single parameter is annotated with jakarta.annotation.Nullable
        Parameter param = setter.getParameters()[0];
        Annotation[] annos = param.getAnnotations();
        boolean hasNullable = false;
        for (Annotation a : annos) {
            if (a.annotationType().getName().equals("jakarta.annotation.Nullable")) {
                hasNullable = true;
                break;
            }
        }
        assertTrue("@Nullable should be copied to the builder setter parameter", hasNullable);
    }
}
