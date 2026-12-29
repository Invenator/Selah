package org.godsembassy.selah.share

import android.app.Application
import android.net.Uri
import android.util.Log
import androidx.compose.ui.graphics.ImageBitmap
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.viewModelScope
import java.io.IOException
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

// `date` says which devotional the state belongs to, so the preview never shows another day's.
sealed interface ShareUiState {
    val date: String?

    data class Loading(override val date: String?) : ShareUiState
    data class Ready(
        override val date: String,
        val title: String,
        val text: String,
        val picture: ImageBitmap,
        val file: Uri,
    ) : ShareUiState
    data class Error(override val date: String) : ShareUiState
}

class ShareViewModel(app: Application) : AndroidViewModel(app) {
    private val _state = MutableStateFlow<ShareUiState>(ShareUiState.Loading(null))
    val state: StateFlow<ShareUiState> = _state.asStateFlow()

    private var preparing: Job? = null

    fun prepare(date: String) {
        preparing?.cancel()
        _state.value = ShareUiState.Loading(date)
        preparing = viewModelScope.launch {
            _state.value = withContext(Dispatchers.IO) { load(date) }
        }
    }

    private fun load(date: String): ShareUiState {
        try {
            val library = SelahLibrary.get(getApplication())
            val today = phoneToday()
            // Both are missing only for a day that hasn't opened.
            val devotional = library.devotional(date, today) ?: return ShareUiState.Error(date)
            val text = library.shareText(date, today) ?: return ShareUiState.Error(date)
            val picture = drawSharePicture(getApplication(), devotional)
            val file = savePicture(getApplication(), picture, date)
            return ShareUiState.Ready(date, devotional.title, text, picture, file)
        } catch (e: CoreException) {
            Log.w("Selah", "Couldn't read the devotional to share for $date", e)
        } catch (e: IOException) {
            Log.w("Selah", "Couldn't save the picture for $date", e)
        }
        return ShareUiState.Error(date)
    }
}
