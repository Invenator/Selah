package org.godsembassy.selah.share

import android.content.Context
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Canvas
import androidx.compose.ui.graphics.ImageBitmap
import androidx.compose.ui.graphics.drawscope.CanvasDrawScope
import androidx.compose.ui.graphics.drawscope.DrawScope
import androidx.compose.ui.text.TextLayoutResult
import androidx.compose.ui.text.TextMeasurer
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.drawText
import androidx.compose.ui.text.font.createFontFamilyResolver
import androidx.compose.ui.unit.Constraints
import androidx.compose.ui.unit.Density
import androidx.compose.ui.unit.LayoutDirection
import kotlin.math.sqrt
import org.godsembassy.selah.R
import org.godsembassy.selah.today.angledGradient
import org.godsembassy.selah.today.writtenFullDate
import org.godsembassy.selah.ui.theme.DawnHeaderMuted
import org.godsembassy.selah.ui.theme.DawnSkyMorning
import org.godsembassy.selah.ui.theme.DawnText
import org.godsembassy.selah.ui.theme.DawnVerseReference
import org.godsembassy.selah.ui.theme.PictureDimens
import org.godsembassy.selah.ui.theme.PictureReferenceStyle
import org.godsembassy.selah.ui.theme.PictureSmallStyle
import org.godsembassy.selah.ui.theme.PictureVerseSizes
import org.godsembassy.selah.ui.theme.SunGold
import org.godsembassy.selah.ui.theme.Typography
import org.godsembassy.selah.ui.theme.pictureVerseStyle
import uniffi.selah_core.Devotional

const val PICTURE_PIXELS = 1080
private const val SKY_ANGLE = 160.0

// The square picture people receive. It has its own fixed size and always uses the light colours,
// so dark mode, the phone's font size and the screen never change it. Takes a moment: not for the
// main thread.
fun drawSharePicture(context: Context, devotional: Devotional): ImageBitmap {
    val picture = ImageBitmap(PICTURE_PIXELS, PICTURE_PIXELS)
    val density = Density(PICTURE_PIXELS / PictureDimens.side.value, fontScale = 1f)
    val size = Size(PICTURE_PIXELS.toFloat(), PICTURE_PIXELS.toFloat())
    val words = PictureWords(context, density, devotional)
    CanvasDrawScope().draw(density, LayoutDirection.Ltr, Canvas(picture), size) {
        drawSunrise()
        drawWords(words)
    }
    return picture
}

// The picture's text, already measured. The verse takes the largest size that leaves it whole.
class PictureWords(context: Context, density: Density, devotional: Devotional) {
    private val measurer = TextMeasurer(createFontFamilyResolver(context), density, LayoutDirection.Ltr)
    private val width = with(density) { (PictureDimens.side - PictureDimens.margin * 2).roundToPx() }

    private fun measure(text: String, style: TextStyle) =
        measurer.measure(text, style, constraints = Constraints(maxWidth = width))

    private val verse = devotional.keyVerse
    val name = measure(context.getString(R.string.app_name), Typography.titleLarge.copy(color = DawnText))
    val date = measure(writtenFullDate(devotional.date), PictureSmallStyle.copy(color = DawnHeaderMuted))
    val reference = measure(
        "${verse.reference} · ${verse.translation}",
        PictureReferenceStyle.copy(color = DawnVerseReference),
    )
    // On one line with the church's name, or above it when the title is long.
    val title = PictureSmallStyle.copy(color = DawnHeaderMuted).let { style ->
        val church = context.getString(R.string.church_name)
        measure("${devotional.title} · $church", style).takeIf { it.lineCount == 1 }
            ?: measure("${devotional.title}\n$church", style)
    }

    // The space between the top line and the title.
    val top = with(density) { PictureDimens.margin.toPx() } + name.size.height
    val bottom = with(density) { (PictureDimens.side - PictureDimens.marginBottom).toPx() } - title.size.height
    private val room = with(density) {
        bottom - top - reference.size.height - (PictureDimens.referenceGap + PictureDimens.verseGap * 2).toPx()
    }
    val keyVerse: TextLayoutResult = PictureVerseSizes.asSequence()
        .map { measure("“${verse.text}”", pictureVerseStyle(it).copy(color = DawnText)) }
        .let { sizes -> sizes.firstOrNull { it.size.height <= room } ?: sizes.last() }
    val verseFits = keyVerse.size.height <= room
}

private fun DrawScope.drawSunrise() {
    drawRect(angledGradient(DawnSkyMorning, size, SKY_ANGLE))
    val radius = PictureDimens.sunRadius.toPx()
    val sun = Offset(size.width - PictureDimens.sunInset.toPx(), PictureDimens.sunInset.toPx())
    drawCircle(
        Brush.radialGradient(
            0f to SunGold.copy(alpha = 0.95f),
            0.38f to SunGold.copy(alpha = 0.55f),
            0.7f to SunGold.copy(alpha = 0f),
            center = sun,
            radius = radius * sqrt(2f), // the mockup's glow is measured to the corner of its box
        ),
        radius,
        sun,
    )
}

private fun DrawScope.drawWords(words: PictureWords) = with(words) {
    val left = PictureDimens.margin.toPx()
    val nameTop = top - name.size.height
    drawText(name, topLeft = Offset(left, nameTop))
    drawText(
        date,
        topLeft = Offset(
            left + name.size.width + PictureDimens.nameGap.toPx(),
            nameTop + name.firstBaseline - date.firstBaseline,
        ),
    )
    val gap = PictureDimens.referenceGap.toPx()
    val verseTop = (top + bottom - keyVerse.size.height - gap - reference.size.height) / 2
    drawText(keyVerse, topLeft = Offset(left, verseTop))
    drawText(reference, topLeft = Offset(left, verseTop + keyVerse.size.height + gap))
    drawText(title, topLeft = Offset(left, bottom))
}
