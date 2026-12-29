package org.godsembassy.selah.firstopen

import androidx.compose.ui.test.assertIsDisplayed
import androidx.compose.ui.test.junit4.createComposeRule
import androidx.compose.ui.test.onNodeWithText
import androidx.compose.ui.test.performClick
import androidx.compose.ui.test.performScrollTo
import org.godsembassy.selah.today.PartOfDay
import org.godsembassy.selah.ui.theme.SelahTheme
import org.junit.Assert.assertEquals
import org.junit.Rule
import org.junit.Test

class FirstOpenScreenTest {
    @get:Rule
    val screen = createComposeRule()

    private val did = mutableListOf<String>()

    private fun open(explainsAlerts: Boolean) = screen.setContent {
        SelahTheme {
            FirstOpenScreen(PartOfDay.Morning, explainsAlerts, { did += "ask" }, { did += "done" })
        }
    }

    private fun tap(label: String) = screen.onNodeWithText(label).performScrollTo().performClick()

    @Test
    fun explainsAlertsBeforeAndroidAsks() {
        open(explainsAlerts = true)
        tap("Begin")
        screen.onNodeWithText("A gentle morning alert").assertIsDisplayed()
        assertEquals(emptyList<String>(), did)
        tap("Continue")
        assertEquals(listOf("ask"), did)
    }

    @Test
    fun notNowGoesStraightToToday() {
        open(explainsAlerts = true)
        tap("Begin")
        tap("Not now")
        assertEquals(listOf("done"), did)
    }

    @Test
    fun skipsTheAlertsPageWhenThereIsNothingToAsk() {
        open(explainsAlerts = false)
        tap("Begin")
        assertEquals(listOf("done"), did)
    }
}
