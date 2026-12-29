package org.godsembassy.selah.alerts

import android.content.Context
import android.content.SharedPreferences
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
    // The last request for each topic that Firebase hasn't answered yet: true to join, false to leave.
    private val asking = mutableMapOf<String, Boolean>()

    // Safe to call often: it only talks to Firebase when something should change. A request that
    // failed is made again the next time this runs.
    @Synchronized
    fun update(context: Context, settings: Settings) {
        // A build without Firebase's settings file has nothing to join.
        if (FirebaseApp.getApps(context).isEmpty()) return
        val saved = saved(context)
        // Leaving when alerts can't show matters: Firebase slows messages that show nothing.
        val wanted = alertTopic(ZoneId.systemDefault().id)
            .takeIf { settings.dailyAlert && Alerts.allowed(context, AlertKind.Daily) }
        // An old time zone's topic would bring its alert at that zone's 5:30 AM.
        saved.maybeIn().filter { it != wanted }.forEach { ask(context, it, join = false) }
        if (wanted != null && saved.getString(TOPIC, null) != wanted) ask(context, wanted, join = true)
    }

    private fun ask(context: Context, topic: String, join: Boolean) {
        if (asking[topic] == join) return
        asking[topic] = join
        val saved = saved(context)
        // Noted before the answer, in case the app closes first.
        saved.edit {
            if (join) putStringSet(MAYBE_IN, saved.maybeIn() + topic)
            else if (saved.getString(TOPIC, null) == topic) remove(TOPIC)
        }
        val firebase = FirebaseMessaging.getInstance()
        val request = if (join) firebase.subscribeToTopic(topic) else firebase.unsubscribeFromTopic(topic)
        request.addOnCompleteListener(Runnable::run) { answered(context, topic, join, it.exception) }
    }

    @Synchronized
    private fun answered(context: Context, topic: String, join: Boolean, problem: Exception?) {
        if (asking[topic] == join) asking.remove(topic)
        val action = if (join) "join" else "leave"
        if (problem != null) {
            Log.w("Selah", "Daily alert topic: couldn't $action $topic", problem)
            return
        }
        val saved = saved(context)
        saved.edit {
            if (join) {
                putString(TOPIC, topic)
                putStringSet(MAYBE_IN, saved.maybeIn() + topic)
            } else {
                putStringSet(MAYBE_IN, saved.maybeIn() - topic)
                if (saved.getString(TOPIC, null) == topic) remove(TOPIC)
            }
        }
        Log.i("Selah", "Daily alert topic: $action $topic")
    }

    // Firebase gives a phone a new id after a restore or a reinstall, and topics don't move with it.
    @Synchronized
    fun registered(context: Context, id: String) {
        val saved = saved(context)
        if (saved.getString(ID, null) == id) return
        saved.edit {
            putString(ID, id)
            remove(TOPIC)
            remove(MAYBE_IN)
        }
        asking.clear()
        update(context, SelahLibrary.get(context).settings())
    }

    // `from` is the topic, or something else for a message sent to this phone alone, as in a test.
    fun arrived(context: Context, message: Map<String, String>, from: String?) {
        if (fromOldTopic(from, ZoneId.systemDefault().id)) {
            update(context, SelahLibrary.get(context).settings()) // leaving it hasn't worked yet
            return
        }
        if (!Alerts.allowed(context, AlertKind.Daily)) return
        if (shouldShow(message, phoneToday(), SelahLibrary.get(context))) Alerts.show(context, AlertKind.Daily)
    }

    // Notes about this phone's place at Firebase, not app data, so they stay out of the core.
    private fun saved(context: Context) = context.getSharedPreferences("daily-alert", Context.MODE_PRIVATE)

    private fun SharedPreferences.maybeIn(): Set<String> = getStringSet(MAYBE_IN, null).orEmpty()

    private const val TOPIC = "topic"       // the one Firebase says this phone is in
    private const val MAYBE_IN = "maybe-in" // every one it could still be in
    private const val ID = "firebase-id"
}

// True for another time zone's topic. Its alert would come at the wrong hour, and use up the one
// this date is allowed.
fun fromOldTopic(from: String?, zone: String): Boolean =
    from != null && from.startsWith("/topics/") && from != "/topics/" + alertTopic(zone)

// The core checks the switch and the date, and lets each date through once.
fun shouldShow(message: Map<String, String>, today: String, library: DevotionalLibraryInterface): Boolean {
    val date = message["date"]
    if (message["type"] != "daily_devotional" || date == null) return false
    return library.acceptAlert(date, today, demo = message["demo"] == "1")
}

// Firebase runs this when a message arrives, even when the app is closed, and never on the main
// thread, so reading storage here is fine.
class DailyAlertService : FirebaseMessagingService() {
    override fun onMessageReceived(message: RemoteMessage) = logged { DailyAlert.arrived(this, message.data, message.from) }

    override fun onRegistered(installationId: String) = logged { DailyAlert.registered(this, installationId) }

    private fun logged(work: () -> Unit) {
        try {
            work()
        } catch (e: CoreException) {
            Log.w("Selah", "Couldn't handle the daily alert", e)
        }
    }
}
