package org.godsembassy.selah.alerts

import android.content.Context
import android.util.Log
import androidx.core.content.edit
import com.google.firebase.FirebaseApp
import com.google.firebase.messaging.FirebaseMessaging
import com.google.firebase.messaging.FirebaseMessagingService
import com.google.firebase.messaging.RemoteMessage
import java.time.ZoneId
import org.godsembassy.selah.SelahLibrary
import org.godsembassy.selah.today.phoneToday
import uniffi.selah_core.CoreException
import uniffi.selah_core.DevotionalLibraryInterface
import uniffi.selah_core.Settings
import uniffi.selah_core.alertTopic

// The 5:30 AM alert. Selah's server sends it through Firebase to a topic, a kind of mailing list,
// and there is one topic for each time zone. The phone only joins or leaves.
object DailyAlert {
    // Safe to call often: it only talks to Firebase when the topic should change. Offline is fine
    // too, because Firebase keeps trying.
    @Synchronized
    fun update(context: Context, settings: Settings) {
        // A build without Firebase's settings file has nothing to join.
        if (FirebaseApp.getApps(context).isEmpty()) return
        val saved = saved(context)
        val joined = saved.getString(TOPIC, null)
        // Leaving when alerts can't show matters: Firebase slows messages that show nothing.
        val wanted = alertTopic(ZoneId.systemDefault().id)
            .takeIf { settings.dailyAlert && Alerts.allowed(context, AlertKind.Daily) }
        if (joined == wanted) return
        val firebase = FirebaseMessaging.getInstance()
        if (joined != null) firebase.unsubscribeFromTopic(joined)
        if (wanted != null) firebase.subscribeToTopic(wanted)
        saved.edit { putString(TOPIC, wanted) }
        Log.i("Selah", "Daily alert topic: ${wanted ?: "none"}")
    }

    // Firebase gives a phone a new id after a restore or a reinstall, and topics don't move with it.
    @Synchronized
    fun registered(context: Context, id: String) {
        val saved = saved(context)
        if (saved.getString(ID, null) == id) return
        saved.edit {
            putString(ID, id)
            remove(TOPIC)
        }
        update(context, SelahLibrary.get(context).settings())
    }

    fun arrived(context: Context, message: Map<String, String>) {
        if (!Alerts.allowed(context, AlertKind.Daily)) return
        if (shouldShow(message, phoneToday(), SelahLibrary.get(context))) Alerts.show(context, AlertKind.Daily)
    }

    // Notes about this phone's place at Firebase, not app data, so they stay out of the core.
    private fun saved(context: Context) = context.getSharedPreferences("daily-alert", Context.MODE_PRIVATE)

    private const val TOPIC = "topic"
    private const val ID = "firebase-id"
}

// The core checks the switch and the date, and lets each date through once.
fun shouldShow(message: Map<String, String>, today: String, library: DevotionalLibraryInterface): Boolean {
    val date = message["date"]
    if (message["type"] != "daily_devotional" || date == null) return false
    return library.acceptAlert(date, today, demo = message["demo"] == "1")
}

// Firebase runs this when a message arrives, even when the app is closed, and never on the main
// thread, so reading storage here is fine.
class DailyAlertService : FirebaseMessagingService() {
    override fun onMessageReceived(message: RemoteMessage) = logged { DailyAlert.arrived(this, message.data) }

    override fun onRegistered(installationId: String) = logged { DailyAlert.registered(this, installationId) }

    private fun logged(work: () -> Unit) {
        try {
            work()
        } catch (e: CoreException) {
            Log.w("Selah", "Couldn't handle the daily alert", e)
        }
    }
}
