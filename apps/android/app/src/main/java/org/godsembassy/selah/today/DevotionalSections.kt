package org.godsembassy.selah.today

import androidx.annotation.DrawableRes
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ColumnScope
import androidx.compose.foundation.layout.ExperimentalLayoutApi
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.IntrinsicSize
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.drawBehind
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.AnnotatedString
import androidx.compose.ui.text.SpanStyle
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.buildAnnotatedString
import androidx.compose.ui.text.font.FontStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.withStyle
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.max
import org.godsembassy.selah.R
import org.godsembassy.selah.ui.theme.AuthorStyle
import org.godsembassy.selah.ui.theme.Dimens
import org.godsembassy.selah.ui.theme.ReadingStyles
import org.godsembassy.selah.ui.theme.SelahTheme
import uniffi.selah_core.Block
import uniffi.selah_core.BlockKind
import uniffi.selah_core.Devotional
import uniffi.selah_core.KeyVerse
import uniffi.selah_core.Reading
import uniffi.selah_core.Span

// The parts of a devotional page, top to bottom. The Reader uses the same ones.

@Composable
fun TitleSection(devotional: Devotional, modifier: Modifier = Modifier) {
    Column(modifier, verticalArrangement = Arrangement.spacedBy(Dimens.lineGap)) {
        Text(
            text = devotional.title,
            style = MaterialTheme.typography.headlineMedium,
            color = MaterialTheme.colorScheme.onBackground,
            modifier = Modifier.semantics { heading() },
        )
        Text(
            text = devotional.series,
            style = MaterialTheme.typography.labelMedium.copy(fontWeight = FontWeight.Normal),
            color = SelahTheme.colors.headerMuted,
        )
    }
}

@Composable
fun KeyVerseCard(verse: KeyVerse, styles: ReadingStyles, modifier: Modifier = Modifier) {
    Column(
        modifier
            .fillMaxWidth()
            .background(MaterialTheme.colorScheme.surfaceVariant, MaterialTheme.shapes.large)
            .padding(Dimens.cardPadding),
        verticalArrangement = Arrangement.spacedBy(Dimens.itemGap),
    ) {
        IconHeading(
            icon = R.drawable.ic_quote,
            text = stringResource(R.string.key_verse),
            style = MaterialTheme.typography.labelMedium,
            color = MaterialTheme.colorScheme.onSurfaceVariant,
        )
        Text(verse.text, style = styles.keyVerse, color = MaterialTheme.colorScheme.onSurface)
        Text(
            text = "${verse.reference} · ${verse.translation}",
            style = MaterialTheme.typography.labelMedium,
            color = MaterialTheme.colorScheme.primary,
        )
    }
}

@Composable
fun BodySection(blocks: List<Block>, styles: ReadingStyles, modifier: Modifier = Modifier) {
    Column(modifier.fillMaxWidth()) {
        blocks.forEachIndexed { index, block ->
            if (index > 0) {
                val inList = block.kind is BlockKind.Numbered || block.kind is BlockKind.Bullet
                Spacer(Modifier.height(if (inList) Dimens.listGap else Dimens.paragraphGap))
            }
            BodyBlock(block, styles)
        }
    }
}

@Composable
private fun BodyBlock(block: Block, styles: ReadingStyles) {
    val text = block.spans.toAnnotatedString()
    val ink = MaterialTheme.colorScheme.onBackground
    when (val kind = block.kind) {
        is BlockKind.Paragraph -> Text(text, style = styles.body, color = ink)
        is BlockKind.Heading -> Text(
            text,
            style = styles.heading,
            color = ink,
            modifier = Modifier.semantics { heading() },
        )
        is BlockKind.Numbered -> ListItem("${kind.number}.", text, styles)
        is BlockKind.Bullet -> ListItem("•", text, styles)
        is BlockKind.Quote -> Row(
            Modifier.height(IntrinsicSize.Min),
            horizontalArrangement = Arrangement.spacedBy(Dimens.itemGap),
        ) {
            Spacer(
                Modifier
                    .width(Dimens.quoteBar)
                    .fillMaxHeight()
                    .background(MaterialTheme.colorScheme.primary, CircleShape),
            )
            Text(text, style = styles.body.copy(fontStyle = FontStyle.Italic), color = ink)
        }
    }
}

