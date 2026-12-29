package org.apache.lucene.queryparser.classic;

import java.util.Map;
import org.apache.lucene.analysis.Analyzer;
import org.apache.lucene.analysis.standard.StandardAnalyzer;
import org.apache.lucene.search.Query;
import org.apache.lucene.tests.util.LuceneTestCase;
import org.junit.Test;

/**
 * Reproduction test for the missing slop when a boost map is passed to
 * {@link MultiFieldQueryParser}. The parser should produce a query that
 * includes the slop (e.g., ~1) in its string representation.
 */
public class TestSelfRepro_12196 extends LuceneTestCase {

  @Test
  public void testPhraseSlopWithBoosts() throws Exception {
    String[] fields = new String[] { "field1" };
    Analyzer analyzer = new StandardAnalyzer();
    Map<String, Float> boosts = Map.of("field1", 1.5f);

    MultiFieldQueryParser parser = new MultiFieldQueryParser(fields, analyzer, boosts);
    Query query = parser.parse("\"hello world\"~1");

    // The expected string must contain the slop "~1" and the boost "^1.5".
    // On the buggy version the slop is omitted, resulting in "field1:\"hello world\"^1.5".
    String queryString = query.toString();
    assertTrue("Query should contain slop ~1: " + queryString, queryString.contains("~1"));
    assertTrue("Query should contain boost ^1.5: " + queryString, queryString.contains("^1.5"));
  }
}
