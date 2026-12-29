package org.godsembassy.selah

import android.graphics.Color
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.SystemBarStyle
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.activity.viewModels
import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import org.godsembassy.selah.past.PastViewModel
import org.godsembassy.selah.reader.ReaderViewModel
import org.godsembassy.selah.settings.SettingsViewModel
import org.godsembassy.selah.share.ShareViewModel
import org.godsembassy.selah.today.TodayUiState
import org.godsembassy.selah.today.TodayViewModel
import org.godsembassy.selah.ui.theme.SelahTheme
import org.godsembassy.selah.ui.theme.useDarkTheme

class MainActivity : ComponentActivity() {
    private val today: TodayViewModel by viewModels()
    private val past: PastViewModel by viewModels()
    private val reader: ReaderViewModel by viewModels()
    private val share: ShareViewModel by viewModels()
    private val settings: SettingsViewModel by viewModels()

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            val state by today.state.collectAsState()
            val saved by settings.state.collectAsState()
            val dark = useDarkTheme(saved.settings?.appearance, isSystemInDarkTheme())
            // Keeps the clock and battery icons readable when the app's look differs from the phone's.
            LaunchedEffect(dark) {
                val bars = SystemBarStyle.auto(Color.TRANSPARENT, Color.TRANSPARENT) { dark }
                enableEdgeToEdge(statusBarStyle = bars, navigationBarStyle = bars)
            }
            SelahTheme(darkTheme = dark) {
                SelahApp(
                    // Waits for the saved text size, so the page never opens at the wrong one.
                    today = if (saved.loaded) state else TodayUiState.Loading,
                    past = past.state.collectAsState().value,
                    reader = reader.state.collectAsState().value,
                    // Both read the same storage, so once one works again the other should too.
                    onRetryToday = { today.retry(); past.refresh(); settings.load() },
                    onRetryPast = { past.retry(); today.refresh(); settings.load() },
                    settings = saved.settings,
                    share = share.state.collectAsState().value,
                    onLoadReader = reader::open,
                    onPrepareShare = share::prepare,
                    onChangeSettings = settings::change,
                )
            }
        }
    }

    // Runs at launch and each time the app comes back to the front. onStart isn't enough:
    // Android skips it when someone leaves and returns quickly.
    override fun onResume() {
        super.onResume()
        settings.load()
        today.refresh()
        past.refresh()
    }
}
