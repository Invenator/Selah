package org.godsembassy.selah.alerts

import java.time.LocalTime
import java.time.ZonedDateTime
import org.godsembassy.selah.settings.writtenTime
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class ReminderTest {
    private fun next(now: String, time: String) =
        nextTime(ZonedDateTime.parse(now), LocalTime.parse(time)).toLocalDateTime().toString()

    @Test
    fun comesLaterTodayOrTomorrow() {
        assertEquals("2026-12-31T20:00", next("2026-12-31T19:59-05:00[America/Toronto]", "20:00"))
        // At the time itself this one has just come, so the next is tomorrow's.
        assertEquals("2027-01-01T20:00", next("2026-12-31T20:00-05:00[America/Toronto]", "20:00"))
        assertEquals("2027-01-01T06:30", next("2026-12-31T20:00-05:00[America/Toronto]", "06:30"))
    }

    @Test
    fun keepsItsClockTimeWhenTheClocksChange() {
        assertEquals("2027-03-14T06:30", next("2027-03-13T06:30-05:00[America/Toronto]", "06:30"))
        assertEquals("2027-11-07T06:30", next("2027-11-06T06:30-04:00[America/Toronto]", "06:30"))
        // 2:30 doesn't exist on the day the clocks go forward.
        assertEquals("2027-03-14T03:30", next("2027-03-13T02:30-05:00[America/Toronto]", "02:30"))
    }

    @Test
    fun comesOnceWhenAnHourRepeats() {
        // 1:30 comes twice on this day. After the first, the next is tomorrow's.
        assertEquals("2027-11-08T01:30", next("2027-11-07T01:30-04:00[America/Toronto]", "01:30"))
        assertEquals("2027-11-08T01:30", next("2027-11-07T01:10-05:00[America/Toronto]", "01:30"))
    }

    private fun missed(due: String, now: String) =
        missed(ZonedDateTime.parse(due).toInstant().toEpochMilli(), ZonedDateTime.parse(now), LocalTime.of(20, 0))

    @Test
    fun aReminderHeldBackStillCounts() {
        val due = "2026-12-31T20:00-05:00[America/Toronto]"
        assertTrue(missed(due, "2026-12-31T20:10-05:00[America/Toronto]"))
        assertFalse(missed(due, "2026-12-31T19:59-05:00[America/Toronto]"))
        assertFalse(missed(due, "2026-12-31T22:30-05:00[America/Toronto]"))
        // An hour after 8 PM in Toronto it is only 6 PM in Vancouver, so it comes there at 8 PM.
        assertFalse(missed(due, "2026-12-31T18:00-08:00[America/Vancouver]"))
        assertFalse(missed(ZonedDateTime.parse(due), Long.MAX_VALUE))
    }

    private fun missed(now: ZonedDateTime, due: Long) = missed(due, now, LocalTime.of(20, 0))

    @Test
    fun timeFollowsThePhonesClockStyle() {
        assertEquals("6:30 AM", writtenTime(LocalTime.of(6, 30), is24Hour = false))
        assertEquals("12:05 PM", writtenTime(LocalTime.of(12, 5), is24Hour = false))
        assertEquals("20:00", writtenTime(LocalTime.of(20, 0), is24Hour = true))
    }
}
