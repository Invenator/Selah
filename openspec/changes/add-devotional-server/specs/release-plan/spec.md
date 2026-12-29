# release-plan Specification

## MODIFIED Requirements

### Requirement: Beta distribution
Android beta testers SHALL get the app file, or Play internal testing once a Play account exists. iPhone beta testers SHALL get builds through TestFlight internal testing once the church's Apple account exists. Nothing SHALL be uploaded to a store from a personal account.

#### Scenario: Releasing to testers
- **WHEN** a beta build is ready and the church's Apple account does not exist
- **THEN** Android testers can install it, and iPhone testers wait

## ADDED Requirements

### Requirement: Sandbox app
A sandbox app SHALL be ready by the evening of 2026-12-29 for the Pastor and the church's IT team. It SHALL use the test ID `org.godsembassy.selah.dev`. It MAY carry devotionals inside the app as a backup, and those SHALL be removed once the server is live.

#### Scenario: Server not ready
- **WHEN** the sandbox app is shown and the server is not live
- **THEN** it still shows the day's devotional from the backup set