@Composable
private fun ListItem(marker: String, text: AnnotatedString, styles: ReadingStyles) {
    Row(horizontalArrangement = Arrangement.spacedBy(Dimens.itemGap)) {
        Text(
            text = marker,
            style = styles.number,
            color = MaterialTheme.colorScheme.primary,
            modifier = Modifier.widthIn(min = Dimens.paragraphGap),
        )
        Text(text, style = styles.body, color = MaterialTheme.colorScheme.onBackground)
    }
}

@OptIn(ExperimentalLayoutApi::class)
@Composable
fun ReadingsSection(readings: List<Reading>, modifier: Modifier = Modifier) {
    Column(modifier, verticalArrangement = Arrangement.spacedBy(Dimens.itemGap)) {
        Text(
            text = stringResource(R.string.readings),
            style = MaterialTheme.typography.bodyMedium.copy(fontWeight = FontWeight.Bold),
            color = MaterialTheme.colorScheme.onBackground,
            modifier = Modifier.semantics { heading() },
        )
        FlowRow(
            horizontalArrangement = Arrangement.spacedBy(Dimens.grid),
            verticalArrangement = Arrangement.spacedBy(Dimens.grid),
        ) {
            readings.forEach { ReadingChip(it) }
        }
        Text(
            text = stringResource(R.string.readings_note),
            style = MaterialTheme.typography.bodySmall,
            color = MaterialTheme.colorScheme.onSurfaceVariant,
        )
    }
}

@Composable
private fun ReadingChip(reading: Reading) {
    Row(
        Modifier
            .heightIn(min = Dimens.chipHeight)
            .background(MaterialTheme.colorScheme.surfaceVariant, CircleShape)
            .padding(start = Dimens.itemGap, end = Dimens.grid * 2),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(Dimens.grid),
    ) {
        Icon(
            painterResource(R.drawable.ic_book),
            contentDescription = null,
            tint = MaterialTheme.colorScheme.primary,
            modifier = Modifier.size(Dimens.grid * 2),
        )
        Text(
            text = "${reading.book} ${reading.chapter}",
            style = MaterialTheme.typography.bodyMedium.copy(fontWeight = FontWeight.Bold),
            color = MaterialTheme.colorScheme.onSurface,
        )
    }
}

@Composable
fun PrayerCard(points: List<String>, styles: ReadingStyles, modifier: Modifier = Modifier) {
    val shape = MaterialTheme.shapes.large
    Column(
        modifier
            .fillMaxWidth()
            .shadow(Dimens.cardShadow, shape, spotColor = MaterialTheme.colorScheme.outline)
            .background(MaterialTheme.colorScheme.surface, shape)
            .padding(Dimens.cardPadding),
        verticalArrangement = Arrangement.spacedBy(Dimens.listGap),
    ) {
        IconHeading(
            icon = R.drawable.ic_candle,
            text = stringResource(R.string.prayer),
            style = MaterialTheme.typography.bodyMedium.copy(fontWeight = FontWeight.Bold),
            color = MaterialTheme.colorScheme.onSurface,
        )
        points.forEachIndexed { index, point -> PrayerPoint(index + 1, point, styles) }
    }
}

@Composable
private fun PrayerPoint(number: Int, text: String, styles: ReadingStyles) {
    val numberStyle = MaterialTheme.typography.bodySmall.copy(fontWeight = FontWeight.Bold)
    // The badge grows with the phone's font size, and lines up with the first line of text.
    val badge: Dp
    val line: Dp
    with(LocalDensity.current) {
        badge = max(Dimens.badgeSize, numberStyle.fontSize.toDp() * 1.7f)
        line = styles.body.fontSize.toDp() * styles.body.lineHeight.value
    }
    val none = Dimens.grid * 0
    Row(horizontalArrangement = Arrangement.spacedBy(Dimens.itemGap)) {
        Box(
            Modifier
                .padding(top = max(none, (line - badge) / 2))
                .size(badge)
                .background(MaterialTheme.colorScheme.primary.copy(alpha = 0.12f), CircleShape),
            contentAlignment = Alignment.Center,
        ) {
            Text("$number", style = numberStyle, color = MaterialTheme.colorScheme.primary)
        }
        Text(
            text = text,
            style = styles.body,
            color = MaterialTheme.colorScheme.onSurface,
            modifier = Modifier.padding(top = max(none, (badge - line) / 2)),
        )
    }
}

