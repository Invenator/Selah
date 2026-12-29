package org.godsembassy.selah.ui.theme

import androidx.compose.ui.graphics.Color

// Morning Light colours, from design/themes/morning-light.md.
// Dawn = light mode, Dusk = dark mode.

// Dawn (light)
val DawnBackground = Color(0xFFFFF8F1)      // page
val DawnCard = Color(0xFFFFFFFF)            // cards, rows, path
val DawnText = Color(0xFF2B2420)            // body, titles
val DawnMuted = Color(0xFF6E625A)           // dates, notes
val DawnHeaderMuted = Color(0xFF5F544D)     // text on the sunrise header
val DawnAccent = Color(0xFFB4492A)          // buttons, links, icons
val DawnDoneTick = Color(0xFF3F7D5A)        // read ticks
val DawnOutline = Color(0xFF9A8E85)         // control borders
val DawnVerseCard = Color(0xFFFFF1E6)       // key verse, notes
val DawnHairline = Color(0xFFF1E7DD)        // dividers (decoration only)
val DawnBarContainer = Color(0xFFFCEFE4)    // navigation bar, scrolled top bar
val DawnActivePill = Color(0xFFF6D9CC)      // chosen tab, chosen time field
val DawnSegmentOff = Color(0xFFF3E1D5)      // text size, appearance (not chosen)
val DawnSwitchOff = Color(0xFFF3E9DF)       // switch track, off
val DawnSnackbar = Color(0xFF3A302A)        // "reminder refused" snackbar
val DawnSnackbarAction = Color(0xFFF2A27E)  // "Open Settings"
val DawnDayTint = Color(0x3DFFD700)         // day circles in the Past list (gold, 24%)
val DawnSunInk = Color(0xFF8A6A00)          // the sun beside a morning reminder
val DawnMoonInk = Color(0xFF4E4690)         // the moon beside an evening one
val DawnVerseReference = Color(0xFF963A1E)  // reference on the share picture

// Dusk (dark)
val DuskBackground = Color(0xFF1B1A24)
val DuskCard = Color(0xFF262433)
val DuskText = Color(0xFFF3EEE8)
val DuskMuted = Color(0xFFB3AAB8)
val DuskHeaderMuted = Color(0xFFB3AAB8)
val DuskAccent = Color(0xFFF2A27E)
val DuskDoneTick = Color(0xFF8CCFA8)
val DuskOutline = Color(0xFF7A7390)
val DuskVerseCard = Color(0xFF2E2A3C)
val DuskHairline = Color(0xFF34313F)
val DuskBarContainer = Color(0xFF24222F)
val DuskActivePill = Color(0xFF56403E)
val DuskSegmentOff = Color(0xFF3A3547)
val DuskSwitchOff = Color(0xFF302D3D)
val DuskSnackbar = Color(0xFFF3EEE8)
val DuskSnackbarAction = Color(0xFFA33F22)
val DuskDayTint = Color(0x29FFD700)         // 16%
val DuskSunInk = Color(0xFFFFD700)
val DuskMoonInk = Color(0xFFC9C2F0)
val DuskSheet = Color(0xFF211F2C)           // bottom sheets

// Same in both modes: today and the sun only
val SunGold = Color(0xFFFFD700)
val SunTint = Color(0x47FFD700)    // circle behind a small sun (28%)
val MoonTint = Color(0x29786EB4)   // circle behind a small moon (16%)
val SunLight = Color(0xFFFFE866)   // bright spot on the header sun
val SunEdge = Color(0xFFF7C600)    // its rim
val SunHaze = Color(0xFFFFC850)    // warm glow around it

// Header sky gradients (165 degrees, decoration only), top to bottom stops
val DawnSkyMorning = listOf(Color(0xFFE6E2F5), Color(0xFFFBD3D0), Color(0xFFFFE3C7))
val DawnSkyAfternoon = listOf(Color(0xFFFFF1DC), Color(0xFFFFE3C7), Color(0xFFFFEBDD))
val DawnSkyEvening = listOf(Color(0xFFDCD6F0), Color(0xFFE6E2F5), Color(0xFFFBD3D0))
val DuskSkyMorning = listOf(Color(0xFF2A2540), Color(0xFF3B2A3A))
val DuskSkyAfternoon = listOf(Color(0xFF2E2A45), Color(0xFF3B2E3E))
val DuskSkyEvening = listOf(Color(0xFF201D33), Color(0xFF2A2540), Color(0xFF3B2A3A))
