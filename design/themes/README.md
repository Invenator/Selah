# Theme design notes

The Pastor picked **Morning Light** (reported 2026-12-27). [morning-light.md](morning-light.md) is the design sheet. The other two stay here for reference.

| Theme | In one line | Notes |
| --- | --- | --- |
| Embassy Gold | The church's black and gold on calm reading pages | [embassy-gold.md](embassy-gold.md) |
| Quiet Sanctuary | Still and bookish, type and thin lines, no cards | [quiet-sanctuary.md](quiet-sanctuary.md) |
| Morning Light | Warm, like a sunrise, with a short daily path | [morning-light.md](morning-light.md) |

Values were copied on 2026-12-22 from the token boards on each theme's canvas. See [../mockups/](../mockups/) for the canvases.

## What all three share

- The six flows in `openspec/changes/add-ui-flows`: first open, read today, browse the past, reading comfort, share, daily reminder.
- Key verse in KJV in the mockups. The app uses the translation the Pastor quotes. Readings are references only, with no Bible text.
- Light and dark, five text sizes, and text that passes WCAG AA contrast.
- 8-point grid. Touch targets at least 44 x 44 pt on iPhone and 48 x 48 dp on Android.
- Android keeps each theme's colours and fonts. It does not use wallpaper (dynamic) colours.

## Units

`pt` is the iPhone unit. On Android, `dp` is for layout and `sp` is for text, so text follows the phone's font setting.

## Still open

- "Today's path" and "Day complete" come after the beta. Add them to the ui-flows spec first.
- Confirm the gold `#FFD700` against church site captures and the logo.
- Fonts: Fraunces and Nunito Sans are under the open OFL licence, stored with the Android app. The iPhone app needs the same files and licences.
