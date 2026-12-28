package org.godsembassy.selah

import androidx.compose.runtime.saveable.listSaver

enum class Tab { Today, Past }

// Where the user is: the chosen tab, and the date open in the Reader on top of each tab, if any.
data class Place(
    val tab: Tab = Tab.Today,
    val todayReading: String? = null,
    val pastReading: String? = null,
) {
    val reading: String? get() = if (tab == Tab.Today) todayReading else pastReading

    fun read(date: String?): Place =
        if (tab == Tab.Today) copy(todayReading = date) else copy(pastReading = date)

    // Choosing the tab you're already on closes its Reader.
    fun choose(next: Tab): Place = if (next == tab) read(null) else copy(tab = next)

    // Out of the Reader, then to Today. Null means leave the app.
    fun back(): Place? = when {
        reading != null -> read(null)
        tab != Tab.Today -> copy(tab = Tab.Today)
        else -> null
    }

    companion object {
        // Keeps the place when the phone turns or Android closes the app in the background.
        val Saver = listSaver<Place, String?>(
            save = { listOf(it.tab.name, it.todayReading, it.pastReading) },
            restore = { Place(Tab.valueOf(it[0]!!), it[1], it[2]) },
        )
    }
}
