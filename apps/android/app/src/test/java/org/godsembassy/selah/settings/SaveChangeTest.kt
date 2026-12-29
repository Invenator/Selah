package org.godsembassy.selah.settings

import java.lang.reflect.Proxy
import org.junit.Assert.assertEquals
import org.junit.Test
import uniffi.selah_core.Appearance
import uniffi.selah_core.DevotionalLibraryInterface
import uniffi.selah_core.Settings

class SaveChangeTest {
    private var saved = Settings(
        textSize = 2u, appearance = Appearance.SYSTEM, dailyAlert = false,
        reminder = true, reminderHour = 20u, reminderMinute = 15u, welcomed = true,
    )

    // Stands in for the Rust core, keeping the settings in memory.
    private val library = object : DevotionalLibraryInterface by unused() {
        override fun settings() = saved
        override fun saveSettings(settings: Settings) { saved = settings }
    }

    @Test
    fun changingOneSettingKeepsTheOthers() {
        val before = saved
        saveChange(library) { copy(textSize = 4u) }
        assertEquals(before.copy(textSize = 4u), saved)
        saveChange(library) { copy(appearance = Appearance.DARK) }
        assertEquals(before.copy(textSize = 4u, appearance = Appearance.DARK), saved)
    }

    private fun unused() = Proxy.newProxyInstance(
        javaClass.classLoader, arrayOf(DevotionalLibraryInterface::class.java),
    ) { _, method, _ -> error("${method.name} is unused") } as DevotionalLibraryInterface
}
