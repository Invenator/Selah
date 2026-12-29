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
import androidx.compose.foundation.selection.toggleable
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Snackbar
import androidx.compose.material3.SnackbarDuration
import androidx.compose.material3.SnackbarHost
import androidx.compose.material3.SnackbarHostState
import androidx.compose.material3.SnackbarResult
import androidx.compose.material3.Switch
import androidx.compose.material3.SwitchDefaults
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.derivedStateOf
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.semantics
import org.godsembassy.selah.BuildConfig
import org.godsembassy.selah.R
import org.godsembassy.selah.alerts.Alerts
import org.godsembassy.selah.alerts.AlertsUiState
import org.godsembassy.selah.today.AppSignature
import org.godsembassy.selah.ui.TopBar
import org.godsembassy.selah.ui.theme.Dimens
import org.godsembassy.selah.ui.theme.SelahTheme
import uniffi.selah_core.Settings

// Reading, Alerts and About.
// `settings` is null when they couldn't be read, and then there is nothing to change.
@Composable
fun SettingsScreen(
    settings: Settings?,
    alerts: AlertsUiState,
    alertActions: AlertActions,
    onOpenText: () -> Unit,
    modifier: Modifier = Modifier,
) {
    val snackbars = remember { SnackbarHostState() }
    RefusedMessage(alerts.refused, snackbars, alertActions.onRefusedSeen)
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
                AlertRows(settings, alerts, alertActions)
            }
            Group(R.string.settings_about) {
                SettingRow(
                    icon = R.drawable.ic_church,
                    label = R.string.church,
                    value = stringResource(R.string.church_name),
                    tint = SelahTheme.colors.sunGold,
                    circle = SelahTheme.colors.sunTint,
                )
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
        SnackbarHost(snackbars, Modifier.align(Alignment.BottomCenter)) {
            Snackbar(it, actionOnNewLine = true, shape = MaterialTheme.shapes.medium)
        }
    }
}

// Says how to allow alerts after Android refused them. It stays until someone answers it or leaves.
@Composable
private fun RefusedMessage(refused: Boolean, snackbars: SnackbarHostState, onSeen: () -> Unit) {
    val context = LocalContext.current
    val message = stringResource(R.string.alerts_refused)
    val openSettings = stringResource(R.string.open_settings)
    LaunchedEffect(refused) {
        if (!refused) return@LaunchedEffect
        try {
            val answer = snackbars.showSnackbar(message, openSettings, withDismissAction = true, SnackbarDuration.Indefinite)
            if (answer == SnackbarResult.ActionPerformed) context.startActivity(Alerts.settingsPage(context))
        } finally {
            onSeen()
        }
    }
}

@Composable
internal fun Group(@StringRes title: Int, rows: @Composable ColumnScope.() -> Unit) {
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
internal fun SettingRow(
    @DrawableRes icon: Int,
    @StringRes label: Int,
    value: String,
    tint: Color = MaterialTheme.colorScheme.primary,
    circle: Color = tint.copy(alpha = 0.12f),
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
        RowIcon(icon, tint, circle)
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

// The whole row is the switch, so TalkBack reads its name and state together.
@Composable
internal fun SwitchRow(@DrawableRes icon: Int, @StringRes label: Int, on: Boolean, onChange: (Boolean) -> Unit) {
    val primary = MaterialTheme.colorScheme.primary
    Row(
        Modifier
            .fillMaxWidth()
            .toggleable(value = on, role = Role.Switch, onValueChange = onChange)
            .heightIn(min = Dimens.buttonHeight)
            .padding(horizontal = Dimens.grid * 2, vertical = Dimens.grid),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(Dimens.listGap),
    ) {
        RowIcon(icon, primary, primary.copy(alpha = 0.12f))
        Text(
            text = stringResource(label),
            style = MaterialTheme.typography.labelLarge,
            color = MaterialTheme.colorScheme.onSurface,
            modifier = Modifier.weight(1f),
        )
        Switch(
            checked = on,
            onCheckedChange = null,
            thumbContent = if (on) {
                { Icon(painterResource(R.drawable.ic_check), null, Modifier.size(SwitchDefaults.IconSize)) }
            } else {
                null
            },
            colors = SwitchDefaults.colors(checkedIconColor = primary),
        )
    }
}

@Composable
private fun RowIcon(@DrawableRes icon: Int, tint: Color, circle: Color) {
    Box(
        Modifier
            .size(Dimens.rowIcon)
            .background(circle, CircleShape),
        contentAlignment = Alignment.Center,
    ) {
        Icon(painterResource(icon), contentDescription = null, tint = tint, modifier = Modifier.size(Dimens.iconSmall))
    }
}

@Composable
internal fun Hairline() {
    HorizontalDivider(
        Modifier.padding(start = Dimens.grid * 2 + Dimens.rowIcon + Dimens.listGap),
        color = MaterialTheme.colorScheme.outlineVariant,
    )
}
