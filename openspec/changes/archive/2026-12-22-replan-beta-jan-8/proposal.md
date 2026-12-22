# Proposal

## Why

The 2026-12-21 Apple submit-by date passed, and the API, database and import tool are not started. The team chose on 2026-12-22 to build the server first instead of storing devotionals inside the apps, so the private beta cannot be ready on 2026-12-28.

## What Changes

- Private beta moves from 2026-12-28 to 2027-01-08.
- The server and database are built before the other beta features.
- The beta is shared through TestFlight internal testing and Play internal testing, so no store review stands between the build and the testers.
- The first TestFlight upload is on 2026-12-23, to prove signing works.
- Docs that give the old dates are updated. Decision note 0006 records the choice.
- No code, no dependencies, no data model changes. Beta scope is unchanged.

## Capabilities

### New Capabilities
- `release-plan`: the private beta date, how it is distributed and what has to come first.

### Modified Capabilities
None.

## Impact

- `docs/ROADMAP.md`, `docs/ARCHITECTURE.md`, `docs/RISKS.md`, `docs/decisions/`, `README.md`.
- `CLAUDE.md` changes in its own pull request, as the repo rules require.
