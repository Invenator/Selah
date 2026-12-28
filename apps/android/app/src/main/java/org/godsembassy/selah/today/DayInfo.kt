package org.godsembassy.selah.today

import java.time.DayOfWeek
import java.time.LocalDate
import java.time.YearMonth
import java.time.format.DateTimeFormatter
import java.time.format.TextStyle as DateTextStyle
import java.util.Locale
import org.godsembassy.selah.BuildConfig

enum class PartOfDay { Morning, Afternoon, Evening }

// Morning until noon, afternoon until 5 PM, then evening.
fun partOfDay(hour: Int): PartOfDay = when {
    hour < 12 -> PartOfDay.Morning
    hour < 17 -> PartOfDay.Afternoon
    else -> PartOfDay.Evening
}

// The date to ask the core for, as YYYY-MM-DD. Debug builds use a fixed day for now.
// Remove the override once Greatness's Dec 18-to-present data PR is merged.
fun phoneToday(): String = BuildConfig.TODAY_OVERRIDE.ifEmpty { LocalDate.now().toString() }

private val longDate = DateTimeFormatter.ofPattern("EEEE, MMMM d", Locale.US)

// "2026-12-18" becomes "Friday, December 18".
fun writtenDate(isoDate: String): String = LocalDate.parse(isoDate).format(longDate)

private val fullDate = DateTimeFormatter.ofPattern("MMMM d, yyyy", Locale.US)

// "December 18, 2026", for the share picture, which may be seen long after the day.
fun writtenFullDate(isoDate: String): String = LocalDate.parse(isoDate).format(fullDate)

private val monthAndYear = DateTimeFormatter.ofPattern("MMMM yyyy", Locale.US)

// "December 2026"
fun writtenMonth(month: YearMonth): String = month.format(monthAndYear)

// "Fri" and "F"
fun DayOfWeek.short(): String = getDisplayName(DateTextStyle.SHORT, Locale.US)
fun DayOfWeek.letter(): String = getDisplayName(DateTextStyle.NARROW, Locale.US)
