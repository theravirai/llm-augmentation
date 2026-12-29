package org.apache.lucene.search;

import org.apache.lucene.document.Document;
import org.apache.lucene.document.LatLonDocValuesField;
import org.apache.lucene.geo.GeoEncodingUtils;
import org.apache.lucene.geo.Polygon;
import org.apache.lucene.index.IndexReader;
import org.apache.lucene.index.RandomIndexWriter;
import org.apache.lucene.search.Query;
import org.apache.lucene.store.Directory;
import org.apache.lucene.tests.geo.BaseGeoPointTestCase;

/**
 * Regression test for the issue where narrow polygons close to latitude 90° do not match any
 * points when using {@link LatLonDocValuesField} queries.
 *
 * The test mirrors the minimal reproducer from the issue report.
 */
public class TestSelfRepro_13704 extends TestLatLonDocValuesQueries {

  public void testNarrowPolygonCloseToNorthPole() throws Exception {
    // Create a new in‑memory directory and writer.
    Directory dir = newDirectory();
    RandomIndexWriter writer = new RandomIndexWriter(random(), dir);

    // Index a single point at the maximum encodable latitude/longitude.
    Document doc = new Document();
    double lat = GeoEncodingUtils.decodeLatitude(Integer.MAX_VALUE - 2);
    double lon = GeoEncodingUtils.decodeLongitude(Integer.MAX_VALUE - 2);
    addPointToDoc(FIELD_NAME, doc, lat, lon);
    writer.addDocument(doc);
    writer.flush();

    // Build a very narrow polygon that should contain the point.
    double minLat = GeoEncodingUtils.decodeLatitude(Integer.MAX_VALUE - 3);
    double maxLat = GeoEncodingUtils.decodeLatitude(Integer.MAX_VALUE);
    double minLon = GeoEncodingUtils.decodeLongitude(Integer.MAX_VALUE - 3);
    double maxLon = GeoEncodingUtils.decodeLongitude(Integer.MAX_VALUE);

    Polygon polygon = new Polygon(
        new double[] {minLat, minLat, maxLat, maxLat, minLat},
        new double[] {minLon, maxLon, maxLon, minLon, minLon});

    // Create the query using the slow polygon query (doc values implementation).
    Query query = newPolygonQuery(FIELD_NAME, polygon);

    // Search and verify that the point is matched.
    IndexReader reader = writer.getReader();
    IndexSearcher searcher = newSearcher(reader);
    assertEquals(
        "Narrow polygon near the north pole should match the indexed point",
        1,
        searcher.count(query));

    // Clean up.
    reader.close();
    writer.close();
    dir.close();
  }
}
