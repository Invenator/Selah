package org.godsembassy.selah.today

import java.time.DayOfWeek
import java.time.LocalDate
import java.time.YearMonth
import java.time.format.DateTimeFormatter
import java.time.format.TextStyle as DateTextStyle
import java.util.Locale

enum class PartOfDay { Morning, Afternoon, Evening }

// Morning until noon, afternoon until 5 PM, then evening.
fun partOfDay(hour: Int): PartOfDay = when {
    hour < 12 -> PartOfDay.Morning
    hour < 17 -> PartOfDay.Afternoon
    else -> PartOfDay.Evening
}

// The date to ask the core for, as YYYY-MM-DD: the phone's own date.
fun phoneToday(): String = LocalDate.now().toString()

private val longDate = DateTimeFormatter.ofPattern("EEEE, MMMM d", Locale.US)

// "2026-12-18" becomes "Friday, December 18".
fun writtenDate(isoDate: String): String = LocalDate.parse(isoDate).format(longDate)

private val monthAndYear = DateTimeFormatter.ofPattern("MMMM yyyy", Locale.US)

// "December 2026"
fun writtenMonth(month: YearMonth): String = month.format(monthAndYear)

// "Fri" and "F"
fun DayOfWeek.short(): String = getDisplayName(DateTextStyle.SHORT, Locale.US)
fun DayOfWeek.letter(): String = getDisplayName(DateTextStyle.NARROW, Locale.US)
