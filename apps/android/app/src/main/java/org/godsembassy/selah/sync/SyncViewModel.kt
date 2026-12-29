package org.godsembassy.selah.sync

import android.app.Application
import android.os.SystemClock
import android.util.Log
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.viewModelScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import org.godsembassy.selah.BuildConfig
import org.godsembassy.selah.SelahLibrary
import uniffi.selah_core.CoreException

enum class SyncStatus {
    Checking, // the first check since the app started, or one asked for with Try again
    Done,
    Failed,
}

// Asks the server for new and changed devotionals.
class SyncViewModel(app: Application) : AndroidViewModel(app) {
    // Comes from apps/api-url.txt. Without that file it is empty, and the app never syncs.
    private val server = BuildConfig.API_URL

    private val _status = MutableStateFlow(if (server.isEmpty()) SyncStatus.Done else SyncStatus.Checking)
    val status: StateFlow<SyncStatus> = _status.asStateFlow()

    private var running = false
    private var lastWorked: Long? = null

    // Runs every time the app comes to the front, so it only asks when it is due. `onNew` runs when
    // something arrived, before the status changes, so the pages are ready by then.
    // A quiet check keeps the old status until it knows better.
    fun run(byHand: Boolean = false, onNew: suspend () -> Unit) {
        if (server.isEmpty()) return
        if (byHand) _status.value = SyncStatus.Checking
        if (running || !(byHand || isDue(lastWorked, SystemClock.elapsedRealtime()))) return
        running = true
        viewModelScope.launch {
            _status.value = try {
                // This can take 20 seconds. The core lets the pages read while it waits for the network.
                val arrived = withContext(Dispatchers.IO) { SelahLibrary.get(getApplication()).sync(server) }
                if (arrived > 0u) onNew()
                lastWorked = SystemClock.elapsedRealtime()
                SyncStatus.Done
            } catch (e: CoreException) {
                Log.w("Selah", "Couldn't sync", e)
                SyncStatus.Failed
            }
            running = false
        }
    }
}

// Both are times since the phone started, which nobody can change in its settings.
fun isDue(lastWorked: Long?, now: Long): Boolean = lastWorked == null || now - lastWorked >= WAIT

private const val WAIT = 15 * 60 * 1000L // 15 minutes
