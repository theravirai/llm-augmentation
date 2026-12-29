package org.apache.druid.discovery;

import com.google.common.collect.ImmutableList;
import com.google.common.collect.ImmutableMap;
import com.google.common.util.concurrent.Futures;
import org.apache.druid.java.util.common.ISE;
import org.apache.druid.java.util.http.client.HttpClient;
import org.apache.druid.java.util.http.client.Request;
import org.apache.druid.java.util.http.client.response.HttpResponseHandler;
import org.apache.druid.java.util.http.client.response.StringFullResponseHolder;
import org.apache.druid.server.DruidNode;
import org.easymock.EasyMock;
import org.jboss.netty.buffer.ChannelBuffers;
import org.jboss.netty.handler.codec.http.*;
import org.junit.Assert;
import org.junit.Rule;
import org.junit.Test;
import org.junit.rules.ExpectedException;

/**
 * Reproduces the bug where DruidLeaderClient does not refresh its cached leader after a non‑200 response.
 */
public class TestSelfRepro_14092
{
  @Rule
  public ExpectedException expectedException = ExpectedException.none();

  @Test
  public void testCacheRefreshOnNon200Response() throws Exception
  {
    // ----- Mock discovery returning two different leaders -----
    DruidNode oldNode = new DruidNode("old", "localhost", false, 1234, null, true, false);
    DruidNode newNode = new DruidNode("new", "localhost", false, 5678, null, true, false);

    DiscoveryDruidNode oldDiscovery = new DiscoveryDruidNode(oldNode, NodeRole.PEON, ImmutableMap.of());
    DiscoveryDruidNode newDiscovery = new DiscoveryDruidNode(newNode, NodeRole.PEON, ImmutableMap.of());

    DruidNodeDiscovery druidNodeDiscovery = EasyMock.createMock(DruidNodeDiscovery.class);
    EasyMock.expect(druidNodeDiscovery.getAllNodes())
            .andReturn(ImmutableList.of(oldDiscovery))   // first call -> old leader
            .andReturn(ImmutableList.of(newDiscovery)); // second call -> new leader

    DruidNodeDiscoveryProvider discoveryProvider = EasyMock.createMock(DruidNodeDiscoveryProvider.class);
    EasyMock.expect(discoveryProvider.getForNodeRole(NodeRole.PEON))
            .andReturn(druidNodeDiscovery).anyTimes();

    // ----- Mock HttpClient to return 503 then 200 -----
    HttpClient httpClient = EasyMock.createMock(HttpClient.class);

    // 503 response for the first request
    HttpResponse resp503 = new DefaultHttpResponse(HttpVersion.HTTP_1_1, HttpResponseStatus.SERVICE_UNAVAILABLE);
    resp503.setContent(ChannelBuffers.EMPTY_BUFFER);
    StringFullResponseHolder holder503 = new StringFullResponseHolder(resp503, StandardCharsets.UTF_8);

    // 200 response with new leader URL for the second request
    HttpResponse resp200 = new DefaultHttpResponse(HttpVersion.HTTP_1_1, HttpResponseStatus.OK);
    resp200.setContent(ChannelBuffers.copiedBuffer("http://localhost:5678/", StandardCharsets.UTF_8));
    StringFullResponseHolder holder200 = new StringFullResponseHolder(resp200, StandardCharsets.UTF_8);

    // Expect two calls to go(): first returns 503, second returns 200
    EasyMock.expect(httpClient.go(
            EasyMock.anyObject(Request.class),
            EasyMock.anyObject(HttpResponseHandler.class)))
            .andReturn(Futures.immediateFuture(holder503))
            .andReturn(Futures.immediateFuture(holder200));

    EasyMock.replay(druidNodeDiscovery, discoveryProvider, httpClient);

    // ----- DruidLeaderClient under test -----
    DruidLeaderClient client = new DruidLeaderClient(
        httpClient,
        discoveryProvider,
        NodeRole.PEON,
        "/leader"
    );
    client.start();

    // First call should fail with ISE because status != 200
    try {
      client.findCurrentLeader();
      Assert.fail("Expected ISE due to non‑200 response");
    }
    catch (ISE e) {
      // expected
    }

    // Second call should succeed and return the new leader URL
    String leader = client.findCurrentLeader();
    Assert.assertEquals("http://localhost:5678/", leader);
  }
}
