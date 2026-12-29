package org.apache.druid.query;

import com.google.common.collect.ImmutableList;
import org.apache.druid.query.aggregation.post.ArithmeticPostAggregator;
import org.apache.druid.query.aggregation.post.ConstantPostAggregator;
import org.apache.druid.query.aggregation.post.PostAggregator;
import org.junit.Assert;
import org.junit.Test;

import java.util.HashMap;
import java.util.Map;

/**
 * Regression test for the missing {@code pow} function in {@link ArithmeticPostAggregator}.
 * The test constructs a {@code pow} post aggregator with constant operands 2 and 3,
 * expects the result to be {@code 8.0}. On the unpatched base commit the constructor
 * throws an {@code IAE} because the function is unknown, causing the test to fail.
 * After the bug is fixed (adding support for {@code pow}), the test will pass.
 */
public class TestSelfRepro_13704
{
  @Test
  public void testPowFunctionSupported()
  {
    // Arrange: two constant post aggregators representing base and exponent.
    PostAggregator base = new ConstantPostAggregator("c1", 2);
    PostAggregator exponent = new ConstantPostAggregator("c2", 3);

    // Attempt to create the pow aggregator. If the function is not supported,
    // an exception will be thrown and the test will fail with an assertion.
    ArithmeticPostAggregator powAgg;
    try {
      powAgg = new ArithmeticPostAggregator(
          "powResult",
          "pow",
          ImmutableList.of(base, exponent)
      );
    } catch (Exception e) {
      Assert.fail("Construction of ArithmeticPostAggregator with fn 'pow' threw exception: " + e);
      return; // Unreachable, but satisfies compiler.
    }

    // Act: compute the result. The constant aggregators ignore the input map.
    Map<String, Object> emptyValues = new HashMap<>();
    Object result = powAgg.compute(emptyValues);

    // Assert: result should be a Number equal to 8.0 (2^3).
    Assert.assertTrue("Result should be a Number", result instanceof Number);
    double value = ((Number) result).doubleValue();
    Assert.assertEquals("pow(2,3) should be 8.0", 8.0, value, 1e-9);
  }
}
