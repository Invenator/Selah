package org.godsembassy.selah

import android.content.Context
import androidx.annotation.WorkerThread
import uniffi.selah_core.DevotionalLibrary

// The one copy of the Rust core's library that the whole app shares.
// It opens on first use and stays open until the app closes. If opening fails,
// nothing is kept, so the next call tries again.
object SelahLibrary {
    private var library: DevotionalLibrary? = null

    // Reads storage, so never call this on the main thread.
    @WorkerThread
    @Synchronized
    fun get(context: Context): DevotionalLibrary =
        library ?: DevotionalLibrary.open(context.filesDir.path).also { library = it }
}
