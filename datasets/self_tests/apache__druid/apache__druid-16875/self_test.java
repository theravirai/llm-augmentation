package org.apache.druid.server.metrics;

import com.google.common.collect.ImmutableList;
import com.google.common.collect.ImmutableSet;
import com.google.inject.Guice;
import com.google.inject.Injector;
import com.google.inject.Module;
import org.apache.druid.guice.DruidBinders;
import org.apache.druid.initialization.ServerInjectorBuilder;
import org.junit.Assert;
import org.junit.Test;

/**
 * Reproduces the regression where {@link WorkerTaskCountStatsMonitor} fails to instantiate
 * in a middle‑manager/peon setup because {@code IndexerTaskCountStatsProvider} is not bound
 * when the node role set is empty.
 */
public class TestSelfRepro_16875
{
  @Test
  public void testWorkerTaskCountStatsMonitorFailsWhenNodeRolesEmpty()
  {
    // Base injector with no bindings.
    Injector baseInjector = Guice.createInjector();

    // Build a server injector with an empty set of node roles (simulating a Peon/MiddleManager
    // where the role set is not populated) and register the monitor class.
    Injector injector = ServerInjectorBuilder.makeServerInjector(
        baseInjector,
        ImmutableSet.of(), // empty node roles
        ImmutableList.<Module>of(
            new MetricsModule(),
            (Module) binder -> DruidBinders.metricMonitorBinder(binder)
                                         .addBinding()
                                         .to(WorkerTaskCountStatsMonitor.class)
        )
    );

    // Expect a CreationException because the monitor will try to obtain
    // IndexerTaskCountStatsProvider, which is not bound in this configuration.
    Assert.assertThrows(
        com.google.inject.CreationException.class,
        () -> injector.getInstance(WorkerTaskCountStatsMonitor.class)
    );
  }
}
