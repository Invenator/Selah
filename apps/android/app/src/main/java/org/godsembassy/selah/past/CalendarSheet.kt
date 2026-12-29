package org.godsembassy.selah.past

import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.ModalBottomSheet
import androidx.compose.material3.Text
import androidx.compose.material3.rememberModalBottomSheetState
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.rotate
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.LiveRegionMode
import androidx.compose.ui.semantics.clearAndSetSemantics
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.liveRegion
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.style.TextAlign
import java.time.LocalDate
import java.time.YearMonth
import org.godsembassy.selah.R
import org.godsembassy.selah.today.letter
import org.godsembassy.selah.today.writtenMonth
import org.godsembassy.selah.ui.theme.Dimens

// A month to pick a day from. It never turns past this month, and turns back only as far
// as the first devotional.
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun CalendarSheet(opened: OpenedDays, onPick: (LocalDate) -> Unit, onClose: () -> Unit) {
    val thisMonth = YearMonth.from(opened.today)
    var month by rememberSaveable { mutableStateOf(thisMonth) }
    ModalBottomSheet(
        onDismissRequest = onClose,
        sheetState = rememberModalBottomSheetState(skipPartiallyExpanded = true),
    ) {
        Column(
            Modifier
                .verticalScroll(rememberScrollState())
                .padding(horizontal = Dimens.sideMargin)
                .padding(bottom = Dimens.grid * 3),
        ) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                Text(
                    text = writtenMonth(month),
                    style = MaterialTheme.typography.titleLarge,
                    color = MaterialTheme.colorScheme.onSurface,
                    modifier = Modifier.weight(1f).semantics {
                        heading()
                        liveRegion = LiveRegionMode.Polite // TalkBack reads the new month
                    },
                )
                // The arrows only appear when there is another month to show.
                if (opened.firstMonth < thisMonth) {
                    TurnButton(forward = false, enabled = month > opened.firstMonth) { month = month.minusMonths(1) }
                    TurnButton(forward = true, enabled = month < thisMonth) { month = month.plusMonths(1) }
                }
            }
            Spacer(Modifier.height(Dimens.listGap))
            val weeks = opened.weeksOf(month)
            WeekdayLetters()
            weeks.forEach { week ->
                Row(Modifier.fillMaxWidth()) {
                    week.forEach { day ->
                        if (day == null) Spacer(Modifier.weight(1f)) else CalendarCell(day, onPick, Modifier.weight(1f))
                    }
                }
            }
            Spacer(Modifier.height(Dimens.grid))
            Text(
                text = stringResource(R.string.calendar_note),
                style = MaterialTheme.typography.bodySmall,
                color = MaterialTheme.colorScheme.onSurfaceVariant,
            )
        }
    }
}

@Composable
private fun TurnButton(forward: Boolean, enabled: Boolean, onClick: () -> Unit) {
    IconButton(onClick, enabled = enabled) {
        Icon(
            painterResource(R.drawable.ic_chevron),
            contentDescription = stringResource(if (forward) R.string.next_month else R.string.previous_month),
            modifier = Modifier.rotate(if (forward) 0f else 180f),
        )
    }
}

// Each day already says its own weekday, so TalkBack skips the letters.
@Composable
private fun WeekdayLetters() {
    Row(Modifier.fillMaxWidth().padding(bottom = Dimens.lineGap).clearAndSetSemantics {}) {
        val sunday = LocalDate.of(2026, 1, 4)
        repeat(7) {
            Text(
                text = sunday.plusDays(it.toLong()).dayOfWeek.letter(),
                style = MaterialTheme.typography.labelSmall,
                color = MaterialTheme.colorScheme.onSurfaceVariant,
                textAlign = TextAlign.Center,
                modifier = Modifier.weight(1f),
            )
        }
    }
}
