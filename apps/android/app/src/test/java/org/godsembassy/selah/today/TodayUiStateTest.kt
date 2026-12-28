package org.godsembassy.selah.today

import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test
import uniffi.selah_core.AlertTime
import uniffi.selah_core.Appearance
import uniffi.selah_core.Devotional
import uniffi.selah_core.DevotionalLibraryInterface
import uniffi.selah_core.KeyVerse
import uniffi.selah_core.Settings
import uniffi.selah_core.Summary

class TodayUiStateTest {
    private val settings = Settings(
        textSize = 2u, appearance = Appearance.SYSTEM, dailyAlert = true,
        reminder = false, reminderHour = 6u, reminderMinute = 30u, welcomed = false,
    )

    private fun devotional(date: String) = Devotional(
        date, "Title", "Series", "Author", KeyVerse("Joshua 1:1", "NKJV", "Text"),
        emptyList(), "Blessing", emptyList(), emptyList(),
    )

    // Stands in for the Rust core, holding devotionals for the given dates.
    private inner class FakeLibrary(vararg val dates: String) : DevotionalLibraryInterface {
        override fun settings() = settings
        override fun today(today: String) = devotional(today, today)
        override fun devotional(date: String, today: String) =
            if (date in dates && date <= today) devotional(date) else null
        override fun acceptAlert(date: String, today: String, demo: Boolean) = error("unused")
        override fun nextAlerts(today: String, hour: UByte, minute: UByte, limit: UInt): List<AlertTime> = error("unused")
        override fun past(today: String): List<Summary> = error("unused")
        override fun saveSettings(settings: Settings) = error("unused")
        override fun shareText(date: String, today: String): String? = error("unused")
        override fun sync(apiUrl: String): UInt = error("unused")
    }

    private fun load(today: String, vararg saved: String) =
        loadToday(FakeLibrary(*saved), today, PartOfDay.Morning)

    @Test
    fun showsTodaysDevotional() {
        val state = load("2026-12-22", "2026-12-21", "2026-12-22") as TodayUiState.Ready
        assertEquals("2026-12-22", state.devotional.date)
    }

    @Test
    fun offersYesterdayOnlyWhenSaved() {
        assertEquals("2026-12-24", (load("2026-12-25", "2026-12-24") as TodayUiState.Empty).yesterday?.date)
        assertNull((load("2026-12-27", "2026-12-24") as TodayUiState.Empty).yesterday)
    }

    @Test
    fun yesterdayWorksAcrossTheNewYear() {
        assertEquals("2026-12-31", (load("2027-01-01", "2026-12-31") as TodayUiState.Empty).yesterday?.date)
    }

    @Test
    fun keepsPlaceUntilTheDayChanges() {
        val reading = (load("2026-12-25", "2026-12-24") as TodayUiState.Empty).copy(readingYesterday = true)
        val sameDay = load("2026-12-25", "2026-12-24").keepingPlaceFrom(reading)
        assertTrue((sameDay as TodayUiState.Empty).readingYesterday)
        val nextDay = load("2026-12-26", "2026-12-26").keepingPlaceFrom(reading)
        assertTrue(nextDay is TodayUiState.Ready)
    }
}
