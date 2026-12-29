package lombok.recordtest;

import lombok.NonNull;
import org.junit.Test;

import static org.junit.Assert.assertThrows;

record NamedByteArray(@NonNull String name, byte @NonNull [] bytes) {
}

public class TestSelfRepro_3371 {

    @Test
    public void testConstructorDoesNotAcceptNulls() {
        // The name field is correctly checked for null.
        assertThrows(NullPointerException.class, () -> new NamedByteArray(null, new byte[0]));
        // The array field should also be checked for null, but currently Lombok fails to generate this check.
        assertThrows(NullPointerException.class, () -> new NamedByteArray("name", null));
    }
}
