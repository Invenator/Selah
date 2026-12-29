# Design

## Context

See proposal.md for why. The Android app has one activity, one ViewModel and one screen (Today). The core already offers `past`, `devotional`, `settings`, `save_settings` and `share_text`, so screens only have to call them. The Morning Light Android mockup is the reference for layout and wording.

## Goals / Non-Goals

**Goals:** three small pull requests (Past, Settings, Share), each usable on its own.

**Non-Goals:** alerts, sync, tablets, and any change to the core.

## Decisions

- **Navigation is plain Compose state,** kept across rotation. There are three tabs and one page on top, so a navigation library would be a new dependency for little gain.
- **The Reader reuses Today's sections.** The shared content moves into one function that both pages call, so the layouts cannot drift apart.
- **One list of opened days** from `past(today)` feeds the Past list, the week strip and the calendar. The apps never ask for later days, so nothing on screen can hint at them.
- **Settings are saved through the core,** by re-reading them and changing one value, so a text size change cannot overwrite alert settings. One shared holder feeds the theme and every page, so a change shows at once.
- **The calendar button sits at the end of the week strip,** as on the iPhone, next to the days it opens.
- **Today's top row holds the text and share buttons.** The mockup puts text and share on a separate reading page reached through "Today's path". That page comes after the beta, and Today already shows the whole devotional.
- **The picture is drawn by the app at a fixed size,** ignoring dark mode and the phone's font size, and saved in the app's cache. A `FileProvider` gives the chosen app temporary read access. `FileProvider` is in `androidx.core`, which the app already uses.
- **Alert controls are left out of Settings** instead of shown as switches that do nothing.

## Risks / Trade-offs

- [Some apps drop the text or the picture] → The picture carries the verse, title and church name, so it works alone.
- [Reading every past devotional to build the list gets slow] → Fine for the beta's few weeks. Measure with a year of entries, and tell Greatness if it is slow.
- [The app follows the phone's date, and some days have no devotional] → To test another day, change the date on the emulator or phone.
- [Pull requests are stacked on #46] → Merge in order, and point each at `main` once the one before it is merged.
