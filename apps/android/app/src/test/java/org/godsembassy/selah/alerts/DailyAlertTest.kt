package org.godsembassy.selah.alerts

import java.lang.reflect.Proxy
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import uniffi.selah_core.Appearance
import uniffi.selah_core.DevotionalLibraryInterface
import uniffi.selah_core.Settings

class DailyAlertTest {
    private var asked: List<Any>? = null

    // Stands in for the Rust core, which has its own tests for the switch, the date and once a day.
    private val library = object : DevotionalLibraryInterface by unused() {
        override fun acceptAlert(date: String, today: String, demo: Boolean): Boolean {
            asked = listOf(date, today, demo)
            return true
        }
    }

    private fun show(vararg message: Pair<String, String>) = shouldShow(mapOf(*message), "2026-12-29", library)

    @Test
    fun asksTheCoreAboutTheMessagesDate() {
        assertTrue(show("type" to "daily_devotional", "date" to "2026-12-29", "demo" to "0"))
        assertEquals(listOf("2026-12-29", "2026-12-29", false), asked)
        assertTrue(show("type" to "daily_devotional", "date" to "2026-12-28", "demo" to "1"))
        assertEquals(listOf("2026-12-28", "2026-12-29", true), asked)
    }

    @Test
    fun ignoresOtherMessages() {
        assertFalse(show("type" to "something_new", "date" to "2026-12-29"))
        assertFalse(show("type" to "daily_devotional"))
        assertFalse(show())
        assertEquals(null, asked)
    }

    @Test
    fun firstPermissionStartsWithBothAlertsOff() {
        val settings = Settings(
            textSize = 4u, appearance = Appearance.DARK, dailyAlert = true,
            reminder = true, reminderHour = 20u, reminderMinute = 15u, welcomed = true,
        )
        assertEquals(settings.copy(dailyAlert = false, reminder = false), settings.onlyAsked())
    }

    private fun unused() = Proxy.newProxyInstance(
        javaClass.classLoader, arrayOf(DevotionalLibraryInterface::class.java),
    ) { _, method, _ -> error("${method.name} is unused") } as DevotionalLibraryInterface
}
