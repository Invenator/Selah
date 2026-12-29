# Spec Delta

## ADDED Requirements

### Requirement: Main navigation
The app SHALL have a bar with Today, Past and Settings. Each SHALL keep its place when the user moves to another and back.

#### Scenario: Leaving the Past list
- **WHEN** the user scrolls the Past list, opens Today, then returns to Past
- **THEN** the list is where they left it

#### Scenario: Back on Android
- **WHEN** the user goes back from Past or Settings on Android
- **THEN** Today shows

### Requirement: Choosing a day
The user SHALL be able to open a day's devotional from a week strip on Today and from a month calendar on Today and Past. On Today, the button for the calendar SHALL be in the week strip. Only days with an opened devotional SHALL be selectable.

#### Scenario: Opened day
- **WHEN** the user picks a past day that has a devotional
- **THEN** that devotional opens in the Reader

#### Scenario: Past day with no devotional
- **WHEN** a past day has no devotional
- **THEN** it has no mark and cannot be picked

#### Scenario: Future day
- **WHEN** the calendar or week strip shows a future day
- **THEN** it cannot be picked, and looks the same whether or not a devotional is saved for it

### Requirement: Saved count
When Past shows how many devotionals are saved, the count SHALL cover only opened ones.

#### Scenario: Upcoming devotionals are saved
- **WHEN** 18 devotionals have opened and more are saved for later days
- **THEN** the count is 18

## MODIFIED Requirements

### Requirement: Share
The user SHALL be able to share a devotional from the Reader through the platform's share sheet, after seeing a preview of what will be sent. The share SHALL contain a square picture with the whole key verse, its reference and translation, the date and the title, together with the core's sharing text.

#### Scenario: Sharing today's devotional
- **WHEN** the user taps Share on today's devotional
- **THEN** a preview shows, and the system share sheet opens on confirm

#### Scenario: Long key verse
- **WHEN** the key verse is long
- **THEN** its text gets smaller so the whole verse fits in the picture

#### Scenario: Dark mode
- **WHEN** the app is in dark mode
- **THEN** the shared picture still uses the light colours
