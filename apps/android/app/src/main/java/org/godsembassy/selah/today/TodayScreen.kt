package org.godsembassy.selah.today

import androidx.compose.runtime.Composable
import java.time.LocalDate
import org.godsembassy.selah.past.OpenedDays

// Picks the page for the current state. `opened` is null until the past devotionals have loaded.
@Composable
fun TodayScreen(
    state: TodayUiState,
    opened: OpenedDays?,
    onRetry: () -> Unit,
    onOpenDay: (String) -> Unit,
    onOpenCalendar: () -> Unit,
    onReadPast: () -> Unit,
) {
    fun header(partOfDay: PartOfDay, date: String) = TodayHeader(
        partOfDay = partOfDay,
        week = opened ?: OpenedDays(LocalDate.parse(date)),
        onPickDay = { onOpenDay(it.toString()) },
        onOpenCalendar = onOpenCalendar,
    )
    when (state) {
        TodayUiState.Loading -> LoadingPage()
        is TodayUiState.Ready -> DevotionalPage(
            devotional = state.devotional,
            textSize = state.settings.textSize.toInt(),
            header = header(state.partOfDay, state.devotional.date),
        )
        is TodayUiState.Empty -> EmptyPage(
            header = header(state.partOfDay, state.date),
            date = state.date,
            onReadYesterday = state.yesterday?.let { { onOpenDay(it) } },
        )
        is TodayUiState.Error -> ErrorPage(
            header = header(state.partOfDay, state.date),
            date = state.date,
            onRetry = onRetry,
            onReadPast = onReadPast,
        )
    }
}
