package com.google.gson;

import static org.junit.Assert.assertThrows;

import com.google.gson.JsonElement;
import com.google.gson.JsonSerializationContext;
import com.google.gson.JsonSerializer;
import java.lang.reflect.Type;
import org.junit.Test;

/**
 * Reproduction test for issue: GsonBuilder should reject registering adapters for
 * {@code Object} and {@code JsonElement} (or subclasses). The current unpatched version
 * allows these registrations, so this test fails. After the fix, the expected
 * {@link IllegalArgumentException} will be thrown and the test will pass.
 */
public class TestSelfRepro_2479 {

  @Test
  public void registerObjectAdapterThrows() {
    GsonBuilder builder = new GsonBuilder();
    assertThrows(
        IllegalArgumentException.class,
        () ->
            builder.registerTypeAdapter(
                Object.class,
                new JsonSerializer<Object>() {
                  @Override
                  public JsonElement serialize(
                      Object src, Type typeOfSrc, JsonSerializationContext context) {
                    return null;
                  }
                }));
  }

  @Test
  public void registerJsonElementAdapterThrows() {
    GsonBuilder builder = new GsonBuilder();
    assertThrows(
        IllegalArgumentException.class,
        () ->
            builder.registerTypeAdapter(
                JsonElement.class,
                new JsonSerializer<JsonElement>() {
                  @Override
                  public JsonElement serialize(
                      JsonElement src, Type typeOfSrc, JsonSerializationContext context) {
                    return null;
                  }
                }));
  }

  @Test
  public void registerJsonElementHierarchyAdapterThrows() {
    GsonBuilder builder = new GsonBuilder();
    assertThrows(
        IllegalArgumentException.class,
        () ->
            builder.registerTypeHierarchyAdapter(
                JsonElement.class,
                new JsonSerializer<JsonElement>() {
                  @Override
                  public JsonElement serialize(
                      JsonElement src, Type typeOfSrc, JsonSerializationContext context) {
                    return null;
                  }
                }));
  }
}
