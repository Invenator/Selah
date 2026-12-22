# Design

## Context

`docs/ARCHITECTURE.md` defines four tables: `authors`, `devotionals`, `prayer_points`, `readings`. The pastor sends text through WhatsApp, where `*x*` is bold and `_x_` is italic. The repo is public, and the devotional text has no license yet (risk R6, decision 0003).

## Goals / Non-Goals

**Goals:**
- Every field of the data model has one obvious place in the file.
- The body keeps the pastor's formatting, so the UI knows what it must render.
- Files are easy to read and review by hand.

**Non-Goals:**
- No import code (that is `crates/import`).
- No decision on the devotional text's license.

## Decisions

- **One Markdown file per day, with YAML at the top.** Fields map to tables: top-level fields to `devotionals` and `authors`, `prayer_points` and `readings` lists to their tables (list order is the `order` column).
- **Body holds only the reflection.** The title, series, key verse, blessing, prayer points and readings are fields, so the UI can lay them out as separate components.
- **Formatting subset the UI must render in the body:** paragraphs, bold, italic, numbered lists. Nothing else appears in the first sample.
- **Raw text kept next to the converted file.** It is the test input for the import tool.
- **Prayer-point wording is verbatim, minus list punctuation** (the trailing `;` and `; and`).
- **The sign-off "Shalom. Pastor Bod" becomes the `author` field.** "Shalom" is not stored yet; a fixed closing in the UI can supply it.
- **Title kept as sent (capitals).** The UI decides how to show it.

## Risks / Trade-offs

- [Key verse is NKJV, but the data model assumed KJV, which is public domain] → Stored as sent. Add the license question to R6 and ask the pastor which translation the app should show. If it must be KJV, replace the verse text before the beta.
- [Devotional text has no license, and the repo is public] → Same as R6, settled after the beta.
- [Front-matter field names may change once `crates/import` exists] → Acceptable; change them in an OpenSpec change then.
