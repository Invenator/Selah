# release-plan Specification

## Purpose

Says when the private beta is, how it reaches testers and what has to be built first.

## Requirements

### Requirement: Private beta date
The private beta SHALL be targeted for 2027-01-08. A change to this date MUST be made in `docs/ROADMAP.md` and recorded in `docs/decisions/`.

#### Scenario: Reading the plan
- **WHEN** someone looks up the beta date in the roadmap, architecture or README
- **THEN** they find 2027-01-08

### Requirement: Server before the beta
The beta apps SHALL get devotionals from the API and keep them on the phone. Devotional text MUST NOT reach testers only through a new app build.

#### Scenario: A new devotional during the beta
- **WHEN** a devotional is added to the database
- **THEN** testers receive it at the next sync without installing a new build

#### Scenario: API not live in time
- **WHEN** the API is not live by 2026-12-31
- **THEN** the team revisits the beta date

### Requirement: Beta distribution
The beta SHALL be shared through TestFlight internal testing and Play internal testing.

#### Scenario: Releasing to testers
- **WHEN** a beta build is ready
- **THEN** testers on the internal tracks can install it without a store review
