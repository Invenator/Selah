# Roadmap to a working prototype

Status as of 2026-12-22. Fixed dates: Apple submit-by 2026-12-21, private beta 2026-12-28. Dates after today are estimates.

## Done (on main)

- Dec 13 gate passed. Both developers' machines are set up.
- Cargo workspace and the first Rust function (a greeting in `crates/core`), exposed to Swift and Kotlin with UniFFI.
- iOS app and Android app both show the greeting from the Rust core.
- Android `.gitignore` entries, Claude Code config, branch naming rule, risk log.
- Mockups for three themes (Embassy Gold, Quiet Sanctuary, Morning Light), on iOS and Android, kept as design canvases on claude.ai.

## Still open from the foundation stage

- CI checks (format, lint, test) on every pull request.
- Protect `main` on GitHub (require a pull request, block force pushes and deletion). See risk R9.

## Stages

| Stage | Dates | What | Status |
| --- | --- | --- | --- |
| 1. Foundation | Dec 13-18 | Workspace, first Rust function, apps show it, CI, protect `main` | Mostly done; CI and protection open |
| 2. Mockups, round 1 | Dec 18 | Style board, wireframes and mockups of 5 screens (today, past list, reader with text size, settings, share), plus a flow map | Done: three themes mocked on iOS and Android |
| 3. Design lock | Dec 19 | One direction chosen; a short design sheet (colours, type, spacing) both apps build from | Waiting on the Pastor's theme pick |
| 4. API and data | Dec 18-20 | Neon dev database, API route, import tool on 3 sample devotionals | Not started |
| 5. Today's devotional | Dec 20-24 | Today's devotional on iOS and Android, readable offline | Not started |
| 6. Apple submit-by | Dec 21 | Thin iOS build submitted (today's devotional only) | Not started |
| 7. Mockups, round 2 | Dec 22-24 | Share, reminder, empty and error states; compare real screens with the mockups | In progress: share, reminder, offline, empty and sync error are mocked; the comparison waits for real screens |
| 8. Polish and beta | Dec 24-28 | Polish, TestFlight and Play test build, private beta on Dec 28 | Not started |

## Risks

| Risk | What to do |
| --- | --- |
| Dec 21 Apple date comes before the iOS screen is ready | Submit a thin build with only today's devotional |
| Design not locked by Dec 19, so both apps are built twice | Limit round 1 to 3 revisions |
| Store, AWS and Neon accounts still pending | Open them this weekend |
| Play closed test needs 12 testers for 14 days | Share an APK directly for the beta |

The full list is in [RISKS.md](RISKS.md).
