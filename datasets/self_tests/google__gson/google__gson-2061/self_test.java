package com.google.gson.stream;

import java.io.IOException;
import java.io.Reader;
import java.io.StringReader;
import junit.framework.TestCase;

import static com.google.gson.stream.JsonToken.*;

@SuppressWarnings("resource")
public final class TestSelfRepro_2061 extends TestCase {

  public void testHasNextAtEndDocument() throws IOException {
    JsonReader reader = new JsonReader(reader("null"));
    // Verify the first token is NULL
    assertEquals(NULL, reader.peek());
    // Consume the null token
    reader.nextNull();
    // After consuming the only token we are at END_DOCUMENT; hasNext should be false
    assertFalse(reader.hasNext());
    // Peek should now report END_DOCUMENT
    assertEquals(END_DOCUMENT, reader.peek());
  }

  // Helper method identical to the one used in existing JsonReaderTest
  private Reader reader(final String s) {
    /* if (true) */ return new StringReader(s);
    /* return new Reader() {
      int position = 0;
      @Override public int read(char[] buffer, int offset, int count) throws IOException {
        if (position == s.length()) {
          return -1;
        } else if (count > 0) {
          buffer[offset] = s.charAt(position++);
          return 1;
        } else {
          throw new IllegalArgumentException();
        }
      }
      @Override public void close() throws IOException {
      }
    }; */
  }
}
