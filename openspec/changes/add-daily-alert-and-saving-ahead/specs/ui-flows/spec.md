# ui-flows Specification

## MODIFIED Requirements

### Requirement: Alerts
Settings SHALL have two separate controls: the daily alert, on by default once permission is given, and a personal reminder, off until the user picks a time. The app SHALL ask for notification permission after the welcome, and again when the user turns on either control without permission. If that gives permission for the first time, only the control the user turned on SHALL turn on. If permission was refused, it SHALL explain how to allow it in system settings.

#### Scenario: Permission refused
- **WHEN** the user turns on an alert and permission is refused
- **THEN** the control stays off and a message explains how to allow it in system settings

#### Scenario: Allowed later in system settings
- **WHEN** permission was refused for the control the user turned on, and they then allow notifications in system settings
- **THEN** that control turns on, and the other stays off

#### Scenario: Only one alert wanted
- **WHEN** the user turns the daily alert off and keeps the personal reminder
- **THEN** only the personal reminder arrives

#### Scenario: Reminder turned on after "Not now"
- **WHEN** the user chose "Not now" after the welcome, later turns on the personal reminder and allows notifications
- **THEN** the personal reminder is on and the daily alert stays off
