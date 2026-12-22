# Selah: Architecture

Repo: https://github.com/Invenator/Selah

Status: updated 2026-12-22. Only `crates/core` exists so far, with the iOS and Android starter apps. `crates/domain`, `crates/api` and `crates/import` are planned, not yet created, and there is no `.github/` folder (so no CI) yet. Grows during development. Rationale for the stack lives in the Tech Stack Brief; this file is the source of truth once the repo exists.

## Summary

Native iPhone and Android screens sit on one shared Rust core. A small Rust API on AWS Lambda serves devotionals from Postgres on Neon. The phone stores devotionals in SQLite, so reading works offline after the first sync.

Target: private beta on 2027-01-08. Not a public store launch.

## Analogy

A restaurant. The screens are the dining room, the Rust core is the kitchen, the API is the supplier. You can redecorate the dining room without touching the kitchen.

## Stack

| Layer | Choice | What it does |
| --- | --- | --- |
| iOS screens | SwiftUI | What iPhone users see and tap |
| Android screens | Jetpack Compose | What Android users see and tap |
| Shared core | Rust, connected with UniFFI | Fetching, offline storage, "which devotional is today" |
| Phone storage | SQLite | Reading works with no internet |
| API | Rust (Axum) on AWS Lambda | Serves devotionals to phones |
| Database | Postgres on Neon | Stores all devotionals |
| Code and CI | Public GitHub repo, GitHub Actions | Reviews and free automatic checks |
| AI development | Claude Code with OpenSpec | Plan before building |

UniFFI generates the Swift and Kotlin code that calls Rust. It is production-ready (Mozilla uses it in Firefox) but not yet at version 1.0.

## How the parts connect

```
SwiftUI app ----\
                 >-- UniFFI --> crates/core --> SQLite (on phone)
Compose app ----/                   |
                                    +--> HTTPS --> crates/api (Lambda) --> Postgres (Neon)

crates/import: pastor's WhatsApp text --> Markdown --> Postgres   (planned)
crates/domain: shared types used by core and api                  (planned)
```

David's Android setup is finished. Today the apps call `crates/core` only. The API, Neon database, SQLite storage and sync are planned, not built.

## Repo layout

```
crates/domain    shared data types (core and API)          planned
crates/core      phone logic, exposed to Swift and Kotlin  exists
crates/api       Axum server for AWS Lambda                planned
crates/import    converts the pastor's WhatsApp text and loads Postgres   planned
apps/ios         SwiftUI app                               exists (starter)
apps/android     Compose app                               exists (starter)
openspec/        specs and change proposals                exists
docs/            this file, RISKS.md, decisions/           exists
.claude/         shared settings and hooks (rules and skills not yet) exists
.github/         CI workflows                              planned
```

## Modularity rules

1. Screens never call the internet or the database. They ask the core.
2. A new feature (events, sermons, giving) gets its own module, screen folder and API route.
3. The core's public functions are a contract. Changing one needs the other person's review.
4. A new dependency needs a one-line reason in the pull request.

## Data model

Four tables hold a devotional. Source: the pastor's sample "Check with God".

| Table | Holds | From the sample |
| --- | --- | --- |
| `authors` | name | Pastor Bod |
| `devotionals` | date (unique, one per day), title, series line, key verse text, reference, translation, body (Markdown), blessing, author | "Check with God", Genesis 26:1-2, KJV |
| `prayer_points` | devotional, order, text | 3 numbered points |
| `readings` | devotional, order, book, chapter | Isaiah 32, Genesis 36, Romans 8 |

No Bible text is stored. Readings are references only. The key verse is the standard KJV text, which is public domain.

### Import

The pastor sends devotionals as WhatsApp text, where `*bold*` and `_italic_` mark formatting. `crates/import` converts that to Markdown and loads Postgres. Test it on at least three different devotionals before relying on it.

## Performance budgets (proposed)

Measure on a mid-range Android phone.

- Today's devotional on screen within 1 second of a cold start.
- Download size under 20 MB.
- Reading works fully offline after the first sync.

Rust does not make a text-reading app faster by itself. Speed comes from native screens, offline storage and few dependencies.

## Rejected or deferred

| Option | Verdict | Why |
| --- | --- | --- |
| Dioxus 0.7 | Revisit later | Phone APIs such as push are slated for 0.8, still alpha |
| Crux | Not yet | Breaking changes still arriving, more to learn |
| Tauri 2 | No | Web-view feel, rough edges on mobile |
| Supabase, AWS RDS/Aurora | No | Neon chosen for Postgres |

## Security (hard rule)

The repo is public.

- Secrets live only in GitHub Actions secrets and local environment variables, never in commits. This covers the Neon connection string and the Apple and Google signing keys.
- `.mcp.json` holds `${VAR}` references only, never values.
- Every pull request is reviewed for keys.
- The Neon MCP never touches the production branch.

## CI

Planned, not yet set up: there is no `.github/` folder, so nothing runs on pull requests today. Run the checks by hand with the commands in the README.

| Check | Runs on | When |
| --- | --- | --- |
| Rust format, lint (`clippy`), tests | Linux | Every pull request |
| Commit-message lint (Conventional Commits) | Linux | Every pull request |
| Android build | Linux | Android or core changes |
| iOS build | macOS | iOS or core changes only |

Public repo, so standard GitHub-hosted runners (macOS included) are free. Xcode Cloud (25 compute hours a month with the Apple Developer Program) is the backup for iOS builds. Beta builds are uploaded by hand until after the private beta.

## Distribution

- iPhone: TestFlight. Up to 100 team members need no review. Church members outside the team need a short Apple review.
- Android: Play internal testing for the beta.
- Public Android launch: a new personal account needs a closed test with at least 12 testers for 14 straight days, then about 7 days of review. Start that early.
- Store accounts are held by Greatness. Apple's program is paid yearly, Google Play once. Fees: about, unverified.

## Beta scope

| In the beta | Later |
| --- | --- |
| Today's devotional | User accounts |
| Past devotionals | Push notifications from a server |
| Offline reading | Publishing dashboard for the pastor |
| Daily reminder set on the phone | Audio, events, giving |
| Share, text size, dark mode | Full Bible reader |

## Timeline

| Dates | Work |
| --- | --- |
| Dec 10-18 | Bridge work and mockups. Gate passed |
| Dec 22-23 | Design lock, first TestFlight upload |
| Dec 24-31 | Database, import tool, API, today's devotional |
| Jan 2-7 | Other beta features, polish, CI |
| Jan 8 | Private beta |

Stage-by-stage status is in [ROADMAP.md](ROADMAP.md).

**Dec 13 gate: passed** (confirmed 2026-12-18). The test: a screen on an iPhone and on an Android phone shows text produced by Rust through UniFFI. Simulator or emulator counts; a real phone is better. The API, database and Neon are not needed. If one platform fails, it ships to testers as soon as it works, at most about two weeks after the beta date. Feature scope stays the same.

## Ownership (proposed, David to confirm)

Greatness: Rust core and iOS. David: Android and the API.

## Risks

Open risks are tracked in [RISKS.md](RISKS.md).

## Open questions

- Code license: MIT or Apache-2.0 (see `docs/decisions/0003-code-license.md`).
- Devotional text: who holds the copyright, and how is it licensed? Ask the pastor, after the beta.
- Pastor: how simple must his publishing dashboard be? How many days ahead does he write?
