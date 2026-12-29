package org.godsembassy.selah.reader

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
import org.godsembassy.selah.today.PartOfDay
import org.godsembassy.selah.today.partOfDay
import org.godsembassy.selah.today.phoneToday
import uniffi.selah_core.CoreException
import uniffi.selah_core.Devotional

// `date` says which devotional the state belongs to, so a page never shows another day's.
sealed interface ReaderUiState {
    val date: String?

    data class Loading(override val date: String?) : ReaderUiState
    data class Ready(
        val devotional: Devotional,
        val partOfDay: PartOfDay,
    ) : ReaderUiState {
        override val date get() = devotional.date
    }
    data class Error(override val date: String) : ReaderUiState
}

class ReaderViewModel(app: Application) : AndroidViewModel(app) {
    private val _state = MutableStateFlow<ReaderUiState>(ReaderUiState.Loading(null))
    val state: StateFlow<ReaderUiState> = _state.asStateFlow()

    private var loading: Job? = null

    fun open(date: String) {
        if (_state.value.let { it is ReaderUiState.Ready && it.date == date }) return
        loading?.cancel()
        _state.value = ReaderUiState.Loading(date)
        loading = viewModelScope.launch {
            _state.value = withContext(Dispatchers.IO) { load(date) }
        }
    }

    // Reads the same day again after a sync, in case it was corrected. The page stays up while it
    // checks, and also when it can't be read again.
    fun reload() {
        val date = _state.value.date ?: return
        loading?.cancel()
        loading = viewModelScope.launch {
            val fresh = withContext(Dispatchers.IO) { load(date) }
            if (fresh is ReaderUiState.Ready || _state.value !is ReaderUiState.Ready) _state.value = fresh
        }
    }

    private fun load(date: String): ReaderUiState = try {
        val library = SelahLibrary.get(getApplication())
        val devotional = library.devotional(date, phoneToday())
        if (devotional == null) {
            ReaderUiState.Error(date)
        } else {
            ReaderUiState.Ready(devotional, partOfDay(LocalTime.now().hour))
        }
    } catch (e: CoreException) {
        Log.w("Selah", "Couldn't open the devotional for $date", e)
        ReaderUiState.Error(date)
    }
}
