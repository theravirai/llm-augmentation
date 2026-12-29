package com.google.gson;

import static com.google.common.truth.Truth.assertThat;

import java.math.BigInteger;
import org.junit.Test;

/**
 * Reproduction test for JsonPrimitive#equals handling of BigInteger values.
 * The bug causes two different BigIntegers with the same 64‑bit long value
 * to be considered equal. This test asserts that they are not equal.
 */
public class TestSelfRepro_2311 {

  @Test
  public void testBigIntegerEqualsDoesNotTruncate() {
    JsonPrimitive p1 = new JsonPrimitive(new BigInteger("23648748948963264236478263434"));
    JsonPrimitive p2 = new JsonPrimitive(new BigInteger("808933803388026932016705674"));
    // The two numbers are different, but their longValue() is the same.
    // The correct behavior is that they are NOT equal.
    assertThat(p1).isNotEqualTo(p2);
  }
}
