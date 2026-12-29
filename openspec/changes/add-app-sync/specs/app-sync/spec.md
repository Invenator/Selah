# app-sync Specification

## Purpose

Defines when the apps ask the server for devotionals, what people see meanwhile, and where the server's address comes from.

## ADDED Requirements

### Requirement: Sync on opening
The apps SHALL ask the server for changes each time they open or come back to the front, at most once every 15 minutes after a sync that worked. It SHALL run in the background. Saved devotionals MUST show without waiting for it.

#### Scenario: A corrected devotional
- **WHEN** the server has a correction and the user opens the app with a connection
- **THEN** the saved text shows at once, and the correction replaces it without a restart

#### Scenario: A corrected past devotional
- **WHEN** a sync brings a correction for a day that is open in the Reader, or was opened before
- **THEN** the Reader shows the corrected text without a restart

#### Scenario: Coming back soon after
- **WHEN** the user leaves and returns 5 minutes after a sync that worked
- **THEN** the app doesn't ask the server again

### Requirement: New days reach the alerts
After a sync brings devotionals, the iPhone app SHALL set its daily alerts again from the saved days.

#### Scenario: A new day arrives
- **WHEN** a sync saves a devotional for tomorrow
- **THEN** the iPhone has an alert set for tomorrow, if the daily alert is on

### Requirement: Waiting for the first check
When today has no saved devotional and the first check since the app started is still running, Today SHALL show that it is loading.

#### Scenario: New phone with a connection
- **WHEN** the app opens for the first time and today's devotional is only on the server
- **THEN** Today shows it is loading, then today's devotional, without first saying it isn't here

### Requirement: A sync that fails
A failed sync MUST NOT change saved devotionals or get in the way of reading. When today has no saved devotional, Today SHALL say that new devotionals couldn't be fetched and offer to try again.

#### Scenario: Offline with today's devotional saved
- **WHEN** the app opens with no connection
- **THEN** today's devotional shows, with no message about the connection

#### Scenario: Offline without today's devotional
- **WHEN** the app opens with no connection and today has no saved devotional
- **THEN** Today says it couldn't get new devotionals, and Try again asks the server at once

#### Scenario: Coming back during a check that fails
- **WHEN** a check is running, the user taps Try again or returns at least 5 seconds after it began, and that check then fails
- **THEN** the app asks the server once more before it shows a failure

### Requirement: Server address outside the repo
Both apps SHALL read the server's address from `apps/api-url.txt`, which Git MUST ignore. A build without the file SHALL work from saved devotionals only.

#### Scenario: Building without the file
- **WHEN** GitHub builds the apps without the file
- **THEN** both builds pass, and the apps never contact a server
