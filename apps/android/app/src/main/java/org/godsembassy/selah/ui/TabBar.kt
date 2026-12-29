package org.godsembassy.selah.ui

import androidx.annotation.DrawableRes
import androidx.annotation.StringRes
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.RowScope
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.selection.selectable
import androidx.compose.foundation.selection.selectableGroup
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.Role
import org.godsembassy.selah.R
import org.godsembassy.selah.Tab
import org.godsembassy.selah.ui.theme.Dimens

// The bar at the bottom of every page.
@Composable
fun TabBar(chosen: Tab, onChoose: (Tab) -> Unit, modifier: Modifier = Modifier) {
    Row(
        modifier
            .fillMaxWidth()
            .background(MaterialTheme.colorScheme.surfaceContainer)
            .navigationBarsPadding()
            .selectableGroup(),
    ) {
        TabItem(
            label = R.string.tab_today,
            icon = if (chosen == Tab.Today) R.drawable.ic_today_chosen else R.drawable.ic_today,
            chosen = chosen == Tab.Today,
            onClick = { onChoose(Tab.Today) },
        )
        TabItem(
            label = R.string.tab_past,
            icon = if (chosen == Tab.Past) R.drawable.ic_past_chosen else R.drawable.ic_past,
            chosen = chosen == Tab.Past,
            onClick = { onChoose(Tab.Past) },
        )
        TabItem(
            label = R.string.tab_settings,
            icon = if (chosen == Tab.Settings) R.drawable.ic_settings_chosen else R.drawable.ic_settings,
            chosen = chosen == Tab.Settings,
            onClick = { onChoose(Tab.Settings) },
        )
    }
}

@Composable
private fun RowScope.TabItem(
    @StringRes label: Int,
    @DrawableRes icon: Int,
    chosen: Boolean,
    onClick: () -> Unit,
) {
    val color = with(MaterialTheme.colorScheme) { if (chosen) primary else onSurfaceVariant }
    val pill = if (chosen) MaterialTheme.colorScheme.primaryContainer else Color.Transparent
    Column(
        Modifier
            .weight(1f)
            .selectable(selected = chosen, role = Role.Tab, onClick = onClick)
            .heightIn(min = Dimens.navBarHeight),
        verticalArrangement = Arrangement.Center,
        horizontalAlignment = Alignment.CenterHorizontally,
    ) {
        Box(
            Modifier
                .size(Dimens.tabPillWidth, Dimens.tabPillHeight)
                .background(pill, CircleShape),
            contentAlignment = Alignment.Center,
        ) {
            Icon(painterResource(icon), contentDescription = null, tint = color)
        }
        Text(stringResource(label), style = MaterialTheme.typography.labelSmall, color = color)
    }
}
