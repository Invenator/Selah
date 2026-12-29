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
    fun choosingTheSameTabClosesItsReader() {
        assertNull(past.read("2026-12-22").choose(Tab.Past).reading)
    }
}
