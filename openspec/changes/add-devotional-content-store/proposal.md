# Proposal

## Why

Selah has no devotional content in the repo. The `crates/import` tool, the API, the database and the app screens all need real devotionals to build and test against, and the UI mockups need to know exactly which parts a devotional has. The only sample so far ("Check with God") was shared in chat and never committed.

## What Changes

- New folder `content/devotionals/` holds one Markdown file per day, named `YYYY-MM-DD.md`.
- Each file has structured fields at the top (date, title, series, author, key verse, blessing, prayer points, readings) and the devotional's body below, in Markdown.
- `content/devotionals/raw/` keeps the original WhatsApp text the pastor sent, unchanged, so the import tool can be tested against it.
- First entry: 2026-12-18, "It is time to go forward".
- WhatsApp formatting maps to Markdown: `*bold*` becomes `**bold**`, `_italic_` becomes `*italic*`.

## Capabilities

### New Capabilities
- `devotional-content`: the file format and rules for devotional files in the repo.

### Modified Capabilities
None.

## Impact

- New files only: `content/devotionals/`, and this change. No code, CI, hooks or dependencies change.
- Later work reads these files: `crates/import` (convert and load Postgres) and the apps' bundled sample data.
- Open issue: this devotional quotes **NKJV**, which is not public domain. See design.md.
