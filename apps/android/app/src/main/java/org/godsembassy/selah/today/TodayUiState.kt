package org.godsembassy.selah.today

import java.time.LocalDate
import uniffi.selah_core.Devotional
import uniffi.selah_core.DevotionalLibraryInterface

// Everything the Today screen can show.
sealed interface TodayUiState {
    data object Loading : TodayUiState

    data class Ready(
        val devotional: Devotional,
        val partOfDay: PartOfDay,
    ) : TodayUiState

    // No devotional for today. `yesterday` is its date, or null when that one isn't saved either.
    data class Empty(
        val date: String,
        val yesterday: String?,
        val partOfDay: PartOfDay,
    ) : TodayUiState

    data class Error(val date: String, val partOfDay: PartOfDay) : TodayUiState
}

// Asks the core for today's devotional. `today` is the phone's local date, YYYY-MM-DD.
// Throws CoreException when storage can't be read.
fun loadToday(
    library: DevotionalLibraryInterface,
    today: String,
    partOfDay: PartOfDay,
): TodayUiState {
    val devotional = library.today(today)
    if (devotional != null) return TodayUiState.Ready(devotional, partOfDay)
    val yesterday = LocalDate.parse(today).minusDays(1).toString()
    return TodayUiState.Empty(today, library.devotional(yesterday, today)?.date, partOfDay)
}
