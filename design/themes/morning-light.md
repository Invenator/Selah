# Theme 3: Morning Light

Warm and welcoming, like a sunrise. A short "Today's path" leads through the verse, the devotional and a prayer.

## Colours

| Role | Dawn (light) | Dusk (dark) | Used for |
| --- | --- | --- | --- |
| Background | `#FFF8F1` | `#1B1A24` | Page |
| Card | `#FFFFFF` with warm shadow | `#262433` | Cards, rows, path |
| Text | `#2B2420` | `#F3EEE8` | Body, titles |
| Muted text | `#6E625A` | `#B3AAB8` | Dates, notes |
| Header muted | `#5F544D` | `#B3AAB8` | Text on the sunrise header |
| Accent | `#B4492A` | `#F2A27E` | Buttons, links, icons |
| Done tick | `#3F7D5A` | `#8CCFA8` | Read ticks |
| Outline | `#9A8E85` | `#7A7390` | Control borders |
| Verse card | `#FFF1E6` | `#2E2A3C` | Key verse, notes |
| Sun gold | `#FFD700` | `#FFD700` | Today and the sun only |
| Hairline | `#F1E7DD` | `#34313F` | Dividers (decoration only) |

## Header sky (165 degree gradient, decoration only)

| Time | Dawn | Dusk |
| --- | --- | --- |
| Morning | `#E6E2F5` 0%, `#FBD3D0` 50%, `#FFE3C7` 100% | `#2A2540` 0%, `#3B2A3A` 100% |
| Afternoon | `#FFF1DC` 0%, `#FFE3C7` 55%, `#FFEBDD` 100% | `#2E2A45` 0%, `#3B2E3E` 100% |
| Evening | `#DCD6F0` 0%, `#E6E2F5` 40%, `#FBD3D0` 100% | `#201D33` 0%, `#2A2540` 55%, `#3B2A3A` 100% |

## Type (iPhone)

| Role | Font | Size / line (pt) |
| --- | --- | --- |
| Greeting | Fraunces 500 | 36 / 42 |
| Title | Fraunces 600 | 28 / 34 (26 to 34 with text size) |
| Large title | Fraunces 600 | 34 / 41 |
| Key verse | Fraunces | 18 / 27 (16 to 24 with text size) |
| Blessing | Fraunces italic | 20 / 29 |
| Body | Nunito Sans | 17 / 26. Sizes 15, 16, 17, 20, 23 |
| Label | Nunito Sans 700 | 14 to 16, sentence case |
| Caption | Nunito Sans | 13 / 18 |

## Space, shape and motion

- 8 pt grid. 20 pt side margins. 18 to 20 pt card padding.
- Corners: cards 24, buttons 16, sheets 28. Chips, day markers and the tab bar are fully round.
- Soft warm shadows on cards.
- Pages and sheets slide in over 250 to 300 ms with a slight spring. With Reduce Motion, nothing moves.

## Android changes

| What | iPhone | Android |
| --- | --- | --- |
| Reading body | 17 pt, line 1.55 | 16 sp, line 1.55 |
| Five text sizes | 15, 16, 17, 20, 23 | 14, 15, 16, 19, 22 |
| Key verse and blessing | 18 and 20 pt | 17 and 19 sp |
| System font size | in-app sizes only in this mockup | follows Android up to 200% |
| Touch targets | 44 x 44 pt | 48 x 48 dp |
| Navigation | floating glass bar, 64 pt | solid bar, 64 dp plus gesture area |
| Pressed buttons | 16 pt corners | 16 dp, tightening to 10 dp |
| Time picker | wheel | clock face dialog, 28 dp corners |

On Today, the calendar button sits inside the week strip on both phones. The Android mockup still shows it at the top right (changed by David, 2026-12-29).

New colours for Android parts:

| Token | Dawn | Dusk | Used for |
| --- | --- | --- | --- |
| Bar container | `#FCEFE4` | `#24222F` | Navigation bar, scrolled top bar |
| Active pill | `#F6D9CC` | `#56403E` | Chosen tab, chosen time field |
| Segment, not chosen | `#F3E1D5` | `#3A3547` | Text size, appearance |
| Switch, off | `#F3E9DF` | `#302D3D` | Switch track |
| Snackbar | `#3A302A` | `#F3EEE8` | Reminder refused |
| Snackbar action | `#F2A27E` | `#A33F22` | Open Settings |

## Notes

- "Today's path" and "Day complete" come after the beta. Add them to the ui-flows spec before building.
- Read times (1, 4 and 2 minutes) are estimates. Read ticks stay on the phone, with no streaks or counts.
- The mockups show one reminder. The app has two switches: the daily alert (5:30 AM, on by default) and the personal reminder (off until set; the picker opens at 6:30 AM).
- Counts and calendar dots cover only devotionals that have opened, never upcoming ones.
