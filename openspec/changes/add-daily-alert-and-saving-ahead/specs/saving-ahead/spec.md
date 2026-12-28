# saving-ahead Specification

## Purpose

Defines what the phone saves ahead and when each devotional opens.

## ADDED Requirements

### Requirement: Save upcoming devotionals
Each sync SHALL save every past and upcoming devotional the server returns, and replace days that changed.

#### Scenario: Offline on the day
- **WHEN** a phone synced last week and has no connection today
- **THEN** today's devotional opens from the phone

### Requirement: Opening at midnight
A devotional SHALL open at midnight in the phone's current time zone on its date. Once opened on a phone it SHALL stay open.

#### Scenario: Travelling west
- **WHEN** a devotional has opened and the phone moves to a time zone where it is still yesterday
- **THEN** that devotional can still be read

### Requirement: Upcoming devotionals stay hidden
Until a devotional opens, no screen, list, count, calendar mark, message, share or alert SHALL show it or hint that it exists.

#### Scenario: Saved count
- **WHEN** 18 devotionals have opened and 60 more are saved
- **THEN** any count the app shows is 18

#### Scenario: Future date
- **WHEN** the user picks a future date in the calendar
- **THEN** it cannot be opened and looks the same whether or not a devotional is saved
