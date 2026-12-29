package org.godsembassy.selah.alerts

import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.util.Log
import kotlin.concurrent.thread
import org.godsembassy.selah.SelahLibrary
import uniffi.selah_core.CoreException
import uniffi.selah_core.Settings

// Android runs this at the reminder's time, even when the app is closed.
class ReminderReceiver : BroadcastReceiver() {
    override fun onReceive(context: Context, intent: Intent) = withSettings(
        context,
        onFailure = { Reminder.tryAgainSoon(context) },
    ) { settings ->
        if (settings.reminder) Alerts.show(context, AlertKind.Reminder)
        Reminder.update(context, settings)
    }
}

// Sets both alerts again when Android has dropped the reminder (a restart or an app update), or
// when their moment has moved (a new time zone or clock). The full list is in AndroidManifest.xml.
class AlertsResetReceiver : BroadcastReceiver() {
    override fun onReceive(context: Context, intent: Intent) = withSettings(context) { settings ->
        DailyAlert.update(context, settings)
        Reminder.update(context, settings)
    }
}

// Reading storage isn't allowed on the main thread, so this asks Android to wait for another one.
private fun BroadcastReceiver.withSettings(
    context: Context,
    onFailure: () -> Unit = {},
    work: (Settings) -> Unit,
) {
    val waiting = goAsync()
    thread {
        try {
            work(SelahLibrary.get(context).settings())
        } catch (e: CoreException) {
            Log.w("Selah", "Couldn't read the settings for an alert", e)
            onFailure()
        } finally {
            waiting.finish()
        }
    }
}
