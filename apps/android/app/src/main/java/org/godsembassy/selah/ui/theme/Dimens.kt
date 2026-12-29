package org.godsembassy.selah.ui.theme

import androidx.compose.ui.unit.dp

// Morning Light spacing, from design/themes/morning-light.md.
object Dimens {
    val grid = 8.dp            // everything sits on an 8 dp grid
    val sideMargin = 20.dp     // page side margins
    val cardPadding = 20.dp    // 18 to 20 in the notes
    val touchTarget = 48.dp    // minimum on Android
    val navBarHeight = 64.dp   // plus the gesture area

    // Reading page, from the Android mockup's reader layout
    val lineGap = 6.dp         // date, title and series
    val itemGap = 12.dp        // number or badge to its text
    val listGap = 14.dp        // between list items
    val paragraphGap = 18.dp   // between paragraphs
    val sectionGap = 28.dp     // between sections
    val skyHeight = 300.dp     // sunrise behind the header
    val skyFade = 90.dp        // where the sky melts into the page
    val headerTop = 76.dp      // status bar to greeting
    val headerBottom = 80.dp   // room for the evening sun under the date
    val chipHeight = 38.dp     // reading chips
    val badgeSize = 28.dp      // prayer point numbers
    val iconSmall = 18.dp      // icons beside headings
    val sunDot = 22.dp         // gold dot above the blessing
    val sunGlow = 34.dp        // the glow around it
    val quoteBar = 3.dp        // line beside a quote
    val cardShadow = 4.dp      // soft card shadow
    val buttonHeight = 56.dp
    val stateIcon = 56.dp      // round icon on the error card
    val horizon = 2.dp         // line under the small sun on the empty card

    // The header sun. Tops are measured below the status bar, rights from the screen edge.
    val sunMorningTop = 102.dp
    val sunMorningRight = 40.dp
    val sunMorningSize = 60.dp
    val sunAfternoonTop = 56.dp    // lower than the mockup, to clear the buttons at the top
    val sunAfternoonRight = 20.dp
    val sunAfternoonSize = 52.dp
    val sunEveningGap = 4.dp       // below the date
    val sunEveningRight = 118.dp
    val sunEveningSize = 58.dp
    val sunInnerRing = 16.dp
    val sunHazeReach = 90.dp

    // Bars
    val topBarHeight = 64.dp       // below the status bar
    val tabPillWidth = 56.dp
    val tabPillHeight = 32.dp
    val letterIcon = 20.dp         // "Aa"
    val barEdge = 8.dp             // icon buttons sit closer to the edge than text
    val titleShrinks = 44.dp       // scroll distance before the big title moves into the bar

    // Past list
    val rowGap = 10.dp
    val rowHeight = 76.dp
    val dayCircle = 52.dp

    // Week strip and calendar
    val weekLift = 44.dp           // how far the strip rises over the sky
    val weekHeight = 64.dp
    val weekDay = 40.dp
    val numberGap = 3.dp           // keeps large numbers from touching the next day's
    val weekDivider = 36.dp        // line between the days and the calendar button
    val calendarRow = 52.dp
    val dayGlow = 4.dp             // soft gold ring around today
    val dayDot = 5.dp              // marks a day with a devotional

    // Settings
    val rowIcon = 32.dp
    val choiceGap = 3.dp           // between connected buttons

    // Share
    val sharePreview = 330.dp

    // Welcome and the alerts page after it
    val welcomeSun = 120.dp
    val welcomeRing = 24.dp
    val welcomeSunLift = 56.dp     // from the bottom of the sky to the bottom of the sun
    val welcomeHorizon = 110.dp    // where the page covers the foot of the sun
    val alertsSun = 84.dp
    val alertsRing = 14.dp
    val alertsSunLift = 92.dp
    val alertsHorizon = 180.dp
    val alertsBell = 34.dp
    val firstSkyLeast = 240.dp
    val firstWords = 340.dp        // widest the words get
    val welcomeLine = 300.dp       // breaks the line after "God,"
    val firstButtons = 480.dp      // widest the buttons get

    // Back gesture: the Reader shrinks and moves aside, showing the page behind it
    val backShift = 21.dp
    val backCorner = 32.dp
}

// The share picture, on its own 330-unit square. It is drawn larger and never follows the screen.
object PictureDimens {
    val side = 330.dp
    val margin = 28.dp
    val marginBottom = 24.dp
    val nameGap = 8.dp         // "Selah" to the date
    val verseGap = 10.dp       // least space above the verse and below the reference
    val referenceGap = 14.dp
    val sunRadius = 65.dp
    val sunInset = 35.dp       // the sun's middle, from the top and right edges
}
