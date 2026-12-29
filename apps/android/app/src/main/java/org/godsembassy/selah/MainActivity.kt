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
import androidx.compose.animation.AnimatedVisibility
import androidx.compose.animation.EnterTransition
import androidx.compose.animation.fadeOut
import androidx.compose.foundation.background
import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.material3.MaterialTheme
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.lifecycle.lifecycleScope
import java.time.LocalTime
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.launch
import org.godsembassy.selah.alerts.AlertKind
import org.godsembassy.selah.alerts.Alerts
import org.godsembassy.selah.alerts.AlertsViewModel
import org.godsembassy.selah.alerts.onlyAsked
import org.godsembassy.selah.firstopen.FirstOpenScreen
import org.godsembassy.selah.past.PastViewModel
import org.godsembassy.selah.reader.ReaderViewModel
import org.godsembassy.selah.settings.AlertActions
import org.godsembassy.selah.settings.SettingsViewModel
import org.godsembassy.selah.share.ShareViewModel
import org.godsembassy.selah.sync.SyncViewModel
import org.godsembassy.selah.today.TodayViewModel
import org.godsembassy.selah.today.during
import org.godsembassy.selah.today.partOfDay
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
    private val sync: SyncViewModel by viewModels()

    private var alertTaps by mutableIntStateOf(0)

    // Android's own question. After two refusals it stops showing and answers no by itself.
    private val askPermission = registerForActivityResult(ActivityResultContracts.RequestPermission()) {
        // Not Android's own yes or no: it says yes when only this kind of alert is silenced.
        val turnedOn = turnOnWanted()
        lifecycleScope.launch {
            // Android may have closed the app behind its question, so the settings can still be loading.
            val saved = settings.state.first { it.loaded }
            // After the welcome, a no just leads to Today. Settings explains it if they ask again.
            if (saved.welcoming) finishWelcome() else if (!turnedOn) alerts.setRefused(true)
        }
    }

    private val alertActions = AlertActions(
        onSwitch = { kind, on -> switchAlert(kind, on) },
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
                // Waits for the settings, so the welcome never flashes by and the page never opens
                // at the wrong text size. If they can't be read, nothing stops the reading.
                Box(Modifier.fillMaxSize().background(MaterialTheme.colorScheme.background))
                if (saved.loaded && !saved.welcoming) SelahApp(
                    today = state.during(sync.status.collectAsState().value),
                    past = past.state.collectAsState().value,
                    reader = reader.state.collectAsState().value,
                    // Both read the same storage, so once one works again the other should too.
                    onRetryToday = { today.retry(); past.refresh(); settings.load(); sync(byHand = true) },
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
                // Fades away over the app. It never fades in, so opening Selah stays quick.
                AnimatedVisibility(saved.welcoming, enter = EnterTransition.None, exit = fadeOut()) {
                    FirstOpenScreen(
                        partOfDay = partOfDay(LocalTime.now().hour),
                        explainsAlerts = alerts.state.collectAsState().value.mustAsk,
                        onAllowAlerts = {
                            // No question comes if they were just allowed in the phone's settings.
                            if (!switchAlert(AlertKind.Daily, on = true)) finishWelcome()
                        },
                        onDone = ::finishWelcome,
                    )
                }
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
        sync()
    }

    // The pages outlive this activity when the phone turns, so the sync holds on to them, not to it.
    private fun sync(byHand: Boolean = false) {
        val today = today
        val past = past
        val reader = reader
        sync.run(byHand) {
            past.refresh()
            reader.reload()
            today.reload()
        }
    }

    // Only an alert opens the app this way while it is already running.
    override fun onNewIntent(intent: Intent) {
        super.onNewIntent(intent)
        alerts.setChoosingTime(false)
        alertTaps++
    }

    private fun finishWelcome() {
        settings.endWelcome()
        changeAlerts { copy(welcomed = true) }
    }

    // True when Android is now asking, and its answer is still to come.
    private fun switchAlert(kind: AlertKind, on: Boolean): Boolean {
        if (!on) {
            alerts.forgetWanted()
            changeAlerts {
                when (kind) {
                    AlertKind.Daily -> copy(dailyAlert = false)
                    AlertKind.Reminder -> copy(reminder = false)
                }
            }
            return false
        }
        alerts.want(kind)
        if (turnOnWanted()) return false
        val permission = Alerts.permission
        if (permission != null) askPermission.launch(permission) else alerts.setRefused(true)
        return permission != null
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
