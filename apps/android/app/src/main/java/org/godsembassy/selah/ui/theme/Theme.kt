package org.godsembassy.selah.ui.theme

import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Shapes
import androidx.compose.material3.darkColorScheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.Immutable
import androidx.compose.runtime.ReadOnlyComposable
import androidx.compose.runtime.staticCompositionLocalOf
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.unit.dp

// Morning Light mapped onto Material 3's colour slots.
// No dynamic (wallpaper) colours: the app keeps the church's look on every phone.
private val DawnColorScheme = lightColorScheme(
    background = DawnBackground,
    onBackground = DawnText,
    surface = DawnCard,
    onSurface = DawnText,
    surfaceVariant = DawnVerseCard,
    onSurfaceVariant = DawnMuted,
    primary = DawnAccent,
    onPrimary = Color.White,
    primaryContainer = DawnActivePill,
    onPrimaryContainer = DawnText,
    outline = DawnOutline,
    outlineVariant = DawnHairline,
    surfaceContainerLow = DawnBackground,      // bottom sheets use this
    surfaceContainer = DawnBarContainer,       // NavigationBar uses this
    surfaceContainerHighest = DawnSwitchOff,   // Switch track (off) uses this
    inverseSurface = DawnSnackbar,             // Snackbar background
    inverseOnSurface = DuskText,               // Snackbar text
    inversePrimary = DawnSnackbarAction,       // Snackbar action
)

private val DuskColorScheme = darkColorScheme(
    background = DuskBackground,
    onBackground = DuskText,
    surface = DuskCard,
    onSurface = DuskText,
    surfaceVariant = DuskVerseCard,
    onSurfaceVariant = DuskMuted,
    primary = DuskAccent,
    onPrimary = DuskBackground,
    primaryContainer = DuskActivePill,
    onPrimaryContainer = DuskText,
    outline = DuskOutline,
    outlineVariant = DuskHairline,
    surfaceContainerLow = DuskSheet,
    surfaceContainer = DuskBarContainer,
    surfaceContainerHighest = DuskSwitchOff,
    inverseSurface = DuskSnackbar,
    inverseOnSurface = DawnText,
    inversePrimary = DuskSnackbarAction,
)

// Colours Material 3 has no slot for.
@Immutable
data class SelahColors(
    val doneTick: Color,
    val sunGold: Color,
    val onSunGold: Color,
    val sunLight: Color,
    val sunEdge: Color,
    val sunHaze: Color,
    val headerMuted: Color,
    val segmentOff: Color,
    val dayTint: Color,
    val sunInk: Color,
    val sunTint: Color,
    val moonInk: Color,
    val moonTint: Color,
    val skyMorning: List<Color>,
    val skyAfternoon: List<Color>,
    val skyEvening: List<Color>,
)

private val DawnSelahColors = SelahColors(
    DawnDoneTick, SunGold, DawnText, SunLight, SunEdge, SunHaze, DawnHeaderMuted, DawnSegmentOff,
    DawnDayTint, DawnSunInk, SunTint, DawnMoonInk, MoonTint, DawnSkyMorning, DawnSkyAfternoon, DawnSkyEvening,
)

private val DuskSelahColors = SelahColors(
    DuskDoneTick, SunGold, DawnText, SunLight, SunEdge, SunHaze, DuskHeaderMuted, DuskSegmentOff,
    DuskDayTint, DuskSunInk, SunTint, DuskMoonInk, MoonTint, DuskSkyMorning, DuskSkyAfternoon, DuskSkyEvening,
)

private val LocalSelahColors = staticCompositionLocalOf { DawnSelahColors }

// Corners: buttons 16, cards 24, sheets 28. Chips and the tab bar are fully round (CircleShape).
val SelahShapes = Shapes(
    small = RoundedCornerShape(16.dp),
    medium = RoundedCornerShape(16.dp),
    large = RoundedCornerShape(24.dp),
    extraLarge = RoundedCornerShape(28.dp),
)

@Composable
fun SelahTheme(
    darkTheme: Boolean = isSystemInDarkTheme(),
    content: @Composable () -> Unit,
) {
    CompositionLocalProvider(
        LocalSelahColors provides if (darkTheme) DuskSelahColors else DawnSelahColors,
    ) {
        MaterialTheme(
            colorScheme = if (darkTheme) DuskColorScheme else DawnColorScheme,
            typography = Typography,
            shapes = SelahShapes,
            content = content,
        )
    }
}

// Use in screens: SelahTheme.colors.doneTick, SelahTheme.colors.skyMorning, ...
object SelahTheme {
    val colors: SelahColors
        @Composable @ReadOnlyComposable
        get() = LocalSelahColors.current
}
