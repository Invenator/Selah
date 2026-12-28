# phone-library Specification

## Purpose

Defines what the shared core keeps on the phone and what it promises both apps, so iPhone and Android behave the same.

## ADDED Requirements

### Requirement: Today follows the user's date
The core SHALL return the devotional for the local date the app passes in. The new devotional MUST be available from 12:00 AM in the user's own time zone.

#### Scenario: Midnight passes
- **WHEN** the phone's date changes from February 1 to February 2
- **THEN** Today shows the February 2 devotional

### Requirement: Later devotionals stay hidden
The core MUST NOT return, list or count a devotional dated after the user's local date.

#### Scenario: Asking for tomorrow
- **WHEN** tomorrow's devotional is saved and an app asks for it
- **THEN** the core returns nothing

### Requirement: Reading works offline
Saved devotionals and settings SHALL be read from the phone, with no network connection.

#### Scenario: Airplane mode
- **WHEN** the app opens with no connection
- **THEN** today's saved devotional shows

### Requirement: Backup set
Until the server is live, the app SHALL carry a backup set of devotionals. Text from the server MUST replace the backup text for the same date, and the backup set MUST NOT replace server text.

#### Scenario: Server sends the same date
- **WHEN** a sync brings a devotional for a date in the backup set
- **THEN** the server's text shows, also after the app restarts

### Requirement: Sync asks only for changes
After the first sync, the core SHALL ask the API only for devotionals changed since the last one. A failed or unreadable reply MUST leave saved devotionals unchanged.

#### Scenario: Broken reply
- **WHEN** the API's reply can't be read
- **THEN** the sync reports an error and nothing saved is lost
