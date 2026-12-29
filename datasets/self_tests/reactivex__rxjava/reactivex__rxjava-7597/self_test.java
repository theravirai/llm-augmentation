package io.reactivex.rxjava3.observable;

import static org.junit.Assert.*;

import java.util.concurrent.*;

import org.junit.Test;

import io.reactivex.rxjava3.core.*;
import io.reactivex.rxjava3.disposables.Disposable;
import io.reactivex.rxjava3.functions.Function;
import io.reactivex.rxjava3.observers.TestObserver;

/**
 * Reproduces issue: SwitchMapInnerObserver.queue.offer NullPointerException.
 */
public class TestSelfRepro_7597 {

    @Test
    public void reproduceSwitchMapInnerQueueNPE() throws Exception {
        // Outer source emits two items quickly.
        Observable<Integer> outer = Observable.just(1, 2);

        // Mapper creates an inner Observable that delays its onSubscribe/onNext
        // on a separate thread, allowing the first inner to be cancelled before
        // onSubscribe runs, which leaves its queue null.
        Function<Integer, ObservableSource<Integer>> mapper = v -> new Observable<Integer>() {
            @Override
            protected void subscribeActual(Observer<? super Integer> observer) {
                // Run the subscription logic asynchronously after a short delay.
                new Thread(() -> {
                    try {
                        // Delay enough for the outer to switch to the next inner.
                        Thread.sleep(10);
                    } catch (InterruptedException ignored) {
                    }
                    // Now signal onSubscribe, onNext and onComplete.
                    observer.onSubscribe(Disposable.empty());
                    observer.onNext(1);
                    observer.onComplete();
                }).start();
            }
        };

        // Apply switchMap and subscribe with a TestObserver.
        TestObserver<Integer> to = outer.switchMap(mapper).test();

        // Await termination (the inner completes after the delay).
        to.awaitDone(5, TimeUnit.SECONDS);

        // The race should cause a NullPointerException inside SwitchMapInnerObserver.
        // Verify that the error is indeed a NullPointerException.
        Throwable error = to.errors().isEmpty() ? null : to.errors().get(0);
        assertNotNull("Expected an error due to NPE, but none was received", error);
        assertTrue("Expected NullPointerException, but got: " + error,
                error instanceof NullPointerException);
    }
}
