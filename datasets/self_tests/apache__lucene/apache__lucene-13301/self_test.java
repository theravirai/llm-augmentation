package org.apache.lucene.geo;

import org.apache.lucene.tests.util.LuceneTestCase;

/**
 * Reproduces the bug where XYPoint.equals treats -0.0f as equal to 0.0f,
 * but XYPoint.hashCode produces different values for those points when another
 * coordinate is non‑zero, violating the equals/hashCode contract.
 */
public class TestSelfRepro_13301 extends LuceneTestCase {

  public void testMinusZeroEqualsAndHashCode() {
    // Use a non‑zero second coordinate to avoid overflow cancellation in hashCode.
    XYPoint pMinusZero = new XYPoint(-0.0f, 1.0f);
    XYPoint pZero = new XYPoint(0.0f, 1.0f);

    // Equality should hold (current implementation does this)
    assertEquals(pMinusZero, pZero);

    // Hash codes must also be equal for a correct equals/hashCode contract.
    // On the unpatched code they differ, causing this assertion to fail.
    assertEquals(pMinusZero.hashCode(), pZero.hashCode());
  }
}
