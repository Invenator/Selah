package org.godsembassy.selah.alerts

import android.app.AlarmManager
import android.app.PendingIntent
import android.content.Context
import android.content.Intent
import android.os.Build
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
    // Safe to call often: it replaces the waiting alarm, or removes it when the reminder is off.
    fun update(context: Context, settings: Settings) {
        val alarms = context.getSystemService(AlarmManager::class.java)
        val exact = alarm(context, EXACT)
        val spare = alarm(context, SPARE)
        alarms.cancel(exact)
        if (!settings.reminder) {
            alarms.cancel(spare)
            return
        }
        val time = LocalTime.of(settings.reminderHour.toInt(), settings.reminderMinute.toInt())
        val next = nextTime(ZonedDateTime.now(), time).toInstant().toEpochMilli()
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

    private const val EXACT = 0
    private const val SPARE = 1
    private const val SPARE_DELAY = 5 * 60 * 1000L
    private const val RETRY_DELAY = 30 * 60 * 1000L
}

// The next moment the clock shows `time`: later today, or tomorrow. When the clocks go forward
// over it, it comes as much later as they moved.
fun nextTime(now: ZonedDateTime, time: LocalTime): ZonedDateTime {
    val today = now.toLocalDate().atTime(time).atZone(now.zone)
    return if (today > now) today else now.toLocalDate().plusDays(1).atTime(time).atZone(now.zone)
}
