# Theme 2: Quiet Sanctuary

Still and bookish, like a prayer book. No cards or boxes: type, space and thin lines. A small gold dot sits beside the Selah name.

## Colours

| Role | Light | Dark | Used for |
| --- | --- | --- | --- |
| Background | `#F3F1EC` | `#151514` | Page |
| Surface | `#EAE7E0` | `#1F1F1D` | Sheets only |
| Text | `#24221F` | `#E7E3DC` | Titles and reading |
| Muted | `#66625B` | `#A29E96` | Dates, labels, values |
| Accent (sage) | `#4A5E50` | `#A3B8A7` | Today, selected states, buttons |
| Outline | `#8E8A82` | `#6A675F` | Control edges, size track |
| Hairline | `#D8D4CB` | `#2E2D2A` | Dividers (decoration only) |
| Text on accent | `#F3F1EC` | `#151514` | Button labels |
| Gold dot | `#FFD700` | `#FFD700` | Beside the wordmark only |

The gold dot is 1.2:1 on the light background, so it is decoration and never carries meaning.

## Type (iPhone)

| Role | Font | Size / line (pt) |
| --- | --- | --- |
| Large title | Newsreader 300 | 36 / 42 |
| Devotional title | Newsreader 300 | 32 / 38 (28 to 38 with text size) |
| Key verse, prayer, blessing | Newsreader 400, italic verse | 20 / 30 |
| Reading body | Newsreader 400 | 18 / 29. Sizes 16, 17, 18, 20, 23 |
| Settings rows | Newsreader 400 | 18 / 24, values in Poppins 14 |
| Section labels | Poppins 500 | 11, capitals, 0.16em spacing |
| Dates, notes | Poppins 400 | 12 to 14 |
| Buttons, tabs | Poppins 500 | 15 to 16, tabs 10 |
| Wordmark | Newsreader 400 | 24, with a 6 pt gold dot |

Line spacing has two choices: Comfortable (1.6) and Airy (1.8).

## Space, shape and motion

- 8 pt grid. 24 pt side margins. 40 to 56 pt between sections. Rows at least 56 pt tall.
- Hairlines (0.5 pt) between sections and rows. 12 pt corners on buttons.
- Slow fades of about 220 ms. Nothing bounces. With Reduce Motion, changes are instant.

## Android changes

| What | iPhone | Android |
| --- | --- | --- |
| Reading text | 18 pt, line 1.6 | 17 sp, line 1.6 |
| Five text sizes | 16, 17, 18, 20, 23 | 15, 16, 17, 19, 22 |
| Key verse, prayer, blessing | 20 pt | 19 sp |
| Smallest labels | 10 pt | 11 sp weekdays, 12 sp tabs |
| Small bar title | 17 pt | 22 sp |
| Outline | `#8E8A82` / `#6A675F` | `#7E7A72` / `#73706A` |
| Selected tint | sage at 11% light, 16% dark | solid `#D0D9CE` / `#36423A` |
| Touch targets | 44 x 44 pt | 48 x 48 dp |
| Settings rows | 56 pt, value on the right | 72 dp, value underneath |
| Bars | floating glass | flat, page colour, one hairline, hide while reading |
| Sheets | 40 pt corners, Close button | 28 dp top corners, drag handle |
| Message bar (new) | none | `#2E2C28` light, `#E7E3DC` dark |

## Notes

- Newsreader (free, OFL) is used for all reading. Poppins is only for small UI text.
- Daily reminder defaults to 7:00 AM. The person picks the time before the permission box.
- The bars should stay put when a screen reader is on.
