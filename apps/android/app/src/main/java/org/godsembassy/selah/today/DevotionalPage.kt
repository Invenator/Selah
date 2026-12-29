package org.godsembassy.selah.today

import android.content.res.Configuration
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ColumnScope
import androidx.compose.foundation.layout.ExperimentalLayoutApi
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.statusBars
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.windowInsetsTopHeight
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.derivedStateOf
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.tooling.preview.Preview
import java.time.LocalDate
import org.godsembassy.selah.R
import org.godsembassy.selah.past.OpenedDays
import org.godsembassy.selah.past.WeekStrip
import org.godsembassy.selah.past.week
import org.godsembassy.selah.ui.BarButton
import org.godsembassy.selah.ui.ShareButton
import org.godsembassy.selah.ui.TextSizeButton
import org.godsembassy.selah.ui.theme.DayNumberStyle
import org.godsembassy.selah.ui.theme.Dimens
import org.godsembassy.selah.ui.theme.SelahTheme
import org.godsembassy.selah.ui.theme.readingStyles
import uniffi.selah_core.Block
import uniffi.selah_core.BlockKind
import uniffi.selah_core.Devotional
import uniffi.selah_core.KeyVerse
import uniffi.selah_core.Reading
import uniffi.selah_core.Span

// What sits above every Today page: the time of day, the date and the week.
data class TodayHeader(
    val partOfDay: PartOfDay,
    val week: OpenedDays,
    val onPickDay: (LocalDate) -> Unit,
    val onOpenCalendar: () -> Unit,
    val onOpenText: () -> Unit,
    val onOpenShare: (() -> Unit)?,
)

// Today's devotional on one scrolling page. It only draws what it is given.
@Composable
fun DevotionalPage(
    devotional: Devotional,
    textSize: Int,
    header: TodayHeader,
    modifier: Modifier = Modifier,
) {
    SkyPage(header, devotional.date, modifier) {
        DevotionalContent(devotional, textSize)
        Spacer(Modifier.height(Dimens.grid * 4))
        PageFooter()
    }
}

// Title to author. Today and the Reader both show this, so they always match.
@Composable
fun ColumnScope.DevotionalContent(devotional: Devotional, textSize: Int) {
    val styles = remember(textSize) { readingStyles(textSize) }
    TitleSection(devotional)
    Spacer(Modifier.height(Dimens.cardPadding))
    KeyVerseCard(devotional.keyVerse, styles)
    Spacer(Modifier.height(Dimens.grid * 3))
    BodySection(devotional.body, styles)
    Spacer(Modifier.height(Dimens.grid * 4))
    ReadingsSection(devotional.readings)
    Spacer(Modifier.height(Dimens.sectionGap))
    PrayerCard(devotional.prayerPoints, styles)
    Spacer(Modifier.height(Dimens.grid * 5))
    BlessingPanel(devotional.blessing, devotional.author, styles)
}

// The scrolling page every Today state shares: sky, sun, greeting, date and week, then the content.
@Composable
fun SkyPage(
    header: TodayHeader,
    date: String,
    modifier: Modifier = Modifier,
    content: @Composable ColumnScope.() -> Unit,
) {
    val scroll = rememberScrollState()
    val scrolled by remember { derivedStateOf { scroll.value > 0 } }
    val barOpacity by animateFloatAsState(if (scrolled) 1f else 0f, label = "status bar")
    Box(modifier.fillMaxSize().background(MaterialTheme.colorScheme.background)) {
        Box(Modifier.fillMaxSize().verticalScroll(scroll)) {
            Sky(header.partOfDay)
            Column(Modifier.statusBarsPadding().navigationBarsPadding()) {
                NameRow(header)
                Column(Modifier.padding(horizontal = Dimens.sideMargin)) {
                    Spacer(Modifier.height(Dimens.headerTop - Dimens.touchTarget))
                    Greeting(header.partOfDay)
                    Spacer(Modifier.height(Dimens.lineGap))
                    Text(
                        text = writtenDate(date),
                        style = MaterialTheme.typography.labelMedium,
                        color = SelahTheme.colors.headerMuted,
                    )
                    // The strip rises over the sky, so the evening sun sets behind it.
                    Spacer(Modifier.height(Dimens.headerBottom - Dimens.weekLift))
                    WeekStrip(header.week.week(), header.onPickDay)
                    Spacer(Modifier.height(Dimens.grid * 3))
                    content()
                    Spacer(Modifier.height(Dimens.grid * 3))
                }
            }
        }
        // Once the page scrolls, a strip keeps the text from running under the clock.
        Spacer(
            Modifier
                .fillMaxWidth()
                .windowInsetsTopHeight(WindowInsets.statusBars)
                .graphicsLayer { alpha = barOpacity }
                .background(MaterialTheme.colorScheme.surfaceContainer),
        )
    }
}

@OptIn(ExperimentalLayoutApi::class)
@Composable
private fun NameRow(header: TodayHeader) {
    Row(
        Modifier.padding(start = Dimens.sideMargin, end = Dimens.barEdge),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        // One line only: when large text leaves no room, the church's name gives way.
        FlowRow(
            Modifier.weight(1f),
            horizontalArrangement = Arrangement.spacedBy(Dimens.grid),
            maxLines = 1,
        ) {
            Text(
                text = stringResource(R.string.app_name),
                style = DayNumberStyle,
                color = MaterialTheme.colorScheme.onBackground,
                modifier = Modifier.alignByBaseline(),
            )
            Text(
                text = stringResource(R.string.church_name),
                style = MaterialTheme.typography.bodySmall.copy(fontWeight = FontWeight.Bold),
                color = SelahTheme.colors.headerMuted,
                modifier = Modifier.alignByBaseline(),
            )
        }
        BarButton(R.drawable.ic_calendar, stringResource(R.string.choose_date), header.onOpenCalendar)
        TextSizeButton(header.onOpenText)
        header.onOpenShare?.let { ShareButton(it) }
    }
}

@Preview(name = "Dawn", heightDp = 1800)
@Preview(name = "Dusk", heightDp = 1800, uiMode = Configuration.UI_MODE_NIGHT_YES)
@Preview(name = "Large font", heightDp = 3200, fontScale = 2f)
@Composable
private fun DevotionalPagePreview() {
    fun text(value: String, bold: Boolean = false, italic: Boolean = false) = Span(value, bold, italic)
    SelahTheme {
        DevotionalPage(
            devotional = Devotional(
                date = "2026-12-18",
                title = "Sample title",
                series = "Sample series",
                author = "Sample author",
                keyVerse = KeyVerse("Joshua 1:1-2", "NKJV", "Sample key verse, long enough to run on to a second line."),
                body = listOf(
                    Block(BlockKind.Paragraph, listOf(text("A sample paragraph with "), text("bold", bold = true), text(" and "), text("italic", italic = true), text(" words."))),
                    Block(BlockKind.Heading, listOf(text("Sample heading"))),
                    Block(BlockKind.Numbered(1u), listOf(text("First.", bold = true), text(" A numbered item that runs on to a second line."))),
                    Block(BlockKind.Bullet, listOf(text("A bullet item."))),
                    Block(BlockKind.Quote, listOf(text("A sample quote."))),
                ),
                blessing = "A sample blessing.",
                prayerPoints = listOf("First prayer point", "Second prayer point"),
                readings = listOf(Reading("Genesis", 13u), Reading("Joshua", 1u), Reading("Mark", 4u)),
            ),
            textSize = 2,
            header = TodayHeader(PartOfDay.Morning, OpenedDays(LocalDate.of(2026, 12, 18)), {}, {}, {}, {}),
        )
    }
}
