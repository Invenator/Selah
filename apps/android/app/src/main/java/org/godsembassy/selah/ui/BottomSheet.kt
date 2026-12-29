package org.godsembassy.selah.ui

import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ColumnScope
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.ModalBottomSheet
import androidx.compose.material3.ModalBottomSheetProperties
import androidx.compose.material3.rememberModalBottomSheetState
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.luminance
import androidx.compose.ui.platform.LocalView
import androidx.compose.ui.window.DialogWindowProvider
import androidx.core.view.WindowCompat
import org.godsembassy.selah.ui.theme.Dimens

// A sheet that slides up over the page. Swipe down, tap outside or go back to close it.
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun BottomSheet(onClose: () -> Unit, content: @Composable ColumnScope.() -> Unit) {
    // By default the sheet follows the phone's look, not the app's, which can hide the clock.
    val light = MaterialTheme.colorScheme.background.luminance() > 0.5f
    ModalBottomSheet(
        onDismissRequest = onClose,
        sheetState = rememberModalBottomSheetState(skipPartiallyExpanded = true),
        properties = ModalBottomSheetProperties(
            isAppearanceLightStatusBars = light,
            isAppearanceLightNavigationBars = light,
        ),
    ) {
        // The sheet has its own window, which only reads the setting above when it opens. This
        // keeps the clock readable when the look changes while the sheet is up.
        val view = LocalView.current
        LaunchedEffect(light) {
            val window = (view.parent as? DialogWindowProvider)?.window ?: return@LaunchedEffect
            with(WindowCompat.getInsetsController(window, view)) {
                isAppearanceLightStatusBars = light
                isAppearanceLightNavigationBars = light
            }
        }
        Column(
            Modifier
                .verticalScroll(rememberScrollState())
                .padding(horizontal = Dimens.sideMargin)
                .padding(bottom = Dimens.grid * 3),
            content = content,
        )
    }
}
