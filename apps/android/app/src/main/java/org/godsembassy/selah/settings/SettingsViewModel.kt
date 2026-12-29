package org.godsembassy.selah.settings

import android.app.Application
import android.util.Log
import androidx.lifecycle.AndroidViewModel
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
import uniffi.selah_core.DevotionalLibraryInterface
import uniffi.selah_core.Settings

// `loaded` with no settings means they couldn't be read, so pages use the usual look.
data class SettingsUiState(
    val settings: Settings? = null,
    val loaded: Boolean = false,
    val welcomeEnded: Boolean = false, // so it stays away even when saving that fails
) {
    val welcoming get() = settings?.welcomed == false && !welcomeEnded
}

// The one copy of the settings that the theme and every page share, so a change shows everywhere at once.
class SettingsViewModel(app: Application) : AndroidViewModel(app) {
    private val _state = MutableStateFlow(SettingsUiState())
    val state: StateFlow<SettingsUiState> = _state.asStateFlow()

    // One at a time, so quick taps are saved in the order they were made.
    @OptIn(ExperimentalCoroutinesApi::class)
    private val storage = Dispatchers.IO.limitedParallelism(1)

    // Only this app changes the settings, so reading them once is enough.
    fun load() {
        if (_state.value.settings == null) viewModelScope.launch(storage) { read() }
    }

    fun endWelcome() = _state.update { it.copy(welcomeEnded = true) }

    // Shows the change straight away, then saves it and runs `onSaved`.
    fun change(edit: Settings.() -> Settings, onSaved: () -> Unit = {}) {
        // A change can come before the settings are read, when Android has just restarted the app.
        val shown = _state.value.settings != null
        _state.update { it.copy(settings = it.settings?.edit()) }
        viewModelScope.launch(storage) {
            try {
                saveChange(SelahLibrary.get(getApplication()), edit)
                if (!shown) read()
                onSaved()
            } catch (e: CoreException) {
                Log.w("Selah", "Couldn't save the settings", e)
                read() // back to what is really saved
            }
        }
    }

    private fun read() {
        val settings = try {
            SelahLibrary.get(getApplication()).settings()
        } catch (e: CoreException) {
            Log.w("Selah", "Couldn't read the settings", e)
            null
        }
        _state.update { it.copy(settings = settings, loaded = true) }
    }
}

// Starts from what is saved now, so changing one setting never undoes another.
fun saveChange(library: DevotionalLibraryInterface, edit: Settings.() -> Settings) =
    library.saveSettings(library.settings().edit())
