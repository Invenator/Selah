package org.godsembassy.selah.share

import android.content.res.Configuration
import androidx.compose.ui.graphics.asAndroidBitmap
import androidx.compose.ui.unit.Density
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import org.godsembassy.selah.SelahLibrary
import org.godsembassy.selah.ui.theme.PictureDimens
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import uniffi.selah_core.Devotional

@RunWith(AndroidJUnit4::class)
class SharePictureTest {
    private val context = InstrumentationRegistry.getInstrumentation().targetContext
    private val density = Density(PICTURE_PIXELS / PictureDimens.side.value)

    private fun backupSet(): List<Devotional> {
        val library = SelahLibrary.get(context)
        return library.past(LAST_DAY).map { library.devotional(it.date, LAST_DAY)!! }
    }

    private fun Devotional.withVerse(length: Int) =
        copy(keyVerse = keyVerse.copy(text = "word ".repeat(length / 5).trim()))

    @Test
    fun everyKeyVerseFits() {
        val all = backupSet()
        assertTrue(all.isNotEmpty())
        all.forEach { assertTrue(it.date, PictureWords(context, density, it).verseFits) }
    }

    @Test
    fun longVersesGetSmaller() {
        val day = backupSet().first()
        fun size(length: Int) = PictureWords(context, density, day.withVerse(length)).let {
            assertTrue("$length letters", it.verseFits)
            it.keyVerse.layoutInput.style.fontSize.value
        }
        assertTrue(size(700) < size(300))
        assertTrue(size(300) < size(60))
    }

    @Test
    fun darkModeAndLargeFontGiveTheSamePicture() {
        val dark = context.createConfigurationContext(
            Configuration(context.resources.configuration).apply {
                fontScale = 2f
                densityDpi = 320
                uiMode = Configuration.UI_MODE_NIGHT_YES
            },
        )
        val all = backupSet()
        fun draw(from: android.content.Context, day: Devotional) = drawSharePicture(from, day).asAndroidBitmap()
        assertTrue(draw(context, all.first()).sameAs(draw(dark, all.first())))
        assertFalse(draw(context, all.first()).sameAs(draw(context, all.last())))
    }

    private companion object {
        // Far ahead, so every devotional in the backup set is checked, including ones added later.
        const val LAST_DAY = "2099-12-31"
    }
}