@Composable
fun BlessingPanel(
    blessing: String,
    author: String,
    styles: ReadingStyles,
    modifier: Modifier = Modifier,
) {
    CenteredColumn(
        modifier
            .background(MaterialTheme.colorScheme.surfaceVariant, MaterialTheme.shapes.large)
            .padding(horizontal = Dimens.grid * 3, vertical = Dimens.sectionGap),
    ) {
        SunDot()
        Spacer(Modifier.height(Dimens.itemGap))
        // Some devotionals have no blessing. Those show only the author.
        if (blessing.isNotBlank()) {
            Text(
                text = stringResource(R.string.blessing),
                style = MaterialTheme.typography.labelMedium,
                color = SelahTheme.colors.headerMuted,
            )
            Spacer(Modifier.height(Dimens.grid))
            Text(
                text = blessing,
                style = styles.blessing,
                color = MaterialTheme.colorScheme.onSurface,
                textAlign = TextAlign.Center,
            )
            Spacer(Modifier.height(Dimens.cardPadding))
        }
        Text(author, style = AuthorStyle, color = MaterialTheme.colorScheme.onSurface)
        Text(
            text = stringResource(R.string.church_name),
            style = MaterialTheme.typography.labelMedium.copy(fontWeight = FontWeight.Normal),
            color = SelahTheme.colors.headerMuted,
        )
    }
}

@Composable
private fun SunDot() {
    val gold = SelahTheme.colors.sunGold
    Box(
        Modifier
            .size(Dimens.sunGlow)
            .drawBehind {
                // Drawn a little past its own box, so the edge of the glow stays soft.
                val glow = size.minDimension * 0.8f
                drawCircle(
                    Brush.radialGradient(listOf(gold.copy(alpha = 0.4f), Color.Transparent), radius = glow),
                    radius = glow,
                )
            },
        contentAlignment = Alignment.Center,
    ) {
        Spacer(Modifier.size(Dimens.sunDot).background(gold, CircleShape))
    }
}

@Composable
fun PageFooter(modifier: Modifier = Modifier) {
    CenteredColumn(modifier) {
        Text(
            text = stringResource(R.string.saved_on_phone),
            style = MaterialTheme.typography.bodySmall,
            color = MaterialTheme.colorScheme.onSurfaceVariant,
            textAlign = TextAlign.Center,
        )
        Spacer(Modifier.height(Dimens.grid * 4))
        AppSignature()
    }
}

// The app's name and tagline, at the bottom of Today and Settings.
@Composable
fun AppSignature(modifier: Modifier = Modifier) {
    CenteredColumn(modifier) {
        Text(
            text = stringResource(R.string.app_name),
            style = MaterialTheme.typography.titleLarge,
            color = MaterialTheme.colorScheme.onBackground,
        )
        Text(
            text = stringResource(R.string.app_tagline),
            style = MaterialTheme.typography.bodySmall,
            color = MaterialTheme.colorScheme.onSurfaceVariant,
            textAlign = TextAlign.Center,
        )
    }
}

@Composable
private fun CenteredColumn(modifier: Modifier, content: @Composable ColumnScope.() -> Unit) {
    Column(
        modifier.fillMaxWidth(),
        horizontalAlignment = Alignment.CenterHorizontally,
        content = content,
    )
}

@Composable
private fun IconHeading(@DrawableRes icon: Int, text: String, style: TextStyle, color: Color) {
    Row(
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(Dimens.grid),
    ) {
        Icon(
            painterResource(icon),
            contentDescription = null,
            tint = MaterialTheme.colorScheme.primary,
            modifier = Modifier.size(Dimens.iconSmall),
        )
        Text(text, style = style, color = color, modifier = Modifier.semantics { heading() })
    }
}

// Turns the core's styled runs into one text Compose can draw.
private fun List<Span>.toAnnotatedString(): AnnotatedString = buildAnnotatedString {
    forEach { span ->
        val style = SpanStyle(
            fontWeight = if (span.bold) FontWeight.Bold else null,
            fontStyle = if (span.italic) FontStyle.Italic else null,
        )
        withStyle(style) { append(span.text) }
    }
}
