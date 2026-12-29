package org.godsembassy.selah.share

import android.content.ClipData
import android.content.Context
import android.content.Intent
import android.graphics.Bitmap
import android.net.Uri
import androidx.compose.ui.graphics.ImageBitmap
import androidx.compose.ui.graphics.asAndroidBitmap
import androidx.core.content.FileProvider
import java.io.File
import java.io.IOException

private const val PNG = "image/png"
private const val ONE_DAY = 24 * 60 * 60 * 1000L

// Saves the picture where other apps may read it, but only the one the person picks.
// The folder matches res/xml/share_paths.xml. Older pictures are cleared once nobody needs them.
@Throws(IOException::class)
fun savePicture(context: Context, picture: ImageBitmap, date: String): Uri {
    val folder = File(context.cacheDir, "share").apply { mkdirs() }
    val old = System.currentTimeMillis() - ONE_DAY
    folder.listFiles()?.filter { it.lastModified() < old }?.forEach { it.delete() }

    // Written under another name first, so an app still reading the last copy never gets half a file.
    val unfinished = File.createTempFile("picture", null, folder)
    unfinished.outputStream().use {
        if (!picture.asAndroidBitmap().compress(Bitmap.CompressFormat.PNG, 100, it)) {
            throw IOException("The picture wasn't written")
        }
    }
    val file = File(folder, "selah-$date.png")
    if (!unfinished.renameTo(file)) throw IOException("The picture wasn't renamed")
    return FileProvider.getUriForFile(context, "${context.packageName}.share", file)
}

// Opens Android's own share sheet with the picture and the text.
fun openShareSheet(context: Context, share: ShareUiState.Ready) {
    val send = Intent(Intent.ACTION_SEND)
        .setType(PNG)
        .putExtra(Intent.EXTRA_STREAM, share.file)
        .putExtra(Intent.EXTRA_TEXT, share.text)
        .putExtra(Intent.EXTRA_SUBJECT, share.title) // used by email apps
        .addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION)
    // Gives Android's sheet the picture for its own small preview.
    send.clipData = ClipData(share.title, arrayOf(PNG), ClipData.Item(share.file))
    context.startActivity(Intent.createChooser(send, null))
}
