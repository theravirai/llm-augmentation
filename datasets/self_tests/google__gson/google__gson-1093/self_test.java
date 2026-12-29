package com.google.gson.stream;

import java.io.IOException;
import java.io.StringWriter;
import junit.framework.TestCase;

@SuppressWarnings("resource")
public final class TestSelfRepro_1093 extends TestCase {

  public void testLenientNonFiniteDoubleViaPrimitive() throws IOException {
    StringWriter sw = new StringWriter();
    JsonWriter writer = new JsonWriter(sw);
    writer.setLenient(true);
    writer.beginArray();
    // This should succeed in lenient mode and write the literal "NaN"
    writer.value(Double.NaN);
    writer.endArray();
    writer.close();

    assertEquals("[NaN]", sw.toString());
  }
}
