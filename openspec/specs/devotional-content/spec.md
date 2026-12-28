# devotional-content Specification

## Purpose

Defines how daily devotionals are stored in the repo, so the import tool, the API and the apps all read the same shape.

## Requirements

### Requirement: One file per day
Each devotional that has a date SHALL be one Markdown file at `content/devotionals/YYYY-MM-DD.md`, and no two files MAY share a date.

#### Scenario: Looking up a day
- **WHEN** a tool needs the devotional for 2026-12-18
- **THEN** it reads `content/devotionals/2026-12-18.md`

### Requirement: Undated devotionals
A devotional with no date yet SHALL be kept at `content/devotionals/undated/<title-in-lowercase-with-hyphens>.md`, with no `date` field. The apps MUST NOT show it.

#### Scenario: An extra devotional
- **WHEN** a devotional has not been given a date
- **THEN** it is stored under `undated/` and no app shows it

### Requirement: Fields at the top
Each file SHALL start with YAML holding `date`, `title`, `series`, `author`, `key_verse` (`reference`, `translation`, `text`), `blessing`, `prayer_points` (an ordered list) and `readings` (an ordered list of `book` and `chapter`). An undated devotional holds every field except `date`.

#### Scenario: Reading the fields
- **WHEN** a file is parsed
- **THEN** every field above is present (no `date` if undated) and `prayer_points` and `readings` keep their written order

### Requirement: Body is Markdown
The text after the YAML SHALL be the reflection only, in Markdown. Bold, italic, paragraphs and numbered lists MUST be preserved from the pastor's text.

#### Scenario: WhatsApp formatting
- **WHEN** the pastor's text has `*Overcarefulness.*` (bold in WhatsApp)
- **THEN** the body has `**Overcarefulness.**`

### Requirement: Original text is kept
The unchanged original SHALL be kept in `content/devotionals/raw/`: WhatsApp text as `.txt`, a Word document as `.docx`. It is named `YYYY-MM-DD`, or after the Markdown file if the devotional is undated.

#### Scenario: Testing the importer
- **WHEN** the import tool is tested
- **THEN** it can convert a `.txt` original and compare the result with the Markdown file

### Requirement: No Bible text beyond the key verse
Readings MUST be references only. Only the key verse text is stored.

#### Scenario: Readings
- **WHEN** a file lists `Genesis 13`
- **THEN** it holds the book and chapter, not the chapter's text
