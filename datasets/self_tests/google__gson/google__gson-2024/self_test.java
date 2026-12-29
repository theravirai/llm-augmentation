package com.google.gson;

import static org.junit.Assert.assertEquals;
import static org.junit.Assert.fail;

import java.lang.reflect.Field;
import org.junit.Test;

/**
 * Regression test for the missing {@code UPPER_CASE_WITH_UNDERSCORES}
 * {@link FieldNamingPolicy}. The test verifies that the enum constant exists
 * and that it correctly translates a camel‑case field name to an upper‑case
 * underscore form.
 */
public class TestSelfRepro_2024 {

  @Test
  public void testUpperCaseWithUnderscoresPolicyExistsAndWorks() throws Exception {
    // Verify that the enum constant is present
    FieldNamingPolicy policy;
    try {
      policy = (FieldNamingPolicy) FieldNamingPolicy.class
          .getField("UPPER_CASE_WITH_UNDERSCORES")
          .get(null);
    } catch (NoSuchFieldException e) {
      fail("FieldNamingPolicy.UPPER_CASE_WITH_UNDERSCORES should exist");
      return; // unreachable, but keeps the compiler happy
    }

    // Verify its translation behavior
    class Dummy {
      int productList;
    }
    Field field = Dummy.class.getDeclaredField("productList");
    String jsonName = policy.translateName(field);
    assertEquals("PRODUCT_LIST", jsonName);
  }
}
