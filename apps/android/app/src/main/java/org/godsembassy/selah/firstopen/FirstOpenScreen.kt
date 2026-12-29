package org.godsembassy.selah.firstopen

import androidx.activity.compose.BackHandler
import androidx.annotation.StringRes
import androidx.compose.animation.Crossfade
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ColumnScope
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clipToBounds
import androidx.compose.ui.draw.drawBehind
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.tooling.preview.Preview
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.max
import org.godsembassy.selah.R
import org.godsembassy.selah.today.PartOfDay
import org.godsembassy.selah.today.angledGradient
import org.godsembassy.selah.today.drawSun
import org.godsembassy.selah.today.skyColors
import org.godsembassy.selah.ui.PrimaryButton
import org.godsembassy.selah.ui.theme.Dimens
import org.godsembassy.selah.ui.theme.SelahTheme
import org.godsembassy.selah.ui.theme.WelcomeLineStyle
import org.godsembassy.selah.ui.theme.WelcomeNameStyle

// The first launch: a short welcome, then a page that explains alerts before Android asks.
// `explainsAlerts` is false when Android has nothing to ask, and then the welcome is all there is.
@Composable
fun FirstOpenScreen(
    partOfDay: PartOfDay,
    explainsAlerts: Boolean,
    onAllowAlerts: () -> Unit,
    onDone: () -> Unit,
) {
    var explaining by rememberSaveable { mutableStateOf(false) }
    BackHandler(enabled = explaining) { explaining = false }
    Crossfade(explaining, label = "first open") { onAlertsPage ->
        if (onAlertsPage) {
            AlertsPage(partOfDay, onAllowAlerts, onDone)
        } else {
            WelcomePage(partOfDay, onBegin = { if (explainsAlerts) explaining = true else onDone() })
        }
    }
}

@Composable
private fun WelcomePage(partOfDay: PartOfDay, onBegin: () -> Unit) {
    FirstOpenPage(
        sky = { FirstSky(partOfDay, it, Dimens.welcomeSun, Dimens.welcomeRing, Dimens.welcomeSunLift, Dimens.welcomeHorizon, sunRises = true) },
        skyShare = 0.53f,
        words = {
            Words(R.string.app_name, WelcomeNameStyle, heading = true)
            Spacer(Modifier.height(Dimens.lineGap))
            Words(R.string.church_name, MaterialTheme.typography.labelMedium, muted = true)
            Spacer(Modifier.height(Dimens.grid * 3))
            Words(R.string.welcome_line, WelcomeLineStyle, Modifier.widthIn(max = Dimens.welcomeLine))
        },
        actions = { PrimaryButton(stringResource(R.string.begin), onBegin) },
    )
}

@Composable
private fun AlertsPage(partOfDay: PartOfDay, onAllow: () -> Unit, onDone: () -> Unit) {
    // Android's question takes a moment to appear, and a second tap would ask twice.
    var asking by remember { mutableStateOf(false) }
    FirstOpenPage(
        sky = {
            Box(contentAlignment = Alignment.BottomCenter) {
                FirstSky(partOfDay, it, Dimens.alertsSun, Dimens.alertsRing, Dimens.alertsSunLift, Dimens.alertsHorizon, sunRises = false)
                Icon(
                    painterResource(R.drawable.ic_bell),
                    contentDescription = null,
                    tint = SelahTheme.colors.onSunGold,
                    modifier = Modifier
                        .padding(bottom = Dimens.alertsSunLift + (Dimens.alertsSun - Dimens.alertsBell) / 2)
                        .size(Dimens.alertsBell),
                )
            }
        },
        skyShare = 0.48f,
        words = {
            Words(R.string.alerts_page_title, MaterialTheme.typography.headlineLarge, heading = true)
            Spacer(Modifier.height(Dimens.itemGap))
            Words(R.string.alerts_page_body, MaterialTheme.typography.bodyMedium, muted = true)
            Spacer(Modifier.height(Dimens.listGap))
            Words(R.string.alerts_page_next, MaterialTheme.typography.bodySmall, muted = true)
        },
        actions = {
            PrimaryButton(stringResource(R.string.continue_label), { asking = true; onAllow() }, enabled = !asking)
            TextButton(
                onClick = onDone,
                enabled = !asking,
                modifier = Modifier.fillMaxWidth().padding(top = Dimens.grid).heightIn(min = Dimens.touchTarget),
            ) {
                Text(stringResource(R.string.not_now), style = MaterialTheme.typography.labelLarge)
            }
        },
    )
}

