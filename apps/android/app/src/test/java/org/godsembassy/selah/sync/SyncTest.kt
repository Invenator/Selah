package org.godsembassy.selah.sync

import org.godsembassy.selah.today.PartOfDay
import org.godsembassy.selah.today.TodayUiState
import org.godsembassy.selah.today.during
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import uniffi.selah_core.Devotional
import uniffi.selah_core.KeyVerse

class SyncTest {
    private val minute = 60 * 1000L

    @Test
    fun asksAgainOnlyAfter15Minutes() {
        assertTrue(isDue(lastWorked = null, now = 0))
        assertFalse(isDue(lastWorked = 5 * minute, now = 19 * minute))
        assertTrue(isDue(lastWorked = 5 * minute, now = 20 * minute))
    }

    @Test
    fun aSyncNeverShowsWhenThereIsSomethingToRead() {
        val verse = KeyVerse("Joshua 1:1", "NKJV", "Text")
        val ready = TodayUiState.Ready(
            Devotional("2026-12-24", "Title", "Series", "Author", verse, emptyList(), "", emptyList(), emptyList()),
            PartOfDay.Morning,
        )
        SyncStatus.entries.forEach { assertEquals(ready, ready.during(it)) }
    }

    @Test
    fun anEmptyDayWaitsForTheFirstCheck() {
        val empty = TodayUiState.Empty("2026-12-25", yesterday = "2026-12-24", PartOfDay.Evening)
        assertEquals(TodayUiState.Loading, empty.during(SyncStatus.Checking))
        assertEquals(empty, empty.during(SyncStatus.Done))
        assertEquals(TodayUiState.Error("2026-12-25", PartOfDay.Evening), empty.during(SyncStatus.Failed))
    }
}
