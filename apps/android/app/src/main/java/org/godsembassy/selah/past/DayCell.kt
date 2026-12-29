package org.godsembassy.selah.past

import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.text.TextAutoSize
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.material3.VerticalDivider
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.alpha
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.drawBehind
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.disabled
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.sp
import java.time.LocalDate
import org.godsembassy.selah.R
import org.godsembassy.selah.today.letter
import org.godsembassy.selah.today.writtenDate
import org.godsembassy.selah.ui.BarButton
import org.godsembassy.selah.ui.theme.Dimens
import org.godsembassy.selah.ui.theme.SelahTheme

// Sunday to Saturday, with today in gold, and the button for the calendar.
// Sits on Today, over the edge of the sky.
@Composable
fun WeekStrip(
    week: List<CalendarDay>,
    onPick: (LocalDate) -> Unit,
    onOpenCalendar: () -> Unit,
    modifier: Modifier = Modifier,
) {
    val shape = MaterialTheme.shapes.large
    val name = stringResource(R.string.this_week)
    Row(
        modifier
            .fillMaxWidth()
            .shadow(Dimens.cardShadow, shape, spotColor = MaterialTheme.colorScheme.outline)
            .background(MaterialTheme.colorScheme.surface, shape)
            .padding(horizontal = Dimens.grid / 2, vertical = Dimens.grid),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Row(Modifier.weight(1f).semantics { contentDescription = name }) {
            week.forEach { day -> WeekDay(day, onPick, Modifier.weight(1f)) }
        }
        VerticalDivider(
            Modifier.height(Dimens.weekDivider),
            color = MaterialTheme.colorScheme.outlineVariant,
        )
        BarButton(
            icon = R.drawable.ic_calendar,
            label = stringResource(R.string.choose_date),
            onClick = onOpenCalendar,
            tint = MaterialTheme.colorScheme.primary,
        )
    }
}

@Composable
private fun WeekDay(day: CalendarDay, onPick: (LocalDate) -> Unit, modifier: Modifier = Modifier) {
    Column(
        modifier
            // Today's ring can be wider than its share of the strip, so it isn't clipped.
            .then(if (day.isToday) Modifier else Modifier.clip(MaterialTheme.shapes.medium))
            // Today is already on the page, so only the other days open.
            .pickable(day, enabled = day.canOpen && !day.isToday, onPick)
            .heightIn(min = Dimens.weekHeight)
            .padding(vertical = Dimens.dayGlow), // room for the ring around today
        verticalArrangement = Arrangement.spacedBy(Dimens.grid / 2, Alignment.CenterVertically),
        horizontalAlignment = Alignment.CenterHorizontally,
    ) {
        Text(
            text = day.date.dayOfWeek.letter(),
            style = MaterialTheme.typography.labelSmall,
            color = MaterialTheme.colorScheme.onSurfaceVariant,
        )
        DayNumber(day, Dimens.weekDay)
    }
}

// One day in the calendar, with a dot when there is a devotional to open.
@Composable
fun CalendarCell(day: CalendarDay, onPick: (LocalDate) -> Unit, modifier: Modifier = Modifier) {
    Box(
        modifier
            .heightIn(min = Dimens.calendarRow)
            .clip(CircleShape)
            .pickable(day, enabled = day.canOpen, onPick),
        contentAlignment = Alignment.Center,
    ) {
        DayNumber(day, Dimens.touchTarget)
        if (day.canOpen && !day.isToday) {
            Spacer(
                Modifier
                    .align(Alignment.BottomCenter)
                    .offset(y = -Dimens.grid)
                    .size(Dimens.dayDot)
                    .background(MaterialTheme.colorScheme.primary, CircleShape),
            )
        }
    }
}

@Composable
private fun DayNumber(day: CalendarDay, size: Dp) {
    val gold = SelahTheme.colors.sunGold
    val glow = with(LocalDensity.current) { Dimens.dayGlow.toPx() }
    val circle = if (day.isToday) {
        Modifier.drawBehind {
            drawCircle(gold.copy(alpha = 0.22f), this.size.minDimension / 2 + glow)
            drawCircle(gold)
        }
    } else {
        Modifier
    }
    Box(Modifier.size(size).then(circle), contentAlignment = Alignment.Center) {
        Text(
            text = "${day.date.dayOfMonth}",
            modifier = Modifier.padding(horizontal = Dimens.numberGap),
            style = MaterialTheme.typography.labelLarge,
            color = if (day.isToday) SelahTheme.colors.onSunGold else MaterialTheme.colorScheme.onSurface,
            // On a narrow phone with large text, "28" is wider than its day. It shrinks to fit,
            // because a second line would be cut off and leave only the "2".
            maxLines = 1,
            autoSize = TextAutoSize.StepBased(
                minFontSize = SMALLEST_NUMBER,
                maxFontSize = MaterialTheme.typography.labelLarge.fontSize,
            ),
        )
    }
}

// Every day that can't be opened looks and reads the same, whatever the reason.
@Composable
private fun Modifier.pickable(day: CalendarDay, enabled: Boolean, onPick: (LocalDate) -> Unit): Modifier {
    val written = writtenDate(day.date.toString())
    val label = if (day.isToday) stringResource(R.string.today_date, written) else written
    return this
        .alpha(if (day.canOpen || day.isToday) 1f else UNAVAILABLE)
        .then(if (enabled) Modifier.clickable(role = Role.Button) { onPick(day.date) } else Modifier)
        .semantics(mergeDescendants = true) {
            contentDescription = label
            if (!enabled && !day.isToday) disabled()
        }
}

private const val UNAVAILABLE = 0.4f
private val SMALLEST_NUMBER = 9.sp
