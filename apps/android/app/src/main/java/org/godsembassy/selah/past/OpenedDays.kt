package org.godsembassy.selah.past

import java.time.DayOfWeek
import java.time.LocalDate
import java.time.YearMonth
import java.time.temporal.TemporalAdjusters
import uniffi.selah_core.Summary

// Works out what the Past list, week strip and calendar show. They only ever see the
// devotionals the core says have opened, so none of them can hint at a later one.

// The opened devotionals, newest first, and the phone's date they were read on.
data class OpenedDays(val today: LocalDate, val devotionals: List<Summary> = emptyList()) {
    private val dates = devotionals.mapTo(HashSet()) { it.date }

    fun day(date: LocalDate) = CalendarDay(date, isToday = date == today, canOpen = date.toString() in dates)

    // The first month worth turning back to in the calendar.
    val firstMonth: YearMonth
        get() = devotionals.lastOrNull()?.let { YearMonth.from(LocalDate.parse(it.date)) }
            ?.coerceAtMost(YearMonth.from(today)) ?: YearMonth.from(today)
}

// canOpen is false for a future day and for a past day with no devotional alike.
data class CalendarDay(val date: LocalDate, val isToday: Boolean, val canOpen: Boolean)

data class PastMonth(val month: YearMonth, val devotionals: List<Summary>)

// Keeps the core's order, newest first.
fun OpenedDays.byMonth(): List<PastMonth> =
    devotionals.groupBy { YearMonth.from(LocalDate.parse(it.date)) }.map { PastMonth(it.key, it.value) }

// This week, Sunday to Saturday.
fun OpenedDays.week(): List<CalendarDay> {
    val sunday = today.with(TemporalAdjusters.previousOrSame(DayOfWeek.SUNDAY))
    return List(DAYS_IN_WEEK) { day(sunday.plusDays(it.toLong())) }
}

// The month in rows of seven, starting on Sunday. Null fills the gaps before and after.
fun OpenedDays.weeksOf(month: YearMonth): List<List<CalendarDay?>> {
    val gap = month.atDay(1).dayOfWeek.value % DAYS_IN_WEEK
    val days = List(gap) { null } + List(month.lengthOfMonth()) { day(month.atDay(it + 1)) }
    return days.chunked(DAYS_IN_WEEK) { week -> List(DAYS_IN_WEEK) { week.getOrNull(it) } }
}

private const val DAYS_IN_WEEK = 7