// A picture in the sky, words under it and buttons at the bottom. It scrolls when large text or a
// short screen leaves too little room.
@Composable
private fun FirstOpenPage(
    sky: @Composable (Dp) -> Unit,
    skyShare: Float,
    words: @Composable ColumnScope.() -> Unit,
    actions: @Composable ColumnScope.() -> Unit,
) {
    // Very large text needs the room more than the sky does.
    val share = if (LocalDensity.current.fontScale > 1.3f) 0.28f else skyShare
    BoxWithConstraints(Modifier.fillMaxSize().background(MaterialTheme.colorScheme.background)) {
        val screen = maxHeight
        Column(
            Modifier.fillMaxWidth().verticalScroll(rememberScrollState()).heightIn(min = screen),
            horizontalAlignment = Alignment.CenterHorizontally,
            verticalArrangement = Arrangement.SpaceBetween,
        ) {
            Column(horizontalAlignment = Alignment.CenterHorizontally) {
                sky(max(Dimens.firstSkyLeast, screen * share))
                Column(
                    Modifier.padding(horizontal = Dimens.sectionGap).widthIn(max = Dimens.firstWords),
                    horizontalAlignment = Alignment.CenterHorizontally,
                    content = words,
                )
            }
            Column(
                Modifier
                    .padding(horizontal = Dimens.grid * 3)
                    .widthIn(max = Dimens.firstButtons)
                    .navigationBarsPadding()
                    .padding(bottom = Dimens.grid * 2),
                content = actions,
            )
        }
    }
}

// The sky fades into the page. When the sun rises, the page covers its foot.
@Composable
private fun FirstSky(
    partOfDay: PartOfDay,
    height: Dp,
    sun: Dp,
    ring: Dp,
    lift: Dp,
    horizon: Dp,
    sunRises: Boolean,
) {
    val sky = skyColors(partOfDay)
    val colors = SelahTheme.colors
    val page = MaterialTheme.colorScheme.background
    Spacer(
        Modifier
            .fillMaxWidth()
            .height(height)
            .clipToBounds()
            .drawBehind {
                drawRect(angledGradient(sky, size))
                val radius = sun.toPx() / 2
                val center = Offset(size.width / 2, size.height - lift.toPx() - radius)
                val fade = Brush.verticalGradient(
                    listOf(page.copy(alpha = 0f), page),
                    startY = size.height - horizon.toPx(),
                    endY = size.height,
                )
                if (!sunRises) drawRect(fade)
                drawSun(center, radius, colors, ring)
                if (sunRises) drawRect(fade)
            },
    )
}

@Composable
private fun Words(
    @StringRes text: Int,
    style: TextStyle,
    modifier: Modifier = Modifier,
    muted: Boolean = false,
    heading: Boolean = false,
) {
    Text(
        text = stringResource(text),
        style = style,
        color = if (muted) SelahTheme.colors.headerMuted else MaterialTheme.colorScheme.onBackground,
        textAlign = TextAlign.Center,
        modifier = if (heading) modifier.semantics { heading() } else modifier,
    )
}

@Preview
@Composable
private fun WelcomePreview() {
    SelahTheme { WelcomePage(PartOfDay.Morning) {} }
}

@Preview
@Composable
private fun AlertsPreview() {
    SelahTheme(darkTheme = true) { AlertsPage(PartOfDay.Evening, {}, {}) }
}
