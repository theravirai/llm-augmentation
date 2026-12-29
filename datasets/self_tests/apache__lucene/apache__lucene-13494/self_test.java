package org.apache.lucene.facet;

import java.io.IOException;
import org.apache.lucene.document.Document;
import org.apache.lucene.document.SortedSetDocValuesField;
import org.apache.lucene.index.DirectoryReader;
import org.apache.lucene.search.IndexSearcher;
import org.apache.lucene.search.MatchNoDocsQuery;
import org.apache.lucene.search.MultiCollectorManager;
import org.apache.lucene.search.TopScoreDocCollectorManager;
import org.apache.lucene.store.Directory;
import org.apache.lucene.tests.index.RandomIndexWriter;
import org.apache.lucene.util.BytesRef;
import org.apache.lucene.util.IOUtils;

/**
 * Regression test for the NPE that occurs when using {@link MultiCollectorManager} together with
 * {@link StringValueFacetCounts} on a query that matches no documents.
 */
public class TestSelfRepro_13494 extends FacetTestCase {

  public void testMultiCollectorNoDocs() throws IOException {
    // Create an index with a single document containing a SortedSetDocValues field.
    Directory dir = newDirectory();
    RandomIndexWriter writer = new RandomIndexWriter(random(), dir);
    Document doc = new Document();
    doc.add(new SortedSetDocValuesField("field", new BytesRef("foo")));
    writer.addDocument(doc);
    writer.close();

    // Searcher over the index.
    IndexSearcher searcher = newSearcher(DirectoryReader.open(dir));

    // Set up the two collector managers.
    TopScoreDocCollectorManager docCollector = new TopScoreDocCollectorManager(10, 10);
    FacetsCollectorManager facetCollector = new FacetsCollectorManager();

    // Merge them with MultiCollectorManager.
    MultiCollectorManager merged = new MultiCollectorManager(docCollector, facetCollector);

    // Execute a query that matches no documents.
    Object[] results = searcher.search(new MatchNoDocsQuery(), merged);
    // results[0] is TopDocs, results[1] is FacetsCollector.
    FacetsCollector facetsCollector = (FacetsCollector) results[1];

    // Build the facet counts.
    StringDocValuesReaderState state =
        new StringDocValuesReaderState(searcher.getIndexReader(), "field");
    StringValueFacetCounts counts = new StringValueFacetCounts(state, facetsCollector);

    // Verify that we get an empty facet result (no NPE should be thrown).
    FacetResult top = counts.getTopChildren(10, "field");
    assertEquals("When no docs match, childCount should be 0", 0, top.childCount);

    IOUtils.close(searcher.getIndexReader(), dir);
  }
}
