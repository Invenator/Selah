package org.godsembassy.selah.ui

import androidx.annotation.DrawableRes
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.width
import androidx.compose.material3.Button
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.style.TextAlign
import org.godsembassy.selah.ui.theme.Dimens

// The one main button on a card or sheet, with the space above it.
@Composable
fun PrimaryButton(
    label: String,
    onClick: () -> Unit,
    @DrawableRes icon: Int? = null,
    enabled: Boolean = true,
) {
    Spacer(Modifier.height(Dimens.sunDot))
    Button(
        onClick = onClick,
        enabled = enabled,
        shape = MaterialTheme.shapes.medium,
        contentPadding = PaddingValues(horizontal = Dimens.cardPadding, vertical = Dimens.grid),
        modifier = Modifier.fillMaxWidth().heightIn(min = Dimens.buttonHeight),
    ) {
        if (icon != null) {
            Icon(painterResource(icon), contentDescription = null)
            Spacer(Modifier.width(Dimens.rowGap))
        }
        Text(label, style = MaterialTheme.typography.labelLarge, textAlign = TextAlign.Center)
    }
}
