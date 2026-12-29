package org.godsembassy.selah.share

import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.widthIn
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.style.TextAlign
import org.godsembassy.selah.R
import org.godsembassy.selah.today.ErrorCard
import org.godsembassy.selah.ui.BottomSheet
import org.godsembassy.selah.ui.PrimaryButton
import org.godsembassy.selah.ui.theme.BarTitleStyle
import org.godsembassy.selah.ui.theme.Dimens

// Shows the very picture that will be sent, before Android's share sheet opens.
@Composable
fun ShareSheet(
    date: String,
    state: ShareUiState,
    onShare: (ShareUiState.Ready) -> Unit,
    onRetry: () -> Unit,
    onClose: () -> Unit,
) {
    BottomSheet(onClose) {
        Text(
            text = stringResource(R.string.share),
            style = BarTitleStyle,
            color = MaterialTheme.colorScheme.onSurface,
            modifier = Modifier.semantics { heading() },
        )
        if (state is ShareUiState.Error && state.date == date) {
            Spacer(Modifier.height(Dimens.grid * 2))
            ErrorCard(onRetry)
            return@BottomSheet
        }
        val ready = (state as? ShareUiState.Ready)?.takeIf { it.date == date }
        Text(
            text = stringResource(R.string.share_intro),
            style = MaterialTheme.typography.bodyMedium,
            color = MaterialTheme.colorScheme.onSurfaceVariant,
        )
        Spacer(Modifier.height(Dimens.grid * 3))
        // Holds the picture's place while it is drawn, so the sheet doesn't jump.
        val shape = MaterialTheme.shapes.extraLarge
        Box(
            Modifier
                .align(Alignment.CenterHorizontally)
                .widthIn(max = Dimens.sharePreview)
                .fillMaxWidth()
                .aspectRatio(1f)
                .shadow(Dimens.cardShadow, shape, spotColor = MaterialTheme.colorScheme.outline)
                .clip(shape)
                .background(MaterialTheme.colorScheme.surfaceVariant),
        ) {
            if (ready != null) Image(ready.picture, contentDescription = ready.text, Modifier.fillMaxSize())
        }
        Spacer(Modifier.height(Dimens.paragraphGap))
        Text(
            text = stringResource(R.string.share_note),
            style = MaterialTheme.typography.bodySmall,
            color = MaterialTheme.colorScheme.onSurfaceVariant,
            textAlign = TextAlign.Center,
            modifier = Modifier.fillMaxWidth(),
        )
        PrimaryButton(
            label = stringResource(R.string.share),
            onClick = { ready?.let(onShare) },
            icon = R.drawable.ic_share,
            enabled = ready != null,
        )
    }
}
