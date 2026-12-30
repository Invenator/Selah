# local-apk-copies Specification

## Purpose
Keeping the Android app files built on a computer, so an earlier one can still be shared.

## Requirements

### Requirement: Built APKs are kept
The Android build SHALL copy each APK it packages to `apps/android/apks/`, under a name holding the date and time. Git MUST ignore the folder.

#### Scenario: A build that works
- **WHEN** a debug or release APK is packaged
- **THEN** a new dated copy is in the folder and Git does not show it

#### Scenario: A clean
- **WHEN** `./gradlew clean` runs
- **THEN** the kept copies remain
