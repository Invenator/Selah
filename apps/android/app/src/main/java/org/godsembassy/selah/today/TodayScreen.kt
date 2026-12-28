package org.godsembassy.selah.today

import androidx.activity.compose.BackHandler
import androidx.compose.runtime.Composable

// Picks the page for the current state.
@Composable
fun TodayScreen(
    state: TodayUiState,
    onRetry: () -> Unit,
    onReadYesterday: (Boolean) -> Unit,
) {
    when (state) {
        TodayUiState.Loading -> LoadingPage()
        is TodayUiState.Ready ->
            DevotionalPage(state.devotional, state.settings.textSize.toInt(), state.partOfDay)
        is TodayUiState.Empty -> {
            val yesterday = state.yesterday
            if (yesterday != null && state.readingYesterday) {
                BackHandler { onReadYesterday(false) }
                DevotionalPage(yesterday, state.settings.textSize.toInt(), state.partOfDay)
            } else {
                EmptyPage(
                    partOfDay = state.partOfDay,
                    date = state.date,
                    onReadYesterday = if (yesterday != null) ({ onReadYesterday(true) }) else null,
                )
            }
        }
        is TodayUiState.Error -> ErrorPage(state.partOfDay, state.date, onRetry)
    }
}
