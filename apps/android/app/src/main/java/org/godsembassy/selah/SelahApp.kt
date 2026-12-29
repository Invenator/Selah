package org.godsembassy.selah

import androidx.activity.BackEventCompat
import androidx.activity.compose.BackHandler
import androidx.activity.compose.PredictiveBackHandler
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ExperimentalLayoutApi
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.consumeWindowInsets
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.navigationBars
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.MaterialTheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.saveable.rememberSaveableStateHolder
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.stringResource
import org.godsembassy.selah.alerts.AlertsUiState
import org.godsembassy.selah.past.CalendarSheet
import org.godsembassy.selah.past.PastScreen
import org.godsembassy.selah.past.PastUiState
import org.godsembassy.selah.reader.ReaderScreen
import org.godsembassy.selah.reader.ReaderUiState
import org.godsembassy.selah.settings.AlertActions
import org.godsembassy.selah.settings.SettingsScreen
import org.godsembassy.selah.settings.TextSheet
import org.godsembassy.selah.share.ShareSheet
import org.godsembassy.selah.share.ShareUiState
import org.godsembassy.selah.share.openShareSheet
import org.godsembassy.selah.today.TodayScreen
import org.godsembassy.selah.today.TodayUiState
import org.godsembassy.selah.ui.TabBar
import org.godsembassy.selah.ui.theme.DEFAULT_TEXT_SIZE
import org.godsembassy.selah.ui.theme.Dimens
import uniffi.selah_core.Settings

// The whole app: a page for the chosen tab, the Reader on top when a day is open, and the bottom bar.
@OptIn(ExperimentalLayoutApi::class)
@Composable
fun SelahApp(
    today: TodayUiState,
    past: PastUiState,
    reader: ReaderUiState,
    settings: Settings?,
    share: ShareUiState,
    alerts: AlertsUiState,
    alertTaps: Int, // goes up each time an alert is tapped
    onRetryToday: () -> Unit,
    onRetryPast: () -> Unit,
    onLoadReader: (String) -> Unit,
    onPrepareShare: (String) -> Unit,
    onChangeSettings: (Settings.() -> Settings) -> Unit,
    alertActions: AlertActions,
) {
    var place by rememberSaveable(stateSaver = Place.Saver) { mutableStateOf(Place()) }
    var sheet by rememberSaveable { mutableStateOf<Sheet?>(null) }
    var backSwipe by remember { mutableStateOf<BackEventCompat?>(null) }
    val pages = rememberSaveableStateHolder() // remembers each page's scroll place
    val textSize = settings?.textSize?.toInt() ?: DEFAULT_TEXT_SIZE
    val opened = (past as? PastUiState.Ready)?.opened

    fun readerKey(date: String) = "${place.tab} $date"
    fun go(next: Place) {
        // A closed Reader starts from the top next time.
        place.reading?.let { if (next.tab == place.tab) pages.removeState(readerKey(it)) }
        place = next
    }
    // Nothing to change until the settings have loaded.
    fun openText() {
        if (settings != null) sheet = Sheet.Text
    }
    fun openCalendar() {
        if (opened != null) sheet = Sheet.Calendar
    }
    fun openDay(date: String) {
        sheet = null
        // On Today, today's devotional is already the page itself.
        val alreadyShown = place.tab == Tab.Today && date == opened?.today?.toString()
        go(place.read(if (alreadyShown) null else date))
    }

    LaunchedEffect(alertTaps) {
        if (alertTaps > 0) {
            sheet = null
            go(place.openToday())
        }
    }

    val reading = place.reading
    BackHandler(enabled = reading == null && place.back() != null) { place.back()?.let(::go) }
    PredictiveBackHandler(enabled = reading != null) { swipe ->
        try {
            swipe.collect { backSwipe = it }
            place.back()?.let(::go)
        } finally {
            backSwipe = null
        }
    }

    Column(Modifier.fillMaxSize().background(MaterialTheme.colorScheme.background)) {
        // The bottom bar already covers the gesture area, so pages don't leave room for it again.
        Box(Modifier.weight(1f).consumeWindowInsets(WindowInsets.navigationBars)) {
            // While swiping back, the page underneath shows behind the Reader.
            if (reading == null || backSwipe != null) {
                pages.SaveableStateProvider(place.tab.name) {
                    when (place.tab) {
                        Tab.Today -> TodayScreen(
                            state = today,
                            opened = opened,
                            textSize = textSize,
                            onRetry = onRetryToday,
                            onOpenDay = ::openDay,
                            onOpenCalendar = ::openCalendar,
                            onOpenText = ::openText,
                            onOpenShare = { sheet = Sheet.Share },
                            onReadPast = { go(place.copy(tab = Tab.Past)) },
                        )
                        Tab.Past -> PastScreen(
                            state = past,
                            onRetry = onRetryPast,
                            onOpenDay = ::openDay,
                            onOpenCalendar = ::openCalendar,
                        )
                        Tab.Settings -> SettingsScreen(settings, alerts, alertActions, onOpenText = ::openText)
                    }
                }
            }
            if (reading != null) {
                LaunchedEffect(reading) { onLoadReader(reading) }
                pages.SaveableStateProvider(readerKey(reading)) {
                    ReaderScreen(
                        date = reading,
                        state = reader,
                        textSize = textSize,
                        backLabel = stringResource(
                            if (place.tab == Tab.Past) R.string.back_to_past else R.string.back_to_today,
                        ),
                        onBack = { place.back()?.let(::go) },
                        onRetry = { onLoadReader(reading) },
                        onOpenText = ::openText,
                        onOpenShare = { sheet = Sheet.Share },
                        modifier = Modifier.followBackSwipe(backSwipe),
                    )
                }
            }
        }
        TabBar(place.tab, onChoose = { go(place.choose(it)) })
    }
    when (sheet) {
        Sheet.Calendar -> if (opened != null) {
            CalendarSheet(opened, onPick = { openDay(it.toString()) }, onClose = { sheet = null })
        }
        Sheet.Text -> if (settings != null) TextSheet(settings, onChangeSettings, onClose = { sheet = null })
        Sheet.Share -> {
            val context = LocalContext.current
            // The open page's day: the Reader's, or today's.
            val date = reading ?: (today as? TodayUiState.Ready)?.devotional?.date
            if (date != null) {
                LaunchedEffect(date) { onPrepareShare(date) }
                ShareSheet(
                    date = date,
                    state = share,
                    onShare = { sheet = null; openShareSheet(context, it) },
                    onRetry = { onPrepareShare(date) },
                    onClose = { sheet = null },
                )
            }
        }
        null -> Unit
    }
}

private enum class Sheet { Calendar, Text, Share }

private fun Modifier.followBackSwipe(swipe: BackEventCompat?): Modifier {
    if (swipe == null) return this
    val direction = if (swipe.swipeEdge == BackEventCompat.EDGE_RIGHT) -1 else 1
    return graphicsLayer {
        scaleX = 1f - SHRINK * swipe.progress
        scaleY = scaleX
        translationX = Dimens.backShift.toPx() * swipe.progress * direction
        shape = RoundedCornerShape(Dimens.backCorner)
        clip = true
    }
}

private const val SHRINK = 0.14f
