package org.godsembassy.selah.settings

import androidx.annotation.StringRes
import androidx.compose.animation.animateColorAsState
import androidx.compose.animation.core.animateDpAsState
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.RowScope
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.selection.selectable
import androidx.compose.foundation.selection.selectableGroup
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.drawWithCache
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.Shape
import androidx.compose.ui.graphics.addOutline
import androidx.compose.ui.graphics.drawscope.clipPath
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.semantics
import org.godsembassy.selah.R
import org.godsembassy.selah.ui.BottomSheet
import org.godsembassy.selah.ui.theme.BarTitleStyle
import org.godsembassy.selah.ui.theme.Dimens
import org.godsembassy.selah.ui.theme.SelahTheme
import org.godsembassy.selah.ui.theme.SizeLetterStyles
import org.godsembassy.selah.ui.theme.readingStyles
import uniffi.selah_core.Appearance
import uniffi.selah_core.Settings

// The names of the five text sizes, smallest first, in the same order as ReadingSizes.
private val sizeNames = listOf(
    R.string.size_extra_small, R.string.size_small, R.string.size_medium,
    R.string.size_large, R.string.size_extra_large,
)

private val appearances = listOf(Appearance.SYSTEM, Appearance.LIGHT, Appearance.DARK)

@StringRes
fun sizeName(textSize: Int): Int = sizeNames[textSize.coerceIn(sizeNames.indices)]

@StringRes
fun appearanceName(appearance: Appearance): Int = when (appearance) {
    Appearance.SYSTEM -> R.string.appearance_system
    Appearance.LIGHT -> R.string.appearance_dawn
    Appearance.DARK -> R.string.appearance_dusk
}

// Text size and light or dark. The page behind changes as you choose.
@Composable
fun TextSheet(settings: Settings, onChange: (Settings.() -> Settings) -> Unit, onClose: () -> Unit) {
    BottomSheet(onClose) {
        Text(
            text = stringResource(R.string.text_and_appearance),
            style = BarTitleStyle,
            color = MaterialTheme.colorScheme.onSurface,
            modifier = Modifier.semantics { heading() },
        )
        Spacer(Modifier.height(Dimens.grid * 2))
        ChoiceLabel(R.string.text_size)
        Choices {
            sizeNames.forEachIndexed { size, name ->
                val spoken = stringResource(name)
                Choice(
                    chosen = settings.textSize.toInt() == size,
                    first = size == 0,
                    last = size == sizeNames.lastIndex,
                    onChoose = { onChange { copy(textSize = size.toUByte()) } },
                ) { color ->
                    Text(
                        text = stringResource(R.string.size_letter),
                        style = SizeLetterStyles[size],
                        color = color,
                        modifier = Modifier.semantics { contentDescription = spoken },
                    )
                }
            }
        }
        Spacer(Modifier.height(Dimens.listGap))
        Text(
            text = stringResource(R.string.size_sample),
            style = readingStyles(settings.textSize.toInt()).body,
            color = MaterialTheme.colorScheme.onSurface,
        )
        Spacer(Modifier.height(Dimens.cardPadding))
        ChoiceLabel(R.string.appearance)
        Choices {
            appearances.forEachIndexed { index, appearance ->
                Choice(
                    chosen = settings.appearance == appearance,
                    first = index == 0,
                    last = index == appearances.lastIndex,
                    onChoose = { onChange { copy(appearance = appearance) } },
                ) { color ->
                    Text(
                        text = stringResource(appearanceName(appearance)),
                        style = MaterialTheme.typography.labelLarge,
                        color = color,
                    )
                }
            }
        }
    }
}

@Composable
private fun ChoiceLabel(@StringRes text: Int) {
    Text(
        text = stringResource(text),
        style = MaterialTheme.typography.labelMedium,
        color = MaterialTheme.colorScheme.onSurfaceVariant,
        modifier = Modifier.padding(bottom = Dimens.rowGap).semantics { heading() },
    )
}

@Composable
private fun Choices(content: @Composable RowScope.() -> Unit) {
    Row(
        Modifier.fillMaxWidth().selectableGroup(),
        horizontalArrangement = Arrangement.spacedBy(Dimens.choiceGap),
        content = content,
    )
}

// Connected buttons: the chosen one is a full pill, the others keep small inner corners.
@Composable
private fun RowScope.Choice(
    chosen: Boolean,
    first: Boolean,
    last: Boolean,
    onChoose: () -> Unit,
    content: @Composable (Color) -> Unit,
) {
    val round = Dimens.touchTarget / 2
    val start by animateDpAsState(if (chosen || first) round else Dimens.grid, label = "start corner")
    val end by animateDpAsState(if (chosen || last) round else Dimens.grid, label = "end corner")
    val fill by animateColorAsState(
        if (chosen) MaterialTheme.colorScheme.primary else SelahTheme.colors.segmentOff,
        label = "fill",
    )
    Box(
        Modifier
            .weight(1f)
            .cutTo(RoundedCornerShape(topStart = start, bottomStart = start, topEnd = end, bottomEnd = end))
            .background(fill)
            .selectable(selected = chosen, role = Role.RadioButton, onClick = onChoose)
            .heightIn(min = Dimens.touchTarget),
        contentAlignment = Alignment.Center,
    ) {
        content(with(MaterialTheme.colorScheme) { if (chosen) onPrimary else onSurface })
    }
}

// Does what Modifier.clip does, but while drawing. On an Android 11 phone, clip made the whole
// button vanish when its corners changed between uneven and fully round.
private fun Modifier.cutTo(shape: Shape): Modifier = drawWithCache {
    val edge = Path().apply { addOutline(shape.createOutline(size, layoutDirection, this@drawWithCache)) }
    onDrawWithContent {
        clipPath(edge) { this@onDrawWithContent.drawContent() }
    }
}
