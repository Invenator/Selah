# Design

## Context

On 2026-12-22 both apps show only a test greeting from the shared core. `crates/api`, `crates/import` and `crates/domain` do not exist, and there is no CI. One devotional (2026-12-18) is stored in `content/devotionals/`.

## Goals / Non-Goals

**Goals:**
- One agreed beta date, and the same date in every doc.
- A date-by-date order of work that the team can check itself against.

**Non-Goals:**
- No change to the beta scope or the stack.
- No committed date for a public store launch.

## Decisions

- **Server first.** Testers try the real design, and new devotionals arrive without a new app build. The alternative, devotionals stored inside the apps, would have kept 2026-12-28 but still needed the server afterwards.
- **Beta on 2027-01-08.** An estimate that leaves 2026-12-24 to 31 for the database, import tool and API, and 2027-01-02 to 07 for the other features and polish.
- **Internal testing tracks.** TestFlight internal testers (up to 100 members of the App Store Connect team) need no Beta App Review. Testers outside the team do, so their build is sent early if they are wanted.

## Risks / Trade-offs

- [Server work falls in the holidays] -> If the API is not live by 2026-12-31, revisit the beta date.
- [Apple, AWS or Neon accounts not active] -> Confirm each one before 2026-12-24 (risk N8).
