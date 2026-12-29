package org.godsembassy.selah

import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Test

class PlaceTest {
    private val past = Place(Tab.Past)

    @Test
    fun backClosesTheReaderThenReturnsToTodayThenLeaves() {
        val list = past.read("2026-12-22").back()
        assertEquals(past, list)
        assertEquals(Place(), list?.back())
        assertNull(Place().back())
    }

    @Test
    fun eachTabKeepsItsOwnReader() {
        val today = past.read("2026-12-22").choose(Tab.Today)
        assertNull(today.reading)
        assertEquals("2026-12-22", today.choose(Tab.Past).reading)
    }

    @Test
    fun settingsHasNoReaderAndGoesBackToToday() {
        val settings = past.read("2026-12-22").choose(Tab.Settings)
        assertNull(settings.reading)
        assertEquals(Tab.Today, settings.back()?.tab)
        assertEquals("2026-12-22", settings.choose(Tab.Past).reading)
    }

    @Test
    fun choosingTheSameTabClosesItsReader() {
        assertNull(past.read("2026-12-22").choose(Tab.Past).reading)
    }

    @Test
    fun anAlertShowsTodayAndKeepsThePastDay() {
        val place = Place(Tab.Past, todayReading = "2026-12-20", pastReading = "2026-12-18")
        assertEquals(Place(Tab.Today, todayReading = null, pastReading = "2026-12-18"), place.openToday())
    }
}
