package org.godsembassy.selah.past

import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.asPaddingValues
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBars
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.lazy.rememberLazyListState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.derivedStateOf
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.semantics.clearAndSetSemantics
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.max
import java.time.LocalDate
import org.godsembassy.selah.R
import org.godsembassy.selah.today.ErrorCard
import org.godsembassy.selah.today.short
import org.godsembassy.selah.today.writtenDate
import org.godsembassy.selah.today.writtenMonth
import org.godsembassy.selah.ui.BarButton
import org.godsembassy.selah.ui.TopBar
import org.godsembassy.selah.ui.theme.DayNumberStyle
import org.godsembassy.selah.ui.theme.Dimens
import org.godsembassy.selah.ui.theme.SelahTheme
import org.godsembassy.selah.ui.theme.WeekdayStyle
import uniffi.selah_core.Summary

// Every opened devotional, newest first. The big title moves into the bar as the list scrolls.
@Composable
fun PastScreen(
    state: PastUiState,
    onRetry: () -> Unit,
    onOpenDay: (String) -> Unit,
    onOpenCalendar: () -> Unit,
    modifier: Modifier = Modifier,
) {
    val list = rememberLazyListState()
    val shrinkAt = with(LocalDensity.current) { Dimens.titleShrinks.roundToPx() }
    val scrolled by remember(shrinkAt) {
        derivedStateOf { list.firstVisibleItemIndex > 0 || list.firstVisibleItemScrollOffset > shrinkAt }
    }
    val statusBar = WindowInsets.statusBars.asPaddingValues().calculateTopPadding()
    Box(modifier.fillMaxSize().background(MaterialTheme.colorScheme.background)) {
        LazyColumn(
            state = list,
            contentPadding = PaddingValues(
                start = Dimens.sideMargin,
                end = Dimens.sideMargin,
                top = statusBar + Dimens.topBarHeight,
                bottom = Dimens.grid * 3,
            ),
            verticalArrangement = Arrangement.spacedBy(Dimens.rowGap),
            modifier = Modifier.fillMaxSize(),
        ) {
            item(key = "title") { PastTitle() }
            when (state) {
                PastUiState.Loading -> item {
                    Box(Modifier.fillMaxWidth(), contentAlignment = Alignment.Center) {
                        CircularProgressIndicator()
                    }
                }
                PastUiState.Error -> item { ErrorCard(onRetry) }
                is PastUiState.Ready -> {
                    state.opened.byMonth().forEach { month ->
                        item(key = "${month.month}") { MonthHeading(writtenMonth(month.month)) }
                        items(month.devotionals, key = { it.date }) { devotional ->
                            PastRow(
                                devotional = devotional,
                                isToday = devotional.date == state.opened.today.toString(),
                                onClick = { onOpenDay(devotional.date) },
                            )
                        }
                    }
                    item(key = "saved") { SavedNote(state.opened.devotionals.size) }
                }
            }
        }
        TopBar(
            title = stringResource(R.string.tab_past),
            titleStyle = MaterialTheme.typography.titleLarge,
            scrolled = scrolled,
            end = {
                if (state is PastUiState.Ready) {
                    BarButton(R.drawable.ic_calendar, stringResource(R.string.choose_date), onOpenCalendar)
                }
            },
        )
    }
}

@Composable
private fun PastTitle() {
    Column {
        Text(
            text = stringResource(R.string.tab_past),
            style = MaterialTheme.typography.headlineLarge,
            color = MaterialTheme.colorScheme.onBackground,
            modifier = Modifier.semantics { heading() },
        )
        Text(
            text = stringResource(R.string.past_intro),
            style = MaterialTheme.typography.bodyMedium,
            color = MaterialTheme.colorScheme.onSurfaceVariant,
        )
    }
}

@Composable
private fun MonthHeading(text: String) {
    Text(
        text = text,
        style = MaterialTheme.typography.bodyMedium.copy(fontWeight = FontWeight.Bold),
        color = MaterialTheme.colorScheme.onBackground,
        modifier = Modifier.padding(top = Dimens.rowGap).semantics { heading() },
    )
}

