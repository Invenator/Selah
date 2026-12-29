package org.godsembassy.selah

import android.content.Intent
import android.graphics.Color
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.SystemBarStyle
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.activity.result.contract.ActivityResultContracts
import androidx.activity.viewModels
import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.setValue
import org.godsembassy.selah.alerts.AlertKind
import org.godsembassy.selah.alerts.Alerts
import org.godsembassy.selah.alerts.AlertsViewModel
import org.godsembassy.selah.alerts.onlyAsked
import org.godsembassy.selah.past.PastViewModel
import org.godsembassy.selah.reader.ReaderViewModel
import org.godsembassy.selah.settings.AlertActions
import org.godsembassy.selah.settings.SettingsViewModel
import org.godsembassy.selah.share.ShareViewModel
import org.godsembassy.selah.today.TodayUiState
import org.godsembassy.selah.today.TodayViewModel
import org.godsembassy.selah.ui.theme.SelahTheme
import org.godsembassy.selah.ui.theme.useDarkTheme
import uniffi.selah_core.Settings

class MainActivity : ComponentActivity() {
    private val today: TodayViewModel by viewModels()
    private val past: PastViewModel by viewModels()
    private val reader: ReaderViewModel by viewModels()
    private val share: ShareViewModel by viewModels()
    private val settings: SettingsViewModel by viewModels()
    private val alerts: AlertsViewModel by viewModels()

    private var alertTaps by mutableIntStateOf(0)

    // Android's own question. After two refusals it stops showing and answers no by itself.
    private val askPermission = registerForActivityResult(ActivityResultContracts.RequestPermission()) {
        // Not Android's own yes or no: it says yes when only this kind of alert is silenced.
        if (!turnOnWanted()) alerts.setRefused(true)
    }

    private val alertActions = AlertActions(
        onSwitch = ::switchAlert,
        onPickTime = { time ->
            alerts.setChoosingTime(false)
            changeAlerts {
                copy(reminder = true, reminderHour = time.hour.toUByte(), reminderMinute = time.minute.toUByte())
            }
        },
        onChoosingTime = { alerts.setChoosingTime(it) },
        onRefusedSeen = { alerts.setRefused(false) },
    )

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            val state by today.state.collectAsState()
            val saved by settings.state.collectAsState()
            val dark = useDarkTheme(saved.settings?.appearance, isSystemInDarkTheme())
            // Keeps the clock and battery icons readable when the app's look differs from the phone's.
            LaunchedEffect(dark) {
                val bars = SystemBarStyle.auto(Color.TRANSPARENT, Color.TRANSPARENT) { dark }
                enableEdgeToEdge(statusBarStyle = bars, navigationBarStyle = bars)
            }
            SelahTheme(darkTheme = dark) {
                SelahApp(
                    // Waits for the saved text size, so the page never opens at the wrong one.
                    today = if (saved.loaded) state else TodayUiState.Loading,
                    past = past.state.collectAsState().value,
                    reader = reader.state.collectAsState().value,
                    // Both read the same storage, so once one works again the other should too.
                    onRetryToday = { today.retry(); past.refresh(); settings.load() },
                    onRetryPast = { past.retry(); today.refresh(); settings.load() },
                    settings = saved.settings,
                    share = share.state.collectAsState().value,
                    alerts = alerts.state.collectAsState().value,
                    alertTaps = alertTaps,
                    onLoadReader = reader::open,
                    onPrepareShare = share::prepare,
                    onChangeSettings = { settings.change(it) },
                    alertActions = alertActions,
                )
            }
        }
    }

    // Runs at launch and each time the app comes back to the front. onStart isn't enough:
    // Android skips it when someone leaves and returns quickly.
    override fun onResume() {
        super.onResume()
        settings.load()
        today.refresh()
        past.refresh()
        alerts.refresh()
        turnOnWanted() // in case it was just allowed in the phone's settings
    }

    // Only an alert opens the app this way while it is already running.
    override fun onNewIntent(intent: Intent) {
        super.onNewIntent(intent)
        alerts.setChoosingTime(false)
        alertTaps++
    }

    private fun switchAlert(kind: AlertKind, on: Boolean) {
        if (!on) {
            alerts.forgetWanted()
            changeAlerts {
                when (kind) {
                    AlertKind.Daily -> copy(dailyAlert = false)
                    AlertKind.Reminder -> copy(reminder = false)
                }
            }
            return
        }
        alerts.want(kind)
        if (turnOnWanted()) return
        val permission = Alerts.permission
        if (permission != null) askPermission.launch(permission) else alerts.setRefused(true)
    }

    // Turns on the switch that was waiting, if Android now allows it.
    private fun turnOnWanted(): Boolean {
        val wanted = alerts.takeWanted() ?: return false
        if (wanted.firstTime) changeAlerts { onlyAsked() }
        when (wanted.kind) {
            AlertKind.Daily -> changeAlerts { copy(dailyAlert = true) }
            AlertKind.Reminder -> alerts.setChoosingTime(true) // it comes on once a time is picked
        }
        return true
    }

    // The alerts are worked out from what is saved, so save first.
    private fun changeAlerts(edit: Settings.() -> Settings) = settings.change(edit, onSaved = alerts::refresh)
}
