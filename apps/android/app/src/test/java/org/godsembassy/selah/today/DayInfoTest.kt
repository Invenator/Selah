package org.godsembassy.selah.today

import org.junit.Assert.assertEquals
import org.junit.Test

class DayInfoTest {
    @Test
    fun greetingChangesAtNoonAndFive() {
        assertEquals(PartOfDay.Morning, partOfDay(0))
        assertEquals(PartOfDay.Morning, partOfDay(11))
        assertEquals(PartOfDay.Afternoon, partOfDay(12))
        assertEquals(PartOfDay.Afternoon, partOfDay(16))
        assertEquals(PartOfDay.Evening, partOfDay(17))
        assertEquals(PartOfDay.Evening, partOfDay(23))
    }

    @Test
    fun dateIsWrittenOut() {
        assertEquals("Friday, December 18", writtenDate("2026-12-18"))
    }
}
