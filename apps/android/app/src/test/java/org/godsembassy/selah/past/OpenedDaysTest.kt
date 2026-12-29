package org.godsembassy.selah.past

import java.time.LocalDate
import java.time.YearMonth
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import uniffi.selah_core.Summary

class OpenedDaysTest {
    // Newest first, as the core returns them.
    private fun opened(today: String, vararg dates: String) =
        OpenedDays(LocalDate.parse(today), dates.map { Summary(it, "Title", "Joshua 1:1") })

    @Test
    fun groupsByMonthNewestFirstAcrossTheNewYear() {
        val months = opened("2027-01-02", "2027-01-02", "2027-01-01", "2026-12-31").byMonth()
        assertEquals(listOf(YearMonth.of(2027, 1), YearMonth.of(2026, 12)), months.map { it.month })
        assertEquals(listOf("2027-01-02", "2027-01-01"), months[0].devotionals.map { it.date })
    }

    @Test
    fun weekRunsSundayToSaturday() {
        assertEquals("2026-12-20", opened("2026-12-24").week().first().date.toString())
        assertEquals("2026-12-26", opened("2026-12-24").week().last().date.toString())
        assertEquals("2026-12-20", opened("2026-12-20").week().first().date.toString())
        assertEquals("2026-12-20", opened("2026-12-26").week().first().date.toString())
    }

    @Test
    fun onlyDaysWithAnOpenedDevotionalCanBePicked() {
        val week = opened("2026-12-24", "2026-12-24", "2026-12-22").week()
        assertEquals(listOf(22, 24), week.filter { it.canOpen }.map { it.date.dayOfMonth })
        assertEquals(24, week.single { it.isToday }.date.dayOfMonth)
    }

    @Test
    fun futureDaysLookLikeAnyDayWithoutADevotional() {
        val days = opened("2026-12-24", "2026-12-24").weeksOf(YearMonth.of(2026, 12)).flatten().filterNotNull()
        val (future, gap) = days.single { it.date.dayOfMonth == 25 } to days.single { it.date.dayOfMonth == 23 }
        assertFalse(future.canOpen)
        assertEquals(gap.copy(date = future.date), future)
    }

    @Test
    fun monthFillsWholeWeeksStartingOnSunday() {
        val december = opened("2026-12-24").weeksOf(YearMonth.of(2026, 12))
        assertTrue(december.all { it.size == 7 })
        assertEquals(listOf(null, null, 1, 2, 3, 4, 5), december.first().map { it?.date?.dayOfMonth })
        assertEquals(31, december.flatten().filterNotNull().size)
        // August 2027 starts on a Sunday, so there is no gap.
        assertEquals(1, opened("2027-08-02").weeksOf(YearMonth.of(2027, 8)).first().first()?.date?.dayOfMonth)
    }

    @Test
    fun calendarTurnsBackOnlyToTheFirstDevotional() {
        assertEquals(YearMonth.of(2026, 12), opened("2027-02-01", "2027-02-01", "2026-12-18").firstMonth)
        assertEquals(YearMonth.of(2027, 2), opened("2027-02-01").firstMonth)
    }
}
