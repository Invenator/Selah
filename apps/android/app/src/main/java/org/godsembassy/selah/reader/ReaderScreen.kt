package org.godsembassy.selah.reader

import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.derivedStateOf
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalDensity
import org.godsembassy.selah.R
import org.godsembassy.selah.today.DevotionalContent
import org.godsembassy.selah.today.ErrorCard
import org.godsembassy.selah.today.Sky
import org.godsembassy.selah.today.writtenDate
import org.godsembassy.selah.ui.BarButton
import org.godsembassy.selah.ui.ShareButton
import org.godsembassy.selah.ui.TextSizeButton
import org.godsembassy.selah.ui.TopBar
import org.godsembassy.selah.ui.theme.BarTitleStyle
import org.godsembassy.selah.ui.theme.Dimens
import org.godsembassy.selah.ui.theme.SelahTheme

// One past devotional, in the same layout as Today. Until `state` is about `date`, the page stays blank.
@Composable
fun ReaderScreen(
    date: String,
    state: ReaderUiState,
    textSize: Int,
    backLabel: String,
    onBack: () -> Unit,
    onRetry: () -> Unit,
    onOpenText: () -> Unit,
    onOpenShare: () -> Unit,
    modifier: Modifier = Modifier,
) {
    Box(modifier.fillMaxSize().background(MaterialTheme.colorScheme.background)) {
        when {
            state.date != date || state is ReaderUiState.Loading ->
                TopBar("", BarTitleStyle, scrolled = false, start = { BackButton(backLabel, onBack) })
            state is ReaderUiState.Ready -> ReaderPage(state, textSize, backLabel, onBack, onOpenText, onOpenShare)
            else -> {
                Column(
                    Modifier
                        .verticalScroll(rememberScrollState())
                        .statusBarsPadding()
                        .padding(horizontal = Dimens.sideMargin),
                ) {
                    Spacer(Modifier.height(Dimens.topBarHeight))
                    ErrorCard(onRetry)
                }
                TopBar("", BarTitleStyle, scrolled = false, start = { BackButton(backLabel, onBack) })
            }
        }
    }
}

@Composable
private fun ReaderPage(
    state: ReaderUiState.Ready,
    textSize: Int,
    backLabel: String,
    onBack: () -> Unit,
    onOpenText: () -> Unit,
    onOpenShare: () -> Unit,
) {
    val scroll = rememberScrollState()
    val shrinkAt = with(LocalDensity.current) { Dimens.titleShrinks.roundToPx() }
    val scrolled by remember(shrinkAt) { derivedStateOf { scroll.value > shrinkAt } }
    Box(Modifier.fillMaxSize().verticalScroll(scroll)) {
        Sky(state.partOfDay, showSun = false)
        Column(
            Modifier
                .statusBarsPadding()
                .navigationBarsPadding()
                .padding(horizontal = Dimens.sideMargin),
        ) {
            Spacer(Modifier.height(Dimens.topBarHeight))
            Text(
                text = writtenDate(state.devotional.date),
                style = MaterialTheme.typography.labelMedium,
                color = SelahTheme.colors.headerMuted,
            )
            Spacer(Modifier.height(Dimens.lineGap))
            DevotionalContent(state.devotional, textSize)
            Spacer(Modifier.height(Dimens.grid * 3))
        }
    }
    TopBar(
        title = state.devotional.title,
        titleStyle = BarTitleStyle,
        scrolled = scrolled,
        start = { BackButton(backLabel, onBack) },
        end = {
            TextSizeButton(onOpenText)
            ShareButton(onOpenShare)
        },
    )
}

@Composable
private fun BackButton(label: String, onBack: () -> Unit) = BarButton(R.drawable.ic_back, label, onBack)
