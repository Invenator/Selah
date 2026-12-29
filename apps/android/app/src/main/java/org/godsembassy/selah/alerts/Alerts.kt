package org.godsembassy.selah.alerts

import android.Manifest
import android.annotation.SuppressLint
import android.app.PendingIntent
import android.content.ComponentName
import android.content.Context
import android.content.Intent
import android.net.Uri
import android.os.Build
import android.provider.Settings
import androidx.annotation.StringRes
import androidx.core.app.NotificationChannelCompat
import androidx.core.app.NotificationCompat
import androidx.core.app.NotificationManagerCompat
import org.godsembassy.selah.MainActivity
import org.godsembassy.selah.R

// Each kind has its own channel, so Android's own settings can also silence one and keep the other.
// The channel ids must never change: a new id would forget what the person chose there.
enum class AlertKind(
    val channel: String,
    @param:StringRes val label: Int,
    @param:StringRes val title: Int,
    @param:StringRes val text: Int,
) {
    Daily("daily-alert", R.string.daily_alert, R.string.daily_alert_title, R.string.daily_alert_text),
    Reminder("reminder", R.string.personal_reminder, R.string.reminder_title, R.string.reminder_text),
}

// Shows alerts, and knows whether Android lets Selah show them.
object Alerts {
    // Android only has a permission to ask for from version 13. Before that alerts start allowed.
    val permission: String? =
        if (Build.VERSION.SDK_INT >= 33) Manifest.permission.POST_NOTIFICATIONS else null

    fun allowed(context: Context): Boolean = manager(context).areNotificationsEnabled()

    fun allowed(context: Context, kind: AlertKind): Boolean {
        val channel = manager(context).getNotificationChannelCompat(kind.channel)
        return allowed(context) && channel?.importance != NotificationManagerCompat.IMPORTANCE_NONE
    }

    @SuppressLint("MissingPermission") // checked by allowed()
    fun show(context: Context, kind: AlertKind) {
        if (!allowed(context, kind)) return
        // Goes to the open app if there is one, and MainActivity then shows Today. It has to look like
        // a tap on Selah's icon, or a later tap on the icon would open a second copy of the app.
        val open = Intent.makeMainActivity(ComponentName(context, MainActivity::class.java))
            .addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP or Intent.FLAG_ACTIVITY_SINGLE_TOP)
        val alert = NotificationCompat.Builder(context, kind.channel)
            .setSmallIcon(R.drawable.ic_today)
            .setColor(context.getColor(R.color.alert))
            .setContentTitle(context.getString(kind.title))
            .setContentText(context.getString(kind.text))
            .setCategory(NotificationCompat.CATEGORY_REMINDER)
            .setContentIntent(PendingIntent.getActivity(context, 0, open, PendingIntent.FLAG_IMMUTABLE))
            .setAutoCancel(true)
            .build()
        // One id for each kind, so a new alert replaces an old one nobody opened.
        manager(context).notify(kind.ordinal, alert)
    }

    // The phone's settings page for Selah's notifications.
    fun settingsPage(context: Context): Intent = Intent(Settings.ACTION_APP_NOTIFICATION_SETTINGS)
        .putExtra(Settings.EXTRA_APP_PACKAGE, context.packageName)

    // The phone's page for "Alarms & reminders", which lets the reminder come exactly on time.
    fun alarmsPage(context: Context): Intent = Intent(
        Settings.ACTION_REQUEST_SCHEDULE_EXACT_ALARM, Uri.fromParts("package", context.packageName, null),
    )

    // Making a channel that already exists changes nothing.
    private fun manager(context: Context): NotificationManagerCompat =
        NotificationManagerCompat.from(context).apply {
            createNotificationChannelsCompat(AlertKind.entries.map {
                NotificationChannelCompat.Builder(it.channel, NotificationManagerCompat.IMPORTANCE_DEFAULT)
                    .setName(context.getString(it.label))
                    .build()
            })
        }
}
