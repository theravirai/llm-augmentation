package org.apache.druid.query.groupby;

import com.google.common.collect.ImmutableList;
import org.apache.druid.query.QueryRunnerTestHelper;
import org.apache.druid.query.cache.CacheStrategy;
import org.apache.druid.query.aggregation.CountAggregatorFactory;
import org.apache.druid.query.aggregation.post.ArithmeticPostAggregator;
import org.apache.druid.query.aggregation.post.ConstantPostAggregator;
import org.apache.druid.query.aggregation.post.FieldAccessPostAggregator;
import org.apache.druid.query.dimension.DefaultDimensionSpec;
import org.apache.druid.query.result.ResultRow;
import org.apache.druid.testing.InitializedNullHandlingTest;
import org.junit.Assert;
import org.junit.Test;

import java.util.function.Function;

/**
 * Reproduces the bug where the whole‑query (result‑level) cache loses
 * post‑aggregator values when a GroupByQuery has more than one post‑aggregator.
 */
public class TestSelfRepro_15402 extends InitializedNullHandlingTest
{
  @Test
  public void testResultLevelCachePreservesMultiplePostAggregators()
  {
    // Build a GroupByQuery with two post‑aggregators (rows * 2 and rows * 3)
    GroupByQuery query = GroupByQuery.builder()
        .setDataSource(QueryRunnerTestHelper.DATA_SOURCE)
        .setQuerySegmentSpec(QueryRunnerTestHelper.FULL_ON_INTERVAL)
        .setDimensions(ImmutableList.of()) // no dimensions
        .setAggregatorSpecs(new CountAggregatorFactory("rows"))
        .setPostAggregatorSpecs(
            ImmutableList.of(
                new ArithmeticPostAggregator(
                    "a2",
                    "*",
                    ImmutableList.of(
                        new FieldAccessPostAggregator(null, "rows"),
                        new ConstantPostAggregator(null, 2.0)
                    )
                ),
                new ArithmeticPostAggregator(
                    "a3",
                    "*",
                    ImmutableList.of(
                        new FieldAccessPostAggregator(null, "rows"),
                        new ConstantPostAggregator(null, 3.0)
                    )
                )
            )
        )
        .setGranularity(QueryRunnerTestHelper.ALL_GRAN)
        .build();

    // Prepare a ResultRow that matches the query's signature
    ResultRow original = ResultRow.create(query.getResultRowSizeWithPostAggregators());

    // Timestamp (required)
    original.set(0, 0L);

    // Aggregator (rows count)
    int aggStart = query.getResultRowAggregatorStart();
    original.set(aggStart, 10L); // rows = 10

    // Post‑aggregators
    int postStart = query.getResultRowPostAggregatorStart();
    original.set(postStart, 20L);     // 10 * 2
    original.set(postStart + 1, 30L); // 10 * 3

    // Obtain the cache strategy for result‑level caching
    CacheStrategy<ResultRow, Object, GroupByQuery> strategy =
        new GroupByQueryQueryToolChest(null).getCacheStrategy(query);

    // Simulate caching the result row
    Function<ResultRow, Object> toCache = strategy.prepareForCache(true);
    Object cachedObject = toCache.apply(original);

    // Simulate reading the result row back from the cache
    Function<Object, ResultRow> fromCache = strategy.pullFromCache(true);
    ResultRow fromCacheRow = fromCache.apply(cachedObject);

    // Verify that both post‑aggregator values are present
    Assert.assertEquals("First post‑aggregator value should be preserved", 20L, fromCacheRow.get(postStart));
    Assert.assertEquals("Second post‑aggregator value should be preserved", 30L, fromCacheRow.get(postStart + 1));
  }
}
