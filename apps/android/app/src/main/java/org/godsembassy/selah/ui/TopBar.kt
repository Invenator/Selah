package org.godsembassy.selah.ui

import androidx.annotation.DrawableRes
import androidx.compose.animation.animateColorAsState
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.RowScope
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.alpha
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.semantics.clearAndSetSemantics
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.style.TextOverflow
import org.godsembassy.selah.ui.theme.Dimens

// A bar that is clear at the top of the page. Once the page scrolls, it fills in and shows the title.
@Composable
fun TopBar(
    title: String,
    titleStyle: TextStyle,
    scrolled: Boolean,
    modifier: Modifier = Modifier,
    start: @Composable RowScope.() -> Unit = {},
    end: @Composable RowScope.() -> Unit = {},
) {
    val bar = MaterialTheme.colorScheme.surfaceContainer
    val fill by animateColorAsState(if (scrolled) bar else bar.copy(alpha = 0f), label = "bar")
    val titleOpacity by animateFloatAsState(if (scrolled) 1f else 0f, label = "bar title")
    Row(
        modifier
            .fillMaxWidth()
            .background(fill)
            .statusBarsPadding()
            .heightIn(min = Dimens.topBarHeight)
            .padding(horizontal = Dimens.barEdge),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        start()
        Text(
            text = title,
            style = titleStyle,
            color = MaterialTheme.colorScheme.onBackground,
            maxLines = 1,
            overflow = TextOverflow.Ellipsis,
            // The page has the same title as a heading, so TalkBack skips this copy.
            modifier = Modifier
                .weight(1f)
                .padding(horizontal = Dimens.itemGap)
                .alpha(titleOpacity)
                .clearAndSetSemantics {},
        )
        end()
    }
}

@Composable
fun BarButton(@DrawableRes icon: Int, label: String, onClick: () -> Unit, modifier: Modifier = Modifier) {
    IconButton(onClick, modifier) {
        Icon(painterResource(icon), label, tint = MaterialTheme.colorScheme.onBackground)
    }
}
