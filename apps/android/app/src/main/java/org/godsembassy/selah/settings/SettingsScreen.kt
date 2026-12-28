package org.godsembassy.selah.settings

import androidx.annotation.DrawableRes
import androidx.annotation.StringRes
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ColumnScope
import androidx.compose.foundation.layout.ExperimentalLayoutApi
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.derivedStateOf
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.semantics
import org.godsembassy.selah.BuildConfig
import org.godsembassy.selah.R
import org.godsembassy.selah.today.AppSignature
import org.godsembassy.selah.ui.TopBar
import org.godsembassy.selah.ui.theme.Dimens
import org.godsembassy.selah.ui.theme.SelahTheme
import uniffi.selah_core.Settings

// Reading and About. The alert controls join when the alerts are built.
// `settings` is null when they couldn't be read, and then there is nothing to change.
@Composable
fun SettingsScreen(settings: Settings?, onOpenText: () -> Unit, modifier: Modifier = Modifier) {
    val scroll = rememberScrollState()
    val shrinkAt = with(LocalDensity.current) { Dimens.titleShrinks.roundToPx() }
    val scrolled by remember(shrinkAt) { derivedStateOf { scroll.value > shrinkAt } }
    Box(modifier.fillMaxSize().background(MaterialTheme.colorScheme.background)) {
        Column(
            Modifier
                .fillMaxSize()
                .verticalScroll(scroll)
                .statusBarsPadding()
                .padding(horizontal = Dimens.sideMargin),
        ) {
            Spacer(Modifier.height(Dimens.topBarHeight))
            Text(
                text = stringResource(R.string.tab_settings),
                style = MaterialTheme.typography.headlineLarge,
                color = MaterialTheme.colorScheme.onBackground,
                modifier = Modifier.semantics { heading() },
            )
            if (settings != null) {
                Group(R.string.settings_reading) {
                    SettingRow(
                        icon = R.drawable.ic_text,
                        label = R.string.text_size,
                        value = stringResource(sizeName(settings.textSize.toInt())),
                        onClick = onOpenText,
                    )
                    Hairline()
                    SettingRow(
                        icon = R.drawable.ic_appearance,
                        label = R.string.appearance,
                        value = stringResource(appearanceName(settings.appearance)),
                        onClick = onOpenText,
                    )
                }
            }
            Group(R.string.settings_about) {
                SettingRow(R.drawable.ic_church, R.string.church, stringResource(R.string.church_name))
                Hairline()
                SettingRow(
                    icon = R.drawable.ic_info,
                    label = R.string.version,
                    value = stringResource(R.string.version_beta, BuildConfig.VERSION_NAME),
                )
            }
            Text(
                text = stringResource(R.string.saved_on_phone),
                style = MaterialTheme.typography.bodySmall,
                color = MaterialTheme.colorScheme.onSurfaceVariant,
                modifier = Modifier.padding(horizontal = Dimens.grid / 2, vertical = Dimens.grid),
            )
            Spacer(Modifier.height(Dimens.grid * 3))
            AppSignature()
            Spacer(Modifier.height(Dimens.grid * 3))
        }
        TopBar(stringResource(R.string.tab_settings), MaterialTheme.typography.titleLarge, scrolled)
    }
}

@Composable
private fun Group(@StringRes title: Int, rows: @Composable ColumnScope.() -> Unit) {
    val shape = MaterialTheme.shapes.large
    Text(
        text = stringResource(title),
        style = MaterialTheme.typography.labelMedium,
        color = MaterialTheme.colorScheme.onSurfaceVariant,
        modifier = Modifier
            .padding(start = Dimens.grid / 2, top = Dimens.grid * 3, bottom = Dimens.grid)
            .semantics { heading() },
    )
    Column(
        Modifier
            .fillMaxWidth()
            .shadow(Dimens.cardShadow, shape, spotColor = MaterialTheme.colorScheme.outline)
            .clip(shape)
            .background(MaterialTheme.colorScheme.surface),
        content = rows,
    )
}

// With large text the value moves to its own line under the label.
@OptIn(ExperimentalLayoutApi::class)
@Composable
private fun SettingRow(
    @DrawableRes icon: Int,
    @StringRes label: Int,
    value: String,
    onClick: (() -> Unit)? = null,
) {
    Row(
        Modifier
            .fillMaxWidth()
            .then(if (onClick != null) Modifier.clickable(role = Role.Button, onClick = onClick) else Modifier)
            .semantics(mergeDescendants = true) {}
            .heightIn(min = Dimens.buttonHeight)
            .padding(horizontal = Dimens.grid * 2, vertical = Dimens.grid),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(Dimens.listGap),
    ) {
        RowIcon(icon)
        FlowRow(
            Modifier.weight(1f),
            horizontalArrangement = Arrangement.SpaceBetween,
            verticalArrangement = Arrangement.Center,
        ) {
            Text(
                text = stringResource(label),
                style = MaterialTheme.typography.labelLarge,
                color = MaterialTheme.colorScheme.onSurface,
                modifier = Modifier.padding(end = Dimens.itemGap),
            )
            Text(
                text = value,
                style = MaterialTheme.typography.bodyMedium,
                color = MaterialTheme.colorScheme.onSurfaceVariant,
            )
        }
        if (onClick != null) {
            Icon(
                painterResource(R.drawable.ic_chevron),
                contentDescription = null,
                tint = MaterialTheme.colorScheme.outline,
                modifier = Modifier.size(Dimens.listGap),
            )
        }
    }
}

@Composable
private fun RowIcon(@DrawableRes icon: Int) {
    val sun = icon == R.drawable.ic_church
    val tint = if (sun) SelahTheme.colors.sunGold else MaterialTheme.colorScheme.primary
    Box(
        Modifier
            .size(Dimens.rowIcon)
            .background(tint.copy(alpha = if (sun) 0.28f else 0.12f), CircleShape),
        contentAlignment = Alignment.Center,
    ) {
        Icon(painterResource(icon), contentDescription = null, tint = tint, modifier = Modifier.size(Dimens.iconSmall))
    }
}

@Composable
private fun Hairline() {
    HorizontalDivider(
        Modifier.padding(start = Dimens.grid * 2 + Dimens.rowIcon + Dimens.listGap),
        color = MaterialTheme.colorScheme.outlineVariant,
    )
}
