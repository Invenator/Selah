package org.godsembassy.selah.ui.theme

import androidx.compose.material3.Typography
import androidx.compose.ui.text.ExperimentalTextApi
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.Font
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontStyle
import androidx.compose.ui.text.font.FontVariation
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.em
import androidx.compose.ui.unit.sp
import org.godsembassy.selah.R

// Fonts in app/src/main/res/font/ (both are free under the SIL Open Font License).
// Variable fonts: one file holds every weight, and each Font below picks one.
// Fraunces's optical size (opsz) is fixed at 72 to match the 72pt cut the design used.
@OptIn(ExperimentalTextApi::class)
private fun fraunces(resId: Int, weight: FontWeight, style: FontStyle = FontStyle.Normal) = Font(
    resId, weight, style,
    variationSettings = FontVariation.Settings(
        FontVariation.weight(weight.weight),
        FontVariation.Setting("opsz", 72f),
    ),
)

val Fraunces = FontFamily(
    fraunces(R.font.fraunces, FontWeight.Normal),
    fraunces(R.font.fraunces_italic, FontWeight.Normal, FontStyle.Italic),
    fraunces(R.font.fraunces, FontWeight.Medium),
    fraunces(R.font.fraunces, FontWeight.SemiBold),
)

@OptIn(ExperimentalTextApi::class)
private fun nunitoSans(weight: FontWeight) = Font(
    R.font.nunito_sans, weight,
    variationSettings = FontVariation.Settings(FontVariation.weight(weight.weight)),
)

val NunitoSans = FontFamily(
    nunitoSans(FontWeight.Normal),
    nunitoSans(FontWeight.Bold),
)

// Android sizes from the theme's "Android changes" table; others match iPhone (pt -> sp).
val Typography = Typography(
    displayLarge = TextStyle(   // Digits in the clock dialog
        fontFamily = NunitoSans, fontWeight = FontWeight.Normal, fontSize = 52.sp, lineHeight = 60.sp,
    ),
    displaySmall = TextStyle(   // Greeting
        fontFamily = Fraunces, fontWeight = FontWeight.Medium, fontSize = 36.sp, lineHeight = 42.sp,
    ),
    headlineLarge = TextStyle(  // Large title
        fontFamily = Fraunces, fontWeight = FontWeight.SemiBold, fontSize = 34.sp, lineHeight = 41.sp,
    ),
    headlineMedium = TextStyle( // Devotional title
        fontFamily = Fraunces, fontWeight = FontWeight.SemiBold, fontSize = 28.sp, lineHeight = 34.sp,
    ),
    titleLarge = TextStyle(     // "Selah" in the footer
        fontFamily = Fraunces, fontWeight = FontWeight.SemiBold, fontSize = 22.sp, lineHeight = 28.sp,
    ),
    titleMedium = TextStyle(    // Heading inside a devotional
        fontFamily = NunitoSans, fontWeight = FontWeight.Bold, fontSize = 16.sp, lineHeight = 24.sp,
    ),
    bodyLarge = TextStyle(      // Reading body: 16 sp, line 1.55
        fontFamily = NunitoSans, fontWeight = FontWeight.Normal, fontSize = 16.sp, lineHeight = 25.sp,
    ),
    bodyMedium = TextStyle(
        fontFamily = NunitoSans, fontWeight = FontWeight.Normal, fontSize = 15.sp, lineHeight = 23.sp,
    ),
    bodySmall = TextStyle(      // Caption
        fontFamily = NunitoSans, fontWeight = FontWeight.Normal, fontSize = 13.sp, lineHeight = 18.sp,
    ),
    labelLarge = TextStyle(     // Label (buttons), sentence case
        fontFamily = NunitoSans, fontWeight = FontWeight.Bold, fontSize = 16.sp, lineHeight = 22.sp,
    ),
    labelMedium = TextStyle(
        fontFamily = NunitoSans, fontWeight = FontWeight.Bold, fontSize = 14.sp, lineHeight = 20.sp,
    ),
    labelSmall = TextStyle(     // Tabs, weekday letters, the Today badge
        fontFamily = NunitoSans, fontWeight = FontWeight.Bold, fontSize = 12.sp, lineHeight = 16.sp,
    ),
)

