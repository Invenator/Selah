package org.godsembassy.selah.today

import android.app.Application
import android.util.Log
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.viewModelScope
import java.time.LocalTime
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.Job
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import org.godsembassy.selah.SelahLibrary
import uniffi.selah_core.CoreException

class TodayViewModel(app: Application) : AndroidViewModel(app) {
    private val _state = MutableStateFlow<TodayUiState>(TodayUiState.Loading)
    val state: StateFlow<TodayUiState> = _state.asStateFlow()

    private var loading: Job? = null

    // Runs every time the app comes to the front, so a new day shows its own devotional.
    // The current page stays up while it checks.
    fun refresh() {
        loading?.cancel()
        loading = viewModelScope.launch {
            val fresh = withContext(Dispatchers.IO) { load() }
            _state.value = fresh
        }
    }

    // Waits until the page shows what is saved now.
    suspend fun reload() {
        refresh()
        loading?.join()
    }

    fun retry() {
        _state.value = TodayUiState.Loading
        refresh()
    }

    private fun load(): TodayUiState {
        val today = phoneToday()
        val partOfDay = partOfDay(LocalTime.now().hour)
        return try {
            loadToday(SelahLibrary.get(getApplication()), today, partOfDay)
        } catch (e: CoreException) {
            Log.w("Selah", "Couldn't load today's devotional", e)
            TodayUiState.Error(today, partOfDay)
        }
    }
}
