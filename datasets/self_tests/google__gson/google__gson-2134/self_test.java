package com.google.gson.internal.bind.util;

import org.junit.Test;
import org.junit.function.ThrowingRunnable;

import java.text.ParseException;
import java.text.ParsePosition;

import static org.junit.Assert.assertThrows;

public class TestSelfRepro_2134 {

    @Test
    public void testDateParseInvalidMonth() {
        final String dateStr = "2022-14-30";
        assertThrows(ParseException.class, new ThrowingRunnable() {
            @Override
            public void run() throws Throwable {
                ISO8601Utils.parse(dateStr, new ParsePosition(0));
            }
        });
    }

    @Test
    public void testDateParseInvalidDay() {
        final String dateStr = "2022-12-33";
        assertThrows(ParseException.class, new ThrowingRunnable() {
            @Override
            public void run() throws Throwable {
                ISO8601Utils.parse(dateStr, new ParsePosition(0));
            }
        });
    }
}