// Styles Material 3 has no slot for.
val KeyVerseStyle = TextStyle(  // 17 sp on Android
    fontFamily = Fraunces, fontWeight = FontWeight.Normal, fontSize = 17.sp, lineHeight = 26.sp,
)

val BlessingStyle = TextStyle(  // 19 sp italic on Android
    fontFamily = Fraunces, fontStyle = FontStyle.Italic, fontSize = 19.sp, lineHeight = 28.sp,
)

// The five reading sizes for the text-size setting (sp). Default is 16.
val ReadingSizes = listOf(14, 15, 16, 19, 22)

// Used when the saved text size can't be read. Matches the core's default.
const val DEFAULT_TEXT_SIZE = 2

// The five letters on the text size buttons, drawn small to large.
val SizeLetterStyles = listOf(14, 16, 19, 23, 28).map {
    TextStyle(fontFamily = Fraunces, fontWeight = FontWeight.SemiBold, fontSize = it.sp, lineHeight = it.sp)
}

val AuthorStyle = TextStyle(    // Author under the blessing
    fontFamily = Fraunces, fontWeight = FontWeight.SemiBold, fontSize = 18.sp, lineHeight = 24.sp,
)

val DayNumberStyle = TextStyle( // Day in the Past list, and "Selah" at the top of Today
    fontFamily = Fraunces, fontWeight = FontWeight.SemiBold, fontSize = 20.sp, lineHeight = 22.sp,
)

val WeekdayStyle = TextStyle(   // "Fri" above the day in the Past list
    fontFamily = NunitoSans, fontWeight = FontWeight.Bold, fontSize = 11.sp, lineHeight = 13.sp,
)

val BarTitleStyle = TextStyle(  // Devotional title in the Reader's top bar
    fontFamily = NunitoSans, fontWeight = FontWeight.Bold, fontSize = 18.sp, lineHeight = 25.sp,
)

val WelcomeNameStyle = TextStyle(  // "Selah" on the first page anyone sees
    fontFamily = Fraunces, fontWeight = FontWeight.SemiBold, fontSize = 56.sp, lineHeight = 60.sp,
)

val WelcomeLineStyle = TextStyle(
    fontFamily = Fraunces, fontWeight = FontWeight.Normal, fontSize = 22.sp, lineHeight = 30.sp,
)

// The share picture. Its verse takes the first of these sizes that fits.
val PictureVerseSizes = generateSequence(20f) { it - 0.5f }.takeWhile { it >= 6f }.toList()

fun pictureVerseStyle(size: Float) = KeyVerseStyle.copy(fontSize = size.sp, lineHeight = 1.42.em)

val PictureSmallStyle = TextStyle(     // date, title and church
    fontFamily = NunitoSans, fontWeight = FontWeight.Bold, fontSize = 12.sp, lineHeight = 16.sp,
)

val PictureReferenceStyle = TextStyle(
    fontFamily = NunitoSans, fontWeight = FontWeight.Bold, fontSize = 13.sp, lineHeight = 18.sp,
)

// The styles that grow with the text-size setting.
data class ReadingStyles(
    val body: TextStyle,
    val heading: TextStyle,
    val number: TextStyle,   // list numbers and bullets
    val keyVerse: TextStyle,
    val blessing: TextStyle,
)

// textSize is the core's setting, 0 (smallest) to 4. The mockup keeps the key verse
// 1 sp and the blessing 3 sp larger than the body.
fun readingStyles(textSize: Int): ReadingStyles {
    val size = ReadingSizes[textSize.coerceIn(ReadingSizes.indices)]
    val body = Typography.bodyLarge.copy(fontSize = size.sp, lineHeight = 1.55.em)
    return ReadingStyles(
        body = body,
        heading = Typography.titleMedium.copy(fontSize = size.sp, lineHeight = 1.5.em),
        number = body.copy(fontFamily = Fraunces, fontWeight = FontWeight.SemiBold),
        keyVerse = KeyVerseStyle.copy(fontSize = (size + 1).sp, lineHeight = 1.5.em),
        blessing = BlessingStyle.copy(fontSize = (size + 3).sp, lineHeight = 1.45.em),
    )
}
