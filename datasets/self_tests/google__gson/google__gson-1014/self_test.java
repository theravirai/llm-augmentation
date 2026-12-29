package com.google.gson.internal.bind;

import com.google.gson.JsonObject;
import com.google.gson.stream.JsonToken;
import java.io.IOException;
import junit.framework.TestCase;

@SuppressWarnings("resource")
public class TestSelfRepro_1014 extends TestCase {
  public void testSkipValueTopLevelObject() throws IOException {
    JsonTreeReader reader = new JsonTreeReader(new JsonObject());
    // Initially positioned at the beginning of the object
    assertEquals(JsonToken.BEGIN_OBJECT, reader.peek());
    // Skip the whole object
    reader.skipValue();
    // After skipping, we should be at the end of the document, not an exception
    assertEquals(JsonToken.END_DOCUMENT, reader.peek());
  }
}
