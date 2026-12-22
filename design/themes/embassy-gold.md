# Theme 1: Embassy Gold

The church's black and gold, used sparingly on calm reading pages. Gold marks today, the key verse and the main button.

## Colours

| Role | Light | Dark | Used for |
| --- | --- | --- | --- |
| Background | `#FAF7F0` | `#121110` | Page |
| Surface | `#F3EEE3` | `#1D1B18` | Key verse card, settings groups |
| Surface 2 | `#E9E2D4` | `#2A2722` | Segment tracks, time pill |
| Ink | `#1A1712` | `#EEE9DF` | Titles and reading text |
| Ink 2 | `#5C5446` | `#B8B0A1` | Dates, series, captions |
| Ink 3 | `#736B5C` | `#958D7E` | Weekday letters, chevrons |
| Hairline | `#E4DDCE` | `#322E28` | Dividers |
| Gold | `#FFD700` | `#FFD700` | Today, key verse tab, main button |
| Deep gold | `#7A5C00` | `#FFD700` | Gold text, selected tab |
| Text on gold | `#1A1712` | `#1A1712` | Labels on gold buttons |

On light backgrounds, bright gold is a fill only (1.3:1 as text). Use dark text on it and a thin deep-gold ring.

## Type (iPhone)

| Role | Font | Size / line (pt) |
| --- | --- | --- |
| Large title | Epilogue 600 | 32 / 38 |
| Greeting | Epilogue 600 | 30 / 36 |
| Devotional title | Epilogue 600 | 28 / 34 (24 to 34 with text size) |
| Key verse, blessing | Literata 400 | 19 / 28 |
| Reading body | Literata 400 | 17 / 26. Sizes 15, 16, 17, 20, 23 |
| UI text | Poppins 400 to 600 | 16, 15, 13 |
| Section label | Poppins 600 | 11, spaced capitals |
| Tab label | Poppins 500 to 600 | 11 |

## Space and shape

- 8 pt grid, 4 pt for tight pairs. 20 pt side margins.
- Corners 16 on cards. Buttons and chips are full pills. Sheets use the iPhone default.
- Hairlines instead of boxes.

## Android changes

| What | iPhone | Android |
| --- | --- | --- |
| Reading body | 17 pt, line 1.55 | 16 sp, line 1.5 |
| Five text sizes | 15, 16, 17, 20, 23 | 14, 15, 16, 19, 22 |
| Key verse, blessing | 19 pt | 18 sp |
| Large title | 32 pt | 28 sp |
| Side margins | 20 pt | 16 dp |
| Touch targets | 44 x 44 pt | 48 x 48 dp |
| Gold container, dark (new) | none | `#5C4A00`, active tab pill |
| Outline (new) | hairlines only | `#736B5C` light, `#958D7E` dark |
| Navigation bar | floating glass | solid Surface |
| App bar on scroll | blurred page colour | tints to Surface |
| Sheets | system default | 28 dp top corners, drag handle |
| Snackbar (new) | none | `#2E2B26` with gold action, inverted in dark |

## Notes

- Literata (a free serif for long reading) is the body default. Poppins is the alternative.
- Daily reminder defaults to 7:00 AM.
