package org.godsembassy.selah.today

import androidx.compose.runtime.Composable
import java.time.LocalDate
import org.godsembassy.selah.past.OpenedDays

// Picks the page for the current state. `opened` is null until the past devotionals have loaded.
@Composable
fun TodayScreen(
    state: TodayUiState,
    opened: OpenedDays?,
    textSize: Int,
    onRetry: () -> Unit,
    onOpenDay: (String) -> Unit,
    onOpenCalendar: () -> Unit,
    onOpenText: () -> Unit,
    onOpenShare: () -> Unit,
    onReadPast: () -> Unit,
) {
    fun header(partOfDay: PartOfDay, date: String) = TodayHeader(
        partOfDay = partOfDay,
        week = opened ?: OpenedDays(LocalDate.parse(date)),
        onPickDay = { onOpenDay(it.toString()) },
        onOpenCalendar = onOpenCalendar,
        onOpenText = onOpenText,
        // Nothing to share until there is a devotional.
        onOpenShare = onOpenShare.takeIf { state is TodayUiState.Ready },
    )
    when (state) {
        TodayUiState.Loading -> LoadingPage()
        is TodayUiState.Ready -> DevotionalPage(
            devotional = state.devotional,
            textSize = textSize,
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
