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

#### Scenario: A new dated file has the title of an undated devotional
- **WHEN** a dated file's name is not in the database, and one stored devotional with no date and no file has its title
- **THEN** that stored devotional gets the new file name and date, and phones get it on their next sync

#### Scenario: It is not clear which devotional got the date
- **WHEN** several stored devotionals with no date match the title, or two new files match the same one
- **THEN** the tool names them and loads nothing

#### Scenario: An undated file left behind
- **WHEN** a dated file and a file under `undated/` have the same title
- **THEN** the tool names both and loads nothing

#### Scenario: A stored devotional whose file is gone
- **WHEN** the database holds a devotional that has no file
- **THEN** the tool lists it and leaves it alone

#### Scenario: A broken file
- **WHEN** one file is missing a field
- **THEN** the tool names the file and field, and loads nothing

#### Scenario: Empty prayer points or readings
- **WHEN** a file's `prayer_points` or `readings` list is empty
- **THEN** the tool names the file and field, and loads nothing

#### Scenario: An undated file named like a date
- **WHEN** a file under `undated/` has a date as its name
- **THEN** the tool names it and loads nothing, because it would replace that day's devotional

### Requirement: Ask before writing to another computer
Before writing to a database that is not on the same computer, the import tool SHALL show its host and wait for a person to agree. It MUST NOT show the user name or password.

#### Scenario: A remote database
- **WHEN** a person loads into a database on another computer
- **THEN** the tool shows the host, and writes nothing unless they type yes

#### Scenario: Nobody to answer
- **WHEN** the tool is not run in a terminal
- **THEN** it writes nothing to a remote database

### Requirement: Encrypted database connection
A connection to a database that is not on the same computer SHALL be encrypted, with the certificate checked. If that is not possible, it SHALL fail.

#### Scenario: Encryption not offered
- **WHEN** a remote database does not offer encryption, or its certificate is not trusted
- **THEN** the connection fails before any login or devotional is sent
