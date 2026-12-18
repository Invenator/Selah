# shared-core-bridge Specification

## Purpose

Lets the iPhone and Android apps share one Rust core, so that logic is written once and both apps show the same result.

## Requirements

### Requirement: Both apps show text from the core
The iPhone app and the Android app SHALL each show, on their first screen, the text returned by the shared core.

#### Scenario: iPhone launch
- **WHEN** the app is launched on an iPhone or iPhone simulator
- **THEN** the screen shows the core's text

#### Scenario: Android launch
- **WHEN** the app is launched on an Android phone or emulator
- **THEN** the screen shows the core's text

### Requirement: The text has one source
The text SHALL be defined only in the shared core, with no copy in either app's code.

#### Scenario: Text changes in the core
- **WHEN** the text is changed in the core and both apps are rebuilt
- **THEN** both apps show the new text

### Requirement: The bridge works offline
Showing the core's text MUST NOT require a network connection, server or database.

#### Scenario: Airplane mode
- **WHEN** either app is launched with no network
- **THEN** the core's text is shown

### Requirement: Builds from a clean checkout
Each app SHALL build from a fresh clone by following the steps in `README.md`, with all generated bindings and native libraries produced by the build and not committed.

#### Scenario: Fresh clone
- **WHEN** a developer follows the platform's steps on a fresh clone
- **THEN** the app builds and runs, and Git shows no generated files to commit

### Requirement: Android build meets Google Play requirements
The Android app SHALL target Android 16 (API level 36) or higher, and its native libraries MUST support 16 KB memory pages.

#### Scenario: Release check
- **WHEN** the built app's target level and library alignment are inspected
- **THEN** both requirements are met
