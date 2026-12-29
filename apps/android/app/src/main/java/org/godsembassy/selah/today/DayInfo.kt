package org.godsembassy.selah.today

import java.time.LocalDate
import java.time.format.DateTimeFormatter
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
// It is Dec 24, the newest devotional stored in the app. The iPhone's test builds use the same day.
fun phoneToday(): String = BuildConfig.TODAY_OVERRIDE.ifEmpty { LocalDate.now().toString() }

private val longDate = DateTimeFormatter.ofPattern("EEEE, MMMM d", Locale.US)

// "2026-12-18" becomes "Friday, December 18".
fun writtenDate(isoDate: String): String = LocalDate.parse(isoDate).format(longDate)
