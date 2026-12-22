# Roadmap to a working prototype

Status as of 2026-12-22. Private beta: 2027-01-08 ([decision 0006](decisions/0006-beta-date-server-first.md)). Dates after today are estimates.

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
| 2. Mockups | Dec 18-22 | Screens and flow map in three themes; comparison with real screens later | Done, except the comparison |
| 3. Design lock | Dec 23 | One direction chosen; a short design sheet (colours, type, spacing) both apps build from | Waiting on the Pastor's theme pick |
| 4. First iOS upload | Dec 23 | TestFlight upload, to prove signing works | Not started |
| 5. Database and import | Dec 24-27 | Neon dev database, data model, import tool on 3 sample devotionals | Not started |
| 6. API and today's devotional | Dec 28-31 | API live on AWS Lambda; today's devotional on both phones, synced and readable offline | Not started |
| 7. Other beta features | Jan 2-5 | Past devotionals, text size, dark mode, share, daily reminder | Not started |
| 8. Polish and beta | Jan 6-8 | Polish, CI checks, final builds; private beta on Jan 8 through TestFlight and Play internal testing | Not started |

After the beta: a public App Store submission, about Jan 18. This is an estimate and not part of the beta.

## Risks

| Risk | What to do |
| --- | --- |
| Server work is not started and falls in the holidays | If the API is not live by Dec 31, revisit the beta date |
| Apple, AWS or Neon accounts not confirmed | Check them before Dec 24 |
| Testers outside the App Store Connect team need Apple's beta review | Keep the beta to team members, or send that build early |
| No devotionals stored after Dec 18 | Ask for Jan 8 onwards |

The full list is in [RISKS.md](RISKS.md).
