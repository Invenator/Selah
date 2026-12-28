# Roadmap to a working prototype

Status as of 2026-12-27. Sandbox app for the Pastor and IT team: 2026-12-28, shown on 2026-12-29. Private beta: 2027-01-08 ([decision 0006](decisions/0006-beta-date-server-first.md)). Dates after today are estimates.

## Done (on main)

- Dec 13 gate passed. Both developers' machines are set up.
- Cargo workspace and the first Rust function (a greeting in `crates/core`), exposed to Swift and Kotlin with UniFFI.
- iOS app and Android app both show the greeting from the Rust core.
- Android `.gitignore` entries, Claude Code config, branch naming rule, risk log.
- CI checks (format, lint, test, OpenSpec) on every pull request.
- The Pastor picked Morning Light ([decision 0005](decisions/0005-theme-morning-light.md)). Its colours and fonts are in the Android app.
- Mockups for three themes (Embassy Gold, Quiet Sanctuary, Morning Light), on iOS and Android, kept as design canvases on claude.ai.

## Still open from the foundation stage

- Protect `main` on GitHub (require a pull request, block force pushes and deletion). See risk R9.

## Stages

| Stage | Dates | What | Status |
| --- | --- | --- | --- |
| 1. Foundation | Dec 13-18 | Workspace, first Rust function, apps show it, CI, protect `main` | Done, except protecting `main` |
| 2. Mockups | Dec 18-22 | Screens and flow map in three themes; comparison with real screens later | Done, except the comparison |
| 3. Design lock | Dec 27 | Morning Light. Both apps build from `design/themes/morning-light.md` | Done |
| 4. Database and import | Dec 27-28 | Neon dev database, tables, import tool, the Pastor's Google Docs as `.md` files | In progress; docs not received yet |
| 5. API, sync and alerts | Dec 27-28 | API on AWS Lambda; upcoming devotionals saved on the phone; 5:30 AM alert | In progress |
| 6. Sandbox app | Dec 28 | Today screen on both phones, offline. More screens if time allows | In progress |
| 7. Show the Pastor | Dec 29 | Android app file for anyone; up to 3 iPhones set up from Xcode | Not started |
| 8. Other beta features | Dec 30 - Jan 5 | Past devotionals, text size, dark mode, share, personal reminder | Not started |
| 9. Polish and beta | Jan 6-8 | Final builds; private beta on Jan 8 for Android testers. iPhone testing through TestFlight waits for the church's Apple account | Not started |

After the beta: the church's Apple and Google accounts, then a public App Store submission. No date until the accounts exist. Not part of the beta.

## Risks

| Risk | What to do |
| --- | --- |
| Server work is squeezed into two days | Show the sandbox with devotionals stored in the app if the server is late. If the API is not live by Dec 31, revisit the beta date |
| AWS, Neon or Firebase accounts not ready | Greatness confirms them first; a new AWS account can take a day to activate |
| No Apple account until the church enrols | Sandbox builds from Xcode, renewed every 7 days |
| No devotionals stored after Dec 18 | The Pastor's Google Docs, starting with Dec 28 and 29 |

The full list is in [RISKS.md](RISKS.md).
