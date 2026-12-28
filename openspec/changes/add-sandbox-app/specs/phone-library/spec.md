# phone-library Specification

## Purpose

Defines how the shared core stores and syncs devotionals, so iPhone and Android behave the same. When each devotional opens is in `saving-ahead`.

## ADDED Requirements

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
