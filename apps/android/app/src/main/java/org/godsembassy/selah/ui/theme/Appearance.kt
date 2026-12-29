package org.godsembassy.selah.ui.theme

import uniffi.selah_core.Appearance

// Light and Dark win over the phone's own setting. System, or not loaded yet, follows it.
fun useDarkTheme(appearance: Appearance?, phoneIsDark: Boolean): Boolean = when (appearance) {
    Appearance.LIGHT -> false
    Appearance.DARK -> true
    Appearance.SYSTEM, null -> phoneIsDark
}
