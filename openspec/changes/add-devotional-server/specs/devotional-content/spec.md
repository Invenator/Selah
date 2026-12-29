# devotional-content Specification

## MODIFIED Requirements

### Requirement: Original text is kept
The unchanged original text SHALL be kept in `content/devotionals/raw/`, as `.txt` for WhatsApp text, `.md` for a Google Docs export or `.docx` for a Word document. It SHALL be named `YYYY-MM-DD`, or after the Markdown file if the devotional is undated. Converting it MUST NOT lose, add or change any words of the devotional.

#### Scenario: Testing the importer
- **WHEN** an original has been converted
- **THEN** its words are compared with the Markdown file, and any difference is listed for a person to check

## ADDED Requirements

### Requirement: Key verse translation
The key verse SHALL keep the wording and translation the Pastor quotes, and `translation` SHALL name it.

#### Scenario: NKJV verse
- **WHEN** the Pastor quotes the NKJV
- **THEN** the file holds the NKJV wording and `translation: NKJV`

### Requirement: Import into the database
The import tool SHALL check every file before loading any, and SHALL store one devotional per date. It SHALL also store undated devotionals, with an empty date, matched by file name. Running it again SHALL update changed devotionals and leave unchanged ones alone. It MUST NOT be used on the production branch by hand.

#### Scenario: Running it twice
- **WHEN** the same files are imported twice
- **THEN** no copies are added and `updated_at` stays the same

#### Scenario: An undated file
- **WHEN** a file under `content/devotionals/undated/` is imported
- **THEN** it is stored with no date

#### Scenario: An undated devotional gets a date
- **WHEN** an undated file is given a date and imported again
- **THEN** the database holds that devotional once, with the date

#### Scenario: A broken file
- **WHEN** one file is missing a field
- **THEN** the tool names the file and field, and loads nothing
