# Theme design notes

Three candidate looks for Selah. The Pastor has **not picked one yet**, so none of these is the design sheet.

| Theme | In one line | Notes |
| --- | --- | --- |
| Embassy Gold | The church's black and gold on calm reading pages | [embassy-gold.md](embassy-gold.md) |
| Quiet Sanctuary | Still and bookish, type and thin lines, no cards | [quiet-sanctuary.md](quiet-sanctuary.md) |
| Morning Light | Warm, like a sunrise, with a short daily path | [morning-light.md](morning-light.md) |

Values were copied on 2026-12-22 from the token boards on each theme's canvas. See [../mockups/](../mockups/) for the canvases.

## What all three share

- The six flows in `openspec/changes/add-ui-flows`: first open, read today, browse the past, reading comfort, share, daily reminder.
- Key verse in KJV. Readings are references only, with no Bible text.
- Light and dark, five text sizes, and text that passes WCAG AA contrast.
- 8-point grid. Touch targets at least 44 x 44 pt on iPhone and 48 x 48 dp on Android.
- Android keeps each theme's colours and fonts. It does not use wallpaper (dynamic) colours.

## Units

`pt` is the iPhone unit. On Android, `dp` is for layout and `sp` is for text, so text follows the phone's font setting.

## Open before design lock

- Which theme, or which mix.
- Morning Light adds "Today's path" and "Day complete". Quiet Sanctuary adds a line spacing choice. Neither is in the ui-flows spec yet, so add them there first if chosen.
- Confirm the gold `#FFD700` against church site captures and the logo.
- Check font licences before bundling any font in the apps.
