package org.godsembassy.selah.settings

import android.text.format.DateFormat
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.LocalTonalElevationEnabled
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.material3.TimePicker
import androidx.compose.material3.TimePickerDefaults
import androidx.compose.material3.TimePickerDialog
import androidx.compose.material3.rememberTimePickerState
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.unit.dp
import java.time.LocalTime
import java.time.format.DateTimeFormatter
import java.util.Locale
import org.godsembassy.selah.R
import org.godsembassy.selah.alerts.AlertKind
import org.godsembassy.selah.alerts.Alerts
import org.godsembassy.selah.alerts.AlertsUiState
import org.godsembassy.selah.ui.theme.Dimens
import org.godsembassy.selah.ui.theme.SelahTheme
import uniffi.selah_core.Settings

// What the Alerts part of Settings can ask the app to do.
class AlertActions(
    val onSwitch: (AlertKind, Boolean) -> Unit,
    val onPickTime: (LocalTime) -> Unit,
    val onChoosingTime: (Boolean) -> Unit,
    val onRefusedSeen: () -> Unit,
)

// The daily alert, the personal reminder and its time. A switch shows off while Android isn't allowing it,
// whatever is saved.
@Composable
fun AlertRows(settings: Settings, alerts: AlertsUiState, actions: AlertActions) {
    val context = LocalContext.current
    val dailyOn = settings.dailyAlert && AlertKind.Daily in alerts.allowed
    val reminderOn = settings.reminder && AlertKind.Reminder in alerts.allowed
    val time = LocalTime.of(settings.reminderHour.toInt(), settings.reminderMinute.toInt())
    Group(R.string.settings_alerts) {
        SwitchRow(R.drawable.ic_bell, R.string.daily_alert, dailyOn) {
            actions.onSwitch(AlertKind.Daily, it)
        }
        Hairline()
        SwitchRow(R.drawable.ic_alarm, R.string.personal_reminder, reminderOn) {
            actions.onSwitch(AlertKind.Reminder, it)
        }
        if (reminderOn) {
            val morning = time.hour < 12
            Hairline()
            SettingRow(
                icon = if (morning) R.drawable.ic_sun else R.drawable.ic_moon,
                label = R.string.reminder_time,
                value = writtenTime(time, DateFormat.is24HourFormat(context)),
                tint = if (morning) SelahTheme.colors.sunInk else SelahTheme.colors.moonInk,
                circle = if (morning) SelahTheme.colors.sunTint else SelahTheme.colors.moonTint,
                onClick = { actions.onChoosingTime(true) },
            )
        }
    }
    Text(
        text = stringResource(R.string.alerts_note),
        style = MaterialTheme.typography.bodySmall,
        color = MaterialTheme.colorScheme.onSurfaceVariant,
        modifier = Modifier.padding(horizontal = Dimens.grid / 2, vertical = Dimens.grid),
    )
    if (reminderOn && !alerts.onTime) LateNote { context.startActivity(Alerts.alarmsPage(context)) }
    if (alerts.choosingTime) {
        TimeDialog(time, onPick = actions.onPickTime, onClose = { actions.onChoosingTime(false) })
    }
}

// Android holds alarms back to save battery unless "Alarms & reminders" is allowed.
@Composable
private fun LateNote(onOpenSettings: () -> Unit) {
    Column(
        Modifier
            .fillMaxWidth()
            .background(MaterialTheme.colorScheme.surfaceVariant, MaterialTheme.shapes.medium)
            .padding(start = Dimens.grid * 2, end = Dimens.grid * 2, top = Dimens.itemGap),
    ) {
        Text(
            text = stringResource(R.string.reminder_late),
            style = MaterialTheme.typography.bodySmall,
            color = MaterialTheme.colorScheme.onSurface,
        )
        // Lined up with the text above it.
        TextButton(onOpenSettings, contentPadding = PaddingValues(0.dp)) {
            Text(stringResource(R.string.open_settings), style = MaterialTheme.typography.labelMedium)
        }
    }
    Spacer(Modifier.height(Dimens.grid))
}

// Android's clock face, set to the phone's 12 or 24 hour style.
@OptIn(ExperimentalMaterial3Api::class)
@Composable
private fun TimeDialog(time: LocalTime, onPick: (LocalTime) -> Unit, onClose: () -> Unit) {
    val state = rememberTimePickerState(time.hour, time.minute)
    val colors = MaterialTheme.colorScheme
    // Without this Material tints the dialog, which the theme doesn't do anywhere else.
    CompositionLocalProvider(LocalTonalElevationEnabled provides false) {
        TimePickerDialog(
            onDismissRequest = onClose,
            confirmButton = {
                TextButton({ onPick(LocalTime.of(state.hour, state.minute)) }) { Text(stringResource(R.string.ok)) }
            },
            dismissButton = { TextButton(onClose) { Text(stringResource(R.string.cancel)) } },
            title = {
                Text(
                    text = stringResource(R.string.reminder_time_title),
                    style = MaterialTheme.typography.labelMedium,
                    color = colors.onSurfaceVariant,
                    modifier = Modifier.padding(bottom = Dimens.cardPadding),
                )
            },
            containerColor = colors.surface,
        ) {
            // Material colours AM and PM from a slot this theme doesn't set.
            TimePicker(
                state,
                colors = TimePickerDefaults.colors(
                    periodSelectorSelectedContainerColor = colors.primaryContainer,
                    periodSelectorSelectedContentColor = colors.onPrimaryContainer,
                ),
            )
        }
    }
}

private val twelveHour = DateTimeFormatter.ofPattern("h:mm a", Locale.US)
private val twentyFourHour = DateTimeFormatter.ofPattern("HH:mm", Locale.US)

// "6:30 AM", or "06:30" on a phone set to 24 hours.
fun writtenTime(time: LocalTime, is24Hour: Boolean): String =
    time.format(if (is24Hour) twentyFourHour else twelveHour)
