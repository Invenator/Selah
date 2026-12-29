package org.godsembassy.selah.alerts

import android.app.Application
import android.content.Context
import android.util.Log
import androidx.core.content.edit
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.SavedStateHandle
import androidx.lifecycle.viewModelScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.ExperimentalCoroutinesApi
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.update
import kotlinx.coroutines.launch
import org.godsembassy.selah.SelahLibrary
import uniffi.selah_core.CoreException
import uniffi.selah_core.Settings

data class AlertsUiState(
    val allowed: Set<AlertKind> = emptySet(), // the kinds Android lets Selah show
    val mustAsk: Boolean = false,             // Android has a question to answer before any can show
    val onTime: Boolean = true,               // false when Android may hold the reminder back
    val refused: Boolean = false,             // someone turned an alert on, but Android said no
    val choosingTime: Boolean = false,
)

// A switch someone turned on. `firstTime` means they had never allowed Selah's alerts before.
data class Wanted(val kind: AlertKind, val firstTime: Boolean)

// The daily alert is saved as on before Android has been asked, so that allowing alerts starts it.
// Someone who first allows them for one switch should get only that one, so both start off here.
fun Settings.onlyAsked(): Settings = copy(dailyAlert = false, reminder = false)

// What Android allows, and the switch that is waiting for its answer.
class AlertsViewModel(app: Application, private val kept: SavedStateHandle) : AndroidViewModel(app) {
    private val _state = MutableStateFlow(AlertsUiState())
    val state: StateFlow<AlertsUiState> = _state.asStateFlow()

    // Kept even if Android closes the app while its question or its settings are open.
    private var wanted: Wanted?
        get() = kept.get<String>("wanted")?.let { Wanted(AlertKind.valueOf(it), kept["firstTime"] ?: false) }
        set(value) {
            kept["wanted"] = value?.kind?.name
            kept["firstTime"] = value?.firstTime
        }

    private val notes = app.getSharedPreferences("alerts", Context.MODE_PRIVATE)

    // One at a time, so the last change made is the one the phone keeps.
    @OptIn(ExperimentalCoroutinesApi::class)
    private val storage = Dispatchers.IO.limitedParallelism(1)

    // Runs when the app comes to the front and after every change to the alerts.
    fun refresh() {
        val app = getApplication<Application>()
        _state.update {
            it.copy(
                allowed = AlertKind.entries.filter { kind -> Alerts.allowed(app, kind) }.toSet(),
                mustAsk = Alerts.permission != null && !Alerts.allowed(app),
                onTime = Reminder.onTime(app),
            )
        }
        if (Alerts.allowed(app)) notes.edit { putBoolean(ALLOWED_BEFORE, true) }
        viewModelScope.launch(storage) {
            try {
                val settings = SelahLibrary.get(app).settings()
                DailyAlert.update(app, settings)
                Reminder.update(app, settings)
            } catch (e: CoreException) {
                Log.w("Selah", "Couldn't set the alerts", e)
            }
        }
    }

    fun want(kind: AlertKind) {
        wanted = Wanted(kind, firstTime = !notes.getBoolean(ALLOWED_BEFORE, false))
    }

    // The waiting switch, once Android allows it. It keeps waiting if someone has gone to the
    // phone's settings to allow it there.
    fun takeWanted(): Wanted? {
        val ready = wanted?.takeIf { Alerts.allowed(getApplication(), it.kind) } ?: return null
        wanted = null
        _state.update { it.copy(refused = false) }
        return ready
    }

    fun forgetWanted() {
        wanted = null
    }

    fun setRefused(refused: Boolean) = _state.update { it.copy(refused = refused) }

    fun setChoosingTime(choosing: Boolean) = _state.update { it.copy(choosingTime = choosing) }

    private companion object {
        const val ALLOWED_BEFORE = "allowed-before"
    }
}
