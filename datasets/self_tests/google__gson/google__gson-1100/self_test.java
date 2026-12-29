package com.google.gson.functional;

import com.google.gson.Gson;
import com.google.gson.GsonBuilder;
import junit.framework.TestCase;
import java.util.Date;

/**
 * Regression test for issue where GsonBuilder.setDateFormat causes a NullPointerException
 * when serializing a POJO that contains a null Date field.
 */
public class TestSelfRepro_1100 extends TestCase {

  /** Simple POJO with a Date field that may be null. */
  private static class Person {
    // No initializer; defaults to null.
    Date age;
  }

  public void testDateSerializationWithNullField() {
    // Configure Gson with a custom date format.
    Gson gson = new GsonBuilder()
        .setDateFormat("yyyy-MM-dd")
        .create();

    Person p = new Person(); // age is null

    // Serializing should not throw NPE. It should produce JSON where the field is omitted
    // (default behavior) or, if serializeNulls() were used, it would be "null".
    // The important part is that no exception is thrown.
    String json = gson.toJson(p);

    // The default Gson configuration omits null fields, so we expect an empty object.
    assertEquals("{}", json);
  }
}
