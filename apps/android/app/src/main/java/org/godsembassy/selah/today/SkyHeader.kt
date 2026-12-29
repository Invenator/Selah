package org.godsembassy.selah.today

import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.asPaddingValues
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.statusBars
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.ReadOnlyComposable
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clipToBounds
import androidx.compose.ui.draw.drawBehind
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.drawscope.DrawScope
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.unit.Dp
import kotlin.math.cos
import kotlin.math.sin
import org.godsembassy.selah.R
import org.godsembassy.selah.ui.theme.Dimens
import org.godsembassy.selah.ui.theme.SelahColors
import org.godsembassy.selah.ui.theme.SelahTheme

private const val SKY_OPACITY = 0.55f
private const val SKY_ANGLE = 165.0
private const val OUTER_RING = 2.125f

// Where the sun sits, from the mockup: beside the greeting in the morning, high in the
// afternoon, and setting under the date in the evening. `top` is measured below the status bar.
private data class SunSpot(val top: Dp, val right: Dp, val size: Dp)

// With large system text the greeting and date take more room, so the sun sits under the date all day.
@Composable
private fun sunSpot(partOfDay: PartOfDay): SunSpot {
    val type = MaterialTheme.typography
    val density = LocalDensity.current
    val largeText = density.fontScale > 1.3f
    val textHeight = with(density) {
        type.displaySmall.lineHeight.toDp() + type.labelMedium.lineHeight.toDp()
    }
    val underDate = SunSpot(
        top = Dimens.headerTop + textHeight + Dimens.lineGap + Dimens.sunEveningGap,
        right = Dimens.sunEveningRight,
        size = Dimens.sunEveningSize,
    )
    return when {
        largeText || partOfDay == PartOfDay.Evening -> underDate
        partOfDay == PartOfDay.Morning ->
            SunSpot(Dimens.sunMorningTop, Dimens.sunMorningRight, Dimens.sunMorningSize)
        else -> SunSpot(Dimens.sunAfternoonTop, Dimens.sunAfternoonRight, Dimens.sunAfternoonSize)
    }
}

@Composable
@ReadOnlyComposable
fun skyColors(partOfDay: PartOfDay): List<Color> = when (partOfDay) {
    PartOfDay.Morning -> SelahTheme.colors.skyMorning
    PartOfDay.Afternoon -> SelahTheme.colors.skyAfternoon
    PartOfDay.Evening -> SelahTheme.colors.skyEvening
}

// The sunrise behind the top of the page. The bottom fades into the page. The Reader leaves out the sun.
@Composable
fun Sky(partOfDay: PartOfDay, modifier: Modifier = Modifier, showSun: Boolean = true) {
    val colors = skyColors(partOfDay)
    val page = MaterialTheme.colorScheme.background
    val spot = sunSpot(partOfDay)
    val sun = SelahTheme.colors
    val statusBar = WindowInsets.statusBars.asPaddingValues().calculateTopPadding()
    Spacer(
        modifier
            .fillMaxWidth()
            .height(Dimens.skyHeight)
            .clipToBounds() // keeps the sun's glow from spilling past the fade
            .drawBehind {
                drawRect(angledGradient(colors, size), alpha = SKY_OPACITY)
                val radius = spot.size.toPx() / 2
                if (showSun) drawSun(
                    center = Offset(
                        size.width - spot.right.toPx() - radius,
                        (statusBar + spot.top).toPx() + radius,
                    ),
                    radius = radius,
                    colors = sun,
                )
                drawRect(
                    Brush.verticalGradient(
                        listOf(page.copy(alpha = 0f), page),
                        startY = size.height - Dimens.skyFade.toPx(),
                        endY = size.height,
                    ),
                )
            },
    )
}

// `ring` is how far the first soft ring reaches past the sun. The second goes about twice as far.
fun DrawScope.drawSun(center: Offset, radius: Float, colors: SelahColors, ring: Dp = Dimens.sunInnerRing) {
    // Haze first, then two soft rings, then the sun itself.
    val haze = radius + Dimens.sunHazeReach.toPx()
    drawCircle(
        Brush.radialGradient(
            0f to colors.sunHaze.copy(alpha = 0.35f),
            radius / haze to colors.sunHaze.copy(alpha = 0.35f),
            1f to colors.sunHaze.copy(alpha = 0f),
            center = center,
            radius = haze,
        ),
        haze,
        center,
    )
    drawCircle(colors.sunGold.copy(alpha = 0.08f), radius + ring.toPx() * OUTER_RING, center)
    drawCircle(colors.sunGold.copy(alpha = 0.16f), radius + ring.toPx(), center)
    drawCircle(
        Brush.radialGradient(
            0f to colors.sunLight,
            0.62f to colors.sunGold,
            1f to colors.sunEdge,
            center = center - Offset(radius * 0.2f, radius * 0.24f),
            radius = radius * 1.7f,
        ),
        radius,
        center,
    )
}

@Composable
fun Greeting(partOfDay: PartOfDay, modifier: Modifier = Modifier) {
    val text = when (partOfDay) {
        PartOfDay.Morning -> R.string.greeting_morning
        PartOfDay.Afternoon -> R.string.greeting_afternoon
        PartOfDay.Evening -> R.string.greeting_evening
    }
    Text(
        text = stringResource(text),
        style = MaterialTheme.typography.displaySmall,
        color = MaterialTheme.colorScheme.onBackground,
        modifier = modifier,
    )
}

// Same angle rule as the mockup's CSS: 180 degrees runs straight down, 165 leans right.
fun angledGradient(colors: List<Color>, size: Size, degrees: Double = SKY_ANGLE): Brush {
    val angle = Math.toRadians(degrees)
    val x = sin(angle).toFloat()
    val y = -cos(angle).toFloat()
    val half = (size.width * x + size.height * y) / 2
    val middle = Offset(size.width / 2, size.height / 2)
    val reach = Offset(x * half, y * half)
    return Brush.linearGradient(colors, start = middle - reach, end = middle + reach)
}
