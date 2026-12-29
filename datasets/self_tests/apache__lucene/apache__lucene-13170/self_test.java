package org.apache.lucene.analysis.opennlp;

import java.text.BreakIterator;
import org.apache.lucene.analysis.opennlp.tools.NLPSentenceDetectorOp;
import org.apache.lucene.analysis.util.CharArrayIterator;
import org.apache.lucene.tests.util.LuceneTestCase;
import opennlp.tools.util.Span;

/**
 * Reproduces the ArrayIndexOutOfBoundsException in OpenNLPSentenceBreakIterator.preceding()
 * when the iterator is built over exactly two sentences.
 */
public class TestSelfRepro_13170 extends LuceneTestCase {

  /** NLPSentenceDetectorOp that always returns two fixed sentence spans. */
  private static class TwoSentenceDetector extends NLPSentenceDetectorOp {
    public TwoSentenceDetector() {
      super(); // use the no‑arg constructor (sentenceSplitter == null)
    }

    @Override
    public Span[] splitSentences(String line) {
      // Return two spans: "Hello." (0‑6) and "World." (7‑line.length())
      return new Span[] { new Span(0, 6), new Span(7, line.length()) };
    }
  }

  public void testPrecedingReturnsStartOfFirstSentence() {
    NLPSentenceDetectorOp detector = new TwoSentenceDetector();
    BreakIterator bi = new OpenNLPSentenceBreakIterator(detector);

    String text = "Hello. World.";
    CharArrayIterator it = CharArrayIterator.newSentenceInstance();
    it.setText(text.toCharArray(), 0, text.length());

    // Initialise the iterator – this populates sentenceStarts with two entries.
    bi.setText(it);

    // Position at the start of the second sentence (index 7). The buggy code throws
    // ArrayIndexOutOfBoundsException here; the correct behavior is to return the
    // start offset of the preceding sentence (0).
    int preceding = bi.preceding(7);
    assertEquals(0, preceding);
  }
}
