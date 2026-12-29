package org.godsembassy.selah.alerts

import android.app.AlarmManager
import android.app.PendingIntent
import android.content.Context
import android.content.Intent
import android.os.Build
import androidx.core.content.edit
import java.time.LocalTime
import java.time.ZonedDateTime
import uniffi.selah_core.Settings

// The user's own reminder. Android has no exact alarm that repeats, so the phone holds the next
// one only, and each one sets the one after it.
//
// When exact alarms are allowed there is a spare too, a few minutes later. Android removes exact
// alarms without telling the app when someone turns "Alarms & reminders" off, but leaves the spare.
// Otherwise the exact one comes first and moves the spare to the next day, so nobody gets two.
object Reminder {
    // One of the alarms went off. Only the first for each day shows anything.
    @Synchronized
    fun arrived(context: Context, settings: Settings) {
        if (settings.reminder && System.currentTimeMillis() >= due(context)) Alerts.show(context, AlertKind.Reminder)
        update(context, settings)
    }

    // Safe to call often: it replaces the waiting alarm, or removes it when the reminder is off.
    // `showMissed` shows one Android was still holding back, which replacing the alarm would lose.
    // Someone who has just opened Selah doesn't need it.
    @Synchronized
    fun update(context: Context, settings: Settings, showMissed: Boolean = false) {
        val alarms = context.getSystemService(AlarmManager::class.java)
        val exact = alarm(context, EXACT)
        val spare = alarm(context, SPARE)
        alarms.cancel(exact)
        if (!settings.reminder) {
            alarms.cancel(spare)
            saved(context).edit { remove(DUE) }
            return
        }
        val time = LocalTime.of(settings.reminderHour.toInt(), settings.reminderMinute.toInt())
        val now = ZonedDateTime.now()
        if (showMissed && missed(due(context), now, time)) Alerts.show(context, AlertKind.Reminder)
        val next = nextTime(now, time).toInstant().toEpochMilli()
        saved(context).edit { putLong(DUE, next) }
        if (onTime(context)) {
            try {
                alarms.setExactAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, next, exact)
                alarms.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, next + SPARE_DELAY, spare)
                return
            } catch (_: SecurityException) {
                // It was switched off a moment ago, so use the kind that may be late.
            }
        }
        alarms.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, next, spare)
    }

    // When the settings couldn't be read at the reminder's time. Without this it would never return.
    fun tryAgainSoon(context: Context) = context.getSystemService(AlarmManager::class.java)
        .setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, System.currentTimeMillis() + RETRY_DELAY, alarm(context, SPARE))

    private fun alarm(context: Context, which: Int) = PendingIntent.getBroadcast(
        context, which, Intent(context, ReminderReceiver::class.java),
        PendingIntent.FLAG_IMMUTABLE or PendingIntent.FLAG_UPDATE_CURRENT,
    )

    // False when Android may hold the reminder back, until someone allows "Alarms & reminders".
    fun onTime(context: Context): Boolean = Build.VERSION.SDK_INT < 31 ||
        context.getSystemService(AlarmManager::class.java).canScheduleExactAlarms()

    // When the next reminder should come. Still in the past if Android is holding it back.
    private fun due(context: Context) = saved(context).getLong(DUE, Long.MAX_VALUE)

    private fun saved(context: Context) = context.getSharedPreferences("alerts", Context.MODE_PRIVATE)

    private const val DUE = "reminder-due"
    private const val EXACT = 0
    private const val SPARE = 1
    private const val SPARE_DELAY = 5 * 60 * 1000L
    private const val RETRY_DELAY = 30 * 60 * 1000L
}

// True for a reminder that should have come in the last two hours. Later than that it isn't worth
// showing, and after flying west its time may still be ahead today.
fun missed(due: Long, now: ZonedDateTime, time: LocalTime): Boolean {
    val late = now.toInstant().toEpochMilli() - due
    return late in 0..2 * 60 * 60 * 1000L && nextTime(now, time).toLocalDate() > now.toLocalDate()
}

// The next moment the clock shows `time`: later today, or tomorrow. When the clocks go forward
// over it, it comes as much later as they moved.
fun nextTime(now: ZonedDateTime, time: LocalTime): ZonedDateTime {
    val today = now.toLocalDate().atTime(time).atZone(now.zone)
    return if (today > now) today else now.toLocalDate().plusDays(1).atTime(time).atZone(now.zone)
}
