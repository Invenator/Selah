package org.godsembassy.selah.settings

import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import uniffi.selah_core.Appearance
import uniffi.selah_core.Settings

class WelcomeTest {
    private val new = Settings(
        textSize = 2u, appearance = Appearance.SYSTEM, dailyAlert = true,
        reminder = false, reminderHour = 6u, reminderMinute = 30u, welcomed = false,
    )

    @Test
    fun showsUntilItHasBeenSeen() {
        assertTrue(SettingsUiState(new, loaded = true).welcoming)
        assertFalse(SettingsUiState(new.copy(welcomed = true), loaded = true).welcoming)
    }

    // Saving can fail, for example when the phone is full. The welcome must not come back.
    @Test
    fun staysAwayWhenSavingFails() =
        assertFalse(SettingsUiState(new, loaded = true, welcomeEnded = true).welcoming)

    @Test
    fun neverBlocksReadingWhenTheSettingsCannotBeRead() =
        assertFalse(SettingsUiState(settings = null, loaded = true).welcoming)
}
