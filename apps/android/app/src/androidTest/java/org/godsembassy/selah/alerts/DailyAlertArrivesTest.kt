package org.godsembassy.selah.alerts

import android.app.NotificationManager
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import java.time.ZoneId
import org.godsembassy.selah.SelahLibrary
import org.godsembassy.selah.settings.saveChange
import org.godsembassy.selah.today.phoneToday
import org.junit.After
import org.junit.Assert.assertEquals
import org.junit.Before
import org.junit.Test
import org.junit.runner.RunWith
import uniffi.selah_core.Settings
import uniffi.selah_core.alertTopic

// Hands the app the message Selah's server will send, and looks at what the phone shows.
// Messages are marked as demo ones, so the test never uses up the day's real alert.
@RunWith(AndroidJUnit4::class)
class DailyAlertArrivesTest {
    private val phone = InstrumentationRegistry.getInstrumentation()
    private val context = phone.targetContext
    private val library = SelahLibrary.get(context)
    private val notifications = context.getSystemService(NotificationManager::class.java)
    private lateinit var before: Settings

    @Before
    fun startWithNothingShowing() {
        before = library.settings()
        Alerts.permission?.let { phone.uiAutomation.grantRuntimePermission(context.packageName, it) }
        notifications.cancelAll()
    }

    @After
    fun putSettingsBack() {
        notifications.cancelAll()
        library.saveSettings(before)
    }

    // Android shows a notification a moment after it is asked to.
    private fun titlesAfter(dailyAlert: Boolean, date: String, zone: String = ZoneId.systemDefault().id): List<String?> {
        saveChange(library) { copy(dailyAlert = dailyAlert) }
        val message = mapOf("type" to "daily_devotional", "date" to date, "demo" to "1")
        DailyAlert.arrived(context, message, from = "/topics/" + alertTopic(zone))
        Thread.sleep(1000)
        return notifications.activeNotifications.map { it.notification.extras.getString("android.title") }
    }

    @Test
    fun showsTodaysAlert() {
        assertEquals(listOf("Today's devotional is ready"), titlesAfter(dailyAlert = true, date = phoneToday()))
    }

    @Test
    fun showsNothingWhenSwitchedOff() {
        assertEquals(emptyList<String>(), titlesAfter(dailyAlert = false, date = phoneToday()))
    }

    @Test
    fun showsNothingForAnotherDay() {
        assertEquals(emptyList<String>(), titlesAfter(dailyAlert = true, date = "2026-12-01"))
    }

    // After a flight, the last place's topic can still send for a while.
    @Test
    fun showsNothingFromAnotherTimeZone() {
        val titles = titlesAfter(dailyAlert = true, date = phoneToday(), zone = "Pacific/Chatham")
        assertEquals(emptyList<String>(), titles)
    }
}
