package org.godsembassy.selah.ui.theme

import androidx.compose.ui.unit.sp
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import uniffi.selah_core.Appearance

class ReadingSettingsTest {
    @Test
    fun lightAndDarkWinOverThePhone() {
        assertFalse(useDarkTheme(Appearance.LIGHT, phoneIsDark = true))
        assertTrue(useDarkTheme(Appearance.DARK, phoneIsDark = false))
    }

    @Test
    fun systemFollowsThePhone() {
        for (appearance in listOf(Appearance.SYSTEM, null)) {
            assertTrue(useDarkTheme(appearance, phoneIsDark = true))
            assertFalse(useDarkTheme(appearance, phoneIsDark = false))
        }
    }

    @Test
    fun readingTextGrowsTogether() {
        assertEquals(listOf(14.sp, 15.sp, 16.sp, 19.sp, 22.sp), (0..4).map { readingStyles(it).body.fontSize })
        assertEquals(17.sp, readingStyles(2).keyVerse.fontSize)
        assertEquals(23.sp, readingStyles(4).keyVerse.fontSize)
        assertEquals(readingStyles(4), readingStyles(9)) // an unknown size can't crash the page
    }
}
