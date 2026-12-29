package org.godsembassy.selah.today

import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ColumnScope
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.material3.Button
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clipToBounds
import androidx.compose.ui.draw.drawBehind
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.drawscope.clipRect
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.style.TextAlign
import org.godsembassy.selah.R
import org.godsembassy.selah.ui.theme.Dimens
import org.godsembassy.selah.ui.theme.SelahTheme

@Composable
fun LoadingPage(modifier: Modifier = Modifier) {
    Box(
        modifier.fillMaxSize().background(MaterialTheme.colorScheme.background),
        contentAlignment = Alignment.Center,
    ) {
        CircularProgressIndicator()
    }
}

// Pass onReadYesterday only when yesterday's devotional is saved on the phone.
// Without it, the page doesn't promise one.
@Composable
fun EmptyPage(
    header: TodayHeader,
    date: String,
    onReadYesterday: (() -> Unit)?,
    modifier: Modifier = Modifier,
) {
    val arrives = stringResource(R.string.empty_arrives)
    val yesterdayReady = stringResource(R.string.empty_yesterday_ready)
    SkyPage(header, date, modifier) {
        StateCard {
            RisingSun()
            StateText(
                title = stringResource(R.string.empty_title),
                body = if (onReadYesterday != null) "$arrives $yesterdayReady" else arrives,
            )
            if (onReadYesterday != null) {
                PrimaryButton(stringResource(R.string.read_yesterday), onReadYesterday)
            }
        }
    }
}

@Composable
fun ErrorPage(
    header: TodayHeader,
    date: String,
    onRetry: () -> Unit,
    onReadPast: () -> Unit,
    modifier: Modifier = Modifier,
) {
    SkyPage(header, date, modifier) { ErrorCard(onRetry, onReadPast) }
}

// Also shown by Past and the Reader, which leave out onReadPast.
@Composable
fun ErrorCard(onRetry: () -> Unit, onReadPast: (() -> Unit)? = null) {
    StateCard {
        Box(
            Modifier
                .size(Dimens.stateIcon)
                .background(MaterialTheme.colorScheme.primary.copy(alpha = 0.12f), CircleShape),
            contentAlignment = Alignment.Center,
        ) {
            Icon(
                painterResource(R.drawable.ic_sync),
                contentDescription = null,
                tint = MaterialTheme.colorScheme.primary,
            )
        }
        StateText(stringResource(R.string.error_title), stringResource(R.string.error_body))
        PrimaryButton(stringResource(R.string.try_again), onRetry)
        if (onReadPast != null) {
            TextButton(onReadPast, Modifier.fillMaxWidth().heightIn(min = Dimens.touchTarget)) {
                Text(stringResource(R.string.read_past), style = MaterialTheme.typography.labelLarge)
            }
        }
    }
}

@Composable
private fun StateCard(content: @Composable ColumnScope.() -> Unit) {
    val shape = MaterialTheme.shapes.large
    Column(
        Modifier
            .fillMaxWidth()
            .shadow(Dimens.cardShadow, shape, spotColor = MaterialTheme.colorScheme.outline)
            .background(MaterialTheme.colorScheme.surface, shape)
            .padding(horizontal = Dimens.grid * 3, vertical = Dimens.sectionGap),
        horizontalAlignment = Alignment.CenterHorizontally,
        content = content,
    )
}

@Composable
private fun StateText(title: String, body: String) {
    Spacer(Modifier.height(Dimens.itemGap))
    Text(
        text = title,
        style = MaterialTheme.typography.titleLarge,
        color = MaterialTheme.colorScheme.onSurface,
        textAlign = TextAlign.Center,
        modifier = Modifier.semantics { heading() },
    )
    Spacer(Modifier.height(Dimens.grid))
    Text(
        text = body,
        style = MaterialTheme.typography.bodyMedium,
        color = MaterialTheme.colorScheme.onSurfaceVariant,
        textAlign = TextAlign.Center,
    )
}

@Composable
private fun PrimaryButton(label: String, onClick: () -> Unit) {
    Spacer(Modifier.height(Dimens.sunDot))
    Button(
        onClick = onClick,
        shape = MaterialTheme.shapes.medium,
        contentPadding = PaddingValues(horizontal = Dimens.cardPadding, vertical = Dimens.grid),
        modifier = Modifier.fillMaxWidth().heightIn(min = Dimens.buttonHeight),
    ) {
        Text(label, style = MaterialTheme.typography.labelLarge, textAlign = TextAlign.Center)
    }
}

// A small sun just coming up over the horizon.
@Composable
private fun RisingSun() {
    val gold = SelahTheme.colors.sunGold
    val ground = MaterialTheme.colorScheme.outline
    Spacer(
        Modifier
            .size(Dimens.grid * 8)
            .clipToBounds()
            .drawBehind {
                val line = Dimens.horizon.toPx()
                val horizon = size.height * 0.72f
                val sun = Offset(size.width / 2, horizon - line)
                val radius = (Dimens.cardPadding).toPx()
                clipRect(bottom = horizon) {
                    drawCircle(gold.copy(alpha = 0.18f), radius + Dimens.grid.toPx(), sun)
                    drawCircle(gold, radius, sun)
                }
                drawLine(ground, Offset(0f, horizon), Offset(size.width, horizon), line)
            },
    )
}
