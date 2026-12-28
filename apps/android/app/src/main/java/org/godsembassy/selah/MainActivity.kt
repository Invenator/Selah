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
import org.godsembassy.selah.today.TodayScreen
import org.godsembassy.selah.today.TodayViewModel
import org.godsembassy.selah.ui.theme.SelahTheme
import org.godsembassy.selah.ui.theme.useDarkTheme

class MainActivity : ComponentActivity() {
    private val today: TodayViewModel by viewModels()

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            val state by today.state.collectAsState()
            val dark = useDarkTheme(state.settings?.appearance, isSystemInDarkTheme())
            // Keeps the clock and battery icons readable when the app's look differs from the phone's.
            LaunchedEffect(dark) {
                val bars = SystemBarStyle.auto(Color.TRANSPARENT, Color.TRANSPARENT) { dark }
                enableEdgeToEdge(statusBarStyle = bars, navigationBarStyle = bars)
            }
            SelahTheme(darkTheme = dark) {
                TodayScreen(state, onRetry = today::retry, onReadYesterday = today::readYesterday)
            }
        }
    }

    // Runs at launch and each time the app comes back to the front. onStart isn't enough:
    // Android skips it when someone leaves and returns quickly.
    override fun onResume() {
        super.onResume()
        today.refresh()
    }
}
