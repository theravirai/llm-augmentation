package lombok;

import lombok.Getter;
import lombok.experimental.SuperBuilder;
import org.junit.Test;
import static org.junit.Assert.*;

@SuperBuilder
@Getter
class B {
    private final int a;
}

@SuperBuilder
class A extends B {
    // No additional fields
}

public class TestSelfRepro_3215 {

    @Test
    public void testSuperBuilderInheritance() {
        A instance = A.builder().a(42).build();
        assertEquals(Integer.valueOf(42), instance.getA());
    }
}
