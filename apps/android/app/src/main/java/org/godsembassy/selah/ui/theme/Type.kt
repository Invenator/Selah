package org.godsembassy.selah.ui.theme

import androidx.compose.material3.Typography
import androidx.compose.ui.text.ExperimentalTextApi
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.Font
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontStyle
import androidx.compose.ui.text.font.FontVariation
import androidx.compose.ui.text.font.FontWeight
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
    displaySmall = TextStyle(   // Greeting
        fontFamily = Fraunces, fontWeight = FontWeight.Medium, fontSize = 36.sp, lineHeight = 42.sp,
    ),
    headlineLarge = TextStyle(  // Large title
        fontFamily = Fraunces, fontWeight = FontWeight.SemiBold, fontSize = 34.sp, lineHeight = 41.sp,
    ),
    headlineMedium = TextStyle( // Devotional title
        fontFamily = Fraunces, fontWeight = FontWeight.SemiBold, fontSize = 28.sp, lineHeight = 34.sp,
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
