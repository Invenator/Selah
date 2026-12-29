package org.godsembassy.selah.past

import android.app.Application
import android.util.Log
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.viewModelScope
import java.time.LocalDate
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.Job
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import org.godsembassy.selah.SelahLibrary
import org.godsembassy.selah.today.phoneToday
import uniffi.selah_core.CoreException

sealed interface PastUiState {
    data object Loading : PastUiState
    data class Ready(val opened: OpenedDays) : PastUiState
    data object Error : PastUiState
}

// Holds the opened devotionals for the Past list, the week strip and the calendar.
class PastViewModel(app: Application) : AndroidViewModel(app) {
    private val _state = MutableStateFlow<PastUiState>(PastUiState.Loading)
    val state: StateFlow<PastUiState> = _state.asStateFlow()

    private var loading: Job? = null

    // Runs every time the app comes to the front, so a new day joins the list.
    fun refresh() {
        loading?.cancel()
        loading = viewModelScope.launch {
            _state.value = withContext(Dispatchers.IO) { load() }
        }
    }

    fun retry() {
        _state.value = PastUiState.Loading
        refresh()
    }

    private fun load(): PastUiState {
        val today = phoneToday()
        return try {
            val devotionals = SelahLibrary.get(getApplication()).past(today)
            PastUiState.Ready(OpenedDays(LocalDate.parse(today), devotionals))
        } catch (e: CoreException) {
            Log.w("Selah", "Couldn't load past devotionals", e)
            PastUiState.Error
        }
    }
}
