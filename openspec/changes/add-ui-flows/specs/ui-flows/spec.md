# ui-flows Specification

## Purpose

Defines the beta's user flows, the screens each flow needs, and how the iOS and Android views may differ, so the mockups and both apps follow one list.

## ADDED Requirements

### Requirement: Six beta flows
The beta SHALL support these flows: first open, read today, browse the past, reading comfort, share, and daily reminder. It MUST NOT include accounts, payments, community features, push, audio or a full Bible reader.

#### Scenario: Checking scope
- **WHEN** a screen or feature is proposed
- **THEN** it belongs to one of the six flows, or it is out of scope for the beta

### Requirement: First open
On first launch the app SHALL show a short welcome once, then today's devotional. The first sync SHALL happen without the user doing anything, and a loading state SHALL show while it runs.

#### Scenario: First launch with a connection
- **WHEN** the user opens the app for the first time
- **THEN** they see the welcome, then today's devotional

### Requirement: Read today
The Today screen SHALL show, in this order: the title, the series, the key verse with its reference, the body, the readings as references only, the prayer points, the blessing, and the author. It MUST show within 1 second of a cold start.

#### Scenario: Cold start after the first sync
- **WHEN** the user opens the app with no connection
- **THEN** today's devotional shows from stored data

### Requirement: Browse the past
The app SHALL list past devotionals by date, newest first, and open any of them in the Reader. The Reader SHALL use the same layout as Today.

#### Scenario: Opening a past devotional
- **WHEN** the user picks a date in the list
- **THEN** that devotional opens in the Reader, and back returns to the list at the same place

### Requirement: Reading comfort
The user SHALL be able to change the text size and switch between light and dark. The choice MUST be kept between launches. Dark mode SHALL follow the system by default, with an in-app override.

#### Scenario: Larger text
- **WHEN** the user raises the text size in the Reader or Settings
- **THEN** the body, the key verse and the prayer points grow, and the setting persists

### Requirement: Share
The user SHALL be able to share a devotional from the Reader through the platform's share sheet, after seeing a preview of what will be sent.

#### Scenario: Sharing today's devotional
- **WHEN** the user taps Share on today's devotional
- **THEN** a preview shows, and the system share sheet opens on confirm

### Requirement: Daily reminder
The user SHALL be able to turn on a daily reminder, pick a time, and turn it off. The app SHALL ask for notification permission only when the user turns the reminder on, and SHALL explain what happens if permission is refused.

#### Scenario: Permission refused
- **WHEN** the user turns on the reminder and refuses permission
- **THEN** the reminder stays off and a message explains how to allow it in system settings

### Requirement: Screens
The beta SHALL have these screens: Welcome, Today, Past list, Reader, Settings (text size, dark mode, reminder, about), Share preview, and the states Empty (nothing for today), Offline and Sync error.

#### Scenario: Round 1 mockups
- **WHEN** the first mockups are made
- **THEN** they cover Today, Past list, Reader with text size, Settings and Share, plus a flow map, and the rest follow in round 2

### Requirement: Platform differences
Content, order and wording SHALL be the same on iOS and Android. Navigation, back behaviour, bars, switches, permission prompts and the share sheet MAY follow each platform's own style. Text size SHALL respect the system font setting on both.

#### Scenario: Back from the Reader
- **WHEN** the user goes back from the Reader
- **THEN** iOS uses the edge swipe or back button, and Android uses the system back gesture, and both land on the list
