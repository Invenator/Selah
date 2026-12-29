# daily-alert Specification

## Purpose

Defines the daily alert and the personal reminder, so both apps and the server behave the same way.

## ADDED Requirements

### Requirement: Daily alert time
The daily alert SHALL arrive at 5:30 AM in the phone's current time zone, only on days that have a devotional. Both apps SHALL title it "Today's devotional is ready", with the text "Take a few quiet minutes with God.", and opening it SHALL show Today.

#### Scenario: Two time zones
- **WHEN** one person is in Toronto and another is in Lagos
- **THEN** each gets the alert at 5:30 AM their own time

#### Scenario: No devotional
- **WHEN** a day has no devotional
- **THEN** no alert is sent

### Requirement: Turning the daily alert off
When the daily alert is off, the app MUST NOT show it, even if a message still reaches the phone.

#### Scenario: Message already on its way
- **WHEN** someone turns the alert off just before 5:30 AM
- **THEN** no alert shows

### Requirement: One alert a day
The app SHALL show the daily alert at most once for each date, and SHALL ignore a message whose date is not the phone's current date.

#### Scenario: Message sent twice
- **WHEN** the same day's message arrives twice
- **THEN** one alert shows

#### Scenario: Phone was offline
- **WHEN** a phone reconnects the next day
- **THEN** yesterday's alert does not show

#### Scenario: Flying west after the alert
- **WHEN** the alert has shown and the phone moves to a time zone where 5:30 AM on that date is still to come
- **THEN** the alert does not show again

### Requirement: Sending on each platform
Android SHALL get the daily alert through Firebase. The iPhone SHALL set its own from saved devotionals until the church's Apple account exists. A platform MUST NOT use both.

#### Scenario: iPhone offline
- **WHEN** an iPhone has the day's devotional saved and has no connection at 5:30 AM
- **THEN** the alert still arrives

### Requirement: Personal reminder
The user SHALL be able to set one personal reminder at any time of day, change it and turn it off. The phone SHALL set it, separately from the daily alert. It SHALL come every day, with the title "Time for your devotional" and the text "Your reminder to read today."

#### Scenario: Both on
- **WHEN** the daily alert is on and a reminder is set for 8:00 PM
- **THEN** both arrive, each at its own time