@Composable
private fun PastRow(devotional: Summary, isToday: Boolean, onClick: () -> Unit) {
    val shape = MaterialTheme.shapes.large
    // With large text the badge moves under the title, which leaves the title more room.
    val badgeBelow = LocalDensity.current.fontScale > 1.3f
    val written = writtenDate(devotional.date)
    val spokenDate = if (isToday) stringResource(R.string.today_date, written) else written
    Row(
        Modifier
            .fillMaxWidth()
            .shadow(Dimens.cardShadow, shape, spotColor = MaterialTheme.colorScheme.outline)
            .clip(shape)
            .background(MaterialTheme.colorScheme.surface)
            .clickable(role = Role.Button, onClick = onClick)
            .heightIn(min = Dimens.rowHeight)
            .padding(Dimens.itemGap),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(Dimens.listGap),
    ) {
        DayCircle(LocalDate.parse(devotional.date), isToday, spokenDate)
        Column(Modifier.weight(1f)) {
            Text(
                text = devotional.title,
                style = MaterialTheme.typography.labelLarge,
                color = MaterialTheme.colorScheme.onSurface,
            )
            Text(
                text = devotional.reference,
                style = MaterialTheme.typography.bodySmall,
                color = MaterialTheme.colorScheme.onSurfaceVariant,
            )
            if (isToday && badgeBelow) TodayBadge(Modifier.padding(top = Dimens.grid / 2))
        }
        if (!isToday) {
            Icon(
                painterResource(R.drawable.ic_chevron),
                contentDescription = null,
                tint = MaterialTheme.colorScheme.outline,
                modifier = Modifier.size(Dimens.listGap),
            )
        } else if (!badgeBelow) {
            TodayBadge()
        }
    }
}

@Composable
private fun DayCircle(date: LocalDate, isToday: Boolean, spoken: String) {
    val colors = SelahTheme.colors
    // Grows with the phone's font size, so the day always fits.
    val size = with(LocalDensity.current) {
        max(Dimens.dayCircle, (WeekdayStyle.lineHeight.toDp() + DayNumberStyle.lineHeight.toDp()) * 1.4f)
    }
    Column(
        Modifier
            .size(size)
            .background(if (isToday) colors.sunGold else colors.dayTint, CircleShape)
            .clearAndSetSemantics { contentDescription = spoken },
        verticalArrangement = Arrangement.Center,
        horizontalAlignment = Alignment.CenterHorizontally,
    ) {
        Text(
            text = date.dayOfWeek.short(),
            style = WeekdayStyle,
            color = if (isToday) colors.onSunGold else MaterialTheme.colorScheme.onSurfaceVariant,
        )
        Text(
            text = "${date.dayOfMonth}",
            style = DayNumberStyle,
            color = if (isToday) colors.onSunGold else MaterialTheme.colorScheme.onSurface,
        )
    }
}

@Composable
private fun TodayBadge(modifier: Modifier = Modifier) {
    Text(
        text = stringResource(R.string.today_badge),
        style = MaterialTheme.typography.labelSmall,
        color = SelahTheme.colors.onSunGold,
        modifier = modifier
            .background(SelahTheme.colors.sunGold, CircleShape)
            .padding(horizontal = Dimens.rowGap, vertical = Dimens.grid / 2)
            .clearAndSetSemantics {}, // the day circle already says today
    )
}

// The count covers opened devotionals only. With one it would read oddly, so it waits for two.
@Composable
private fun SavedNote(count: Int) {
    if (count == 1) return
    Row(
        Modifier.fillMaxWidth().padding(top = Dimens.itemGap),
        horizontalArrangement = Arrangement.spacedBy(Dimens.grid, Alignment.CenterHorizontally),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        if (count > 0) {
            Icon(
                painterResource(R.drawable.ic_check),
                contentDescription = null,
                tint = SelahTheme.colors.doneTick,
                modifier = Modifier.size(Dimens.grid * 2),
            )
        }
        Text(
            text = if (count > 0) stringResource(R.string.past_saved, count) else stringResource(R.string.past_empty),
            style = MaterialTheme.typography.bodySmall,
            color = MaterialTheme.colorScheme.onSurfaceVariant,
            textAlign = TextAlign.Center,
            modifier = Modifier.weight(1f, fill = false),
        )
    }
}
