package com.google.gson;

import com.google.gson.Gson;
import org.junit.Test;
import static org.junit.Assert.assertEquals;

public class TestSelfRepro_2158 {
  @Test
  public void testByteAdapterSerializesWithConversion() {
    String json = new Gson().toJson(1.5, byte.class);
    assertEquals("1", json);
  }
}
