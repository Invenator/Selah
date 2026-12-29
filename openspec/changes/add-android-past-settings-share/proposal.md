# Proposal

## Why

The Android app only shows today's devotional. The beta on 2027-01-08 also promises past devotionals, reading comfort and sharing, and the core already has the functions they need.

## What Changes

- A bottom bar to move between Today, Past and Settings.
- A Past screen: every opened devotional, newest first, grouped by month.
- A Reader that opens any past devotional in the same layout as Today.
- Two ways to pick a day: a week strip on Today, and a month calendar opened from Today or Past.
- Text size and light or dark, changed from a sheet on Today, the Reader or Settings.
- A Settings screen with text size, appearance and About.
- Share: a preview, then Android's share sheet. It sends a square picture of the key verse with the core's sharing text.

Not in this change: the daily alert and personal reminder controls (they come with `add-daily-alert-and-saving-ahead`), read ticks, "Today's path" and "Day complete".

## Capabilities

### New Capabilities
None.

### Modified Capabilities
- `ui-flows`: Share says what is sent. New requirements cover picking a day from the week strip or calendar, and the main navigation.

## Impact

- `apps/android` only: new `past`, `reader`, `settings` and `share` folders, and small changes to Today and `MainActivity`.
- No new dependency and no change to the core's public functions.
- iOS: `ui-flows` covers both apps, so Greatness needs to agree with the Share change before iOS builds it.
