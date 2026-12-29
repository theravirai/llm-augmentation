package org.apache.lucene.queries.intervals;

import org.apache.lucene.tests.util.LuceneTestCase;

/**
 * Regression test for LUCENE-??? (IntervalBuilder.NO_INTERVALS returns wrong docId when unpositioned).
 *
 * The iterator returned by {@link IntervalBuilder#NO_INTERVALS} should have {@code docID()}
 * equal to -1 before any {@code nextDoc()} call. The current buggy implementation returns
 * {@code NO_MORE_DOCS}, causing failures when such an empty interval source is used in a
 * conjunction.
 */
public class TestSelfRepro_11760 extends LuceneTestCase {

  public void testNoIntervalsDocIdUnpositioned() throws Exception {
    // Obtain the NO_INTERVALS source (package‑private static final field)
    IntervalsSource source = IntervalBuilder.NO_INTERVALS;

    // The iterator does not need a real LeafReaderContext; it is ignored for NO_INTERVALS.
    IntervalIterator iterator = source.intervals("anyField", null);

    // Before any positioning the docID must be -1 (unpositioned state).
    assertEquals("docID should be -1 before iteration", -1, iterator.docID());
  }
}
