package org.apache.druid.timeline;

import com.google.common.collect.Ordering;
import org.apache.druid.java.util.common.Intervals;
import org.apache.druid.timeline.partition.OvershadowableInteger;
import org.apache.druid.timeline.partition.PartitionChunk;
import org.apache.druid.timeline.partition.SingleElementPartitionChunk;
import org.joda.time.Interval;
import org.junit.Assert;
import org.junit.Test;

import java.util.List;

public class TestSelfRepro_14136
{
  @Test
  public void testZeroLengthIntervalMatchesNothing()
  {
    // Create a timeline with a single hour-long segment.
    VersionedIntervalTimeline<String, OvershadowableInteger> timeline =
        new VersionedIntervalTimeline<>(Ordering.natural());

    Interval hourInterval = Intervals.of("2016-06-27T00:00:00.000Z/2016-06-27T01:00:00.000Z");
    String version = "v1";
    PartitionChunk<OvershadowableInteger> chunk =
        new SingleElementPartitionChunk<>(new OvershadowableInteger(version, 0, 1));
    timeline.add(hourInterval, version, chunk);

    // Zero‑length interval exactly at the start of the hour interval.
    Interval zeroLength = Intervals.of("2016-06-27T00:00:11.080Z/2016-06-27T00:00:11.080Z");

    List<TimelineObjectHolder<String, OvershadowableInteger>> result = timeline.lookup(zeroLength);

    // The correct behavior is to return no objects.
    Assert.assertTrue("Lookup with zero‑length interval should return an empty list", result.isEmpty());
  }
}
