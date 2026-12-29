# Selah: Architecture

Repo: https://github.com/Invenator/Selah

Status: updated 2026-12-29. The core, both apps, the API, the import tool, the alert job and CI exist, and the server is live. Grows during development. Rationale for the stack lives in the Tech Stack Brief; this file is the source of truth once the repo exists.

## Summary

Native iPhone and Android screens sit on one shared Rust core. A small Rust API on AWS Lambda serves devotionals from Postgres on Neon. The phone stores past and upcoming devotionals in SQLite, so each day's devotional opens with no internet.

Target: a sandbox app for the Pastor and the church's IT team, shown on the evening of 2026-12-29, then the private beta on 2027-01-08. Not a public store launch.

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
| Daily alert | Firebase Cloud Messaging on Android; set by the phone on iPhone for now | Tells people the day's devotional is ready |
| Code and CI | Public GitHub repo, GitHub Actions | Reviews and free automatic checks |
| AI development | Claude Code with OpenSpec | Plan before building |

UniFFI generates the Swift and Kotlin code that calls Rust. It is production-ready (Mozilla uses it in Firefox) but not yet at version 1.0.

## How the parts connect

```
SwiftUI app ----\
                 >-- UniFFI --> crates/core --> SQLite (on phone)
Compose app ----/                   |
                                    +--> HTTPS --> crates/api (Lambda) --> Postgres (Neon)

Timed job (Lambda, every 15 minutes) --> Firebase --> Android phones, 5:30 AM local time

The Pastor's Google Docs --> content/devotionals/*.md --> crates/import --> Postgres
crates/domain: shared types used by core, api and import
```

Both apps show today's devotional in the Morning Light theme. Phone storage and sync are built in the core. The API is live. The apps ask it for changes when they open, and show the devotionals stored inside them until then.

## Repo layout

```
crates/domain    shared data types (core, API, import)     exists
crates/core      phone logic, exposed to Swift and Kotlin  exists
crates/api       Axum server for AWS Lambda, and the alert job   exists
crates/import    checks the .md devotionals and loads Postgres    exists
apps/ios         SwiftUI app                               exists
apps/android     Compose app                               exists
infra/aws        AWS setup and deploy templates            exists
openspec/        specs and change proposals                exists
docs/            this file, RISKS.md, decisions/           exists
.claude/         shared settings, hooks and skills         exists
.github/         CI workflows                              exists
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
| `devotionals` | date (unique, one per day; empty if not yet given), title, series line, key verse text, reference, translation, body (Markdown), blessing, author | "Check with God", Genesis 26:1-2, KJV |
| `prayer_points` | devotional, order, text | 3 numbered points |
| `readings` | devotional, order, book, chapter | Isaiah 32, Genesis 36, Romans 8 |

`devotionals` also holds `updated_at`, so phones download only what changed.

No Bible text is stored beyond the key verse. Readings are references only. The key verse stays in the translation the Pastor quotes, with its label. Some translations are copyrighted, so permission is tracked as risk N11.

### Import

The Pastor's devotionals come as Google Docs, one per day.

1. Claude turns each doc into `content/devotionals/YYYY-MM-DD.md` and keeps the original in `content/devotionals/raw/`. One with no date goes in `content/devotionals/undated/` and is never shown in the apps.
2. A script checks that no words were lost or changed. Greatness reads each one before it is merged.
3. `crates/import` checks the files and loads them into a Neon development branch, one per date. Running it again updates a day instead of adding a copy.

There is no writing screen for the Pastor.

### Upcoming devotionals

- The API sends past and upcoming devotionals. The phone saves them all.
- Each one opens at midnight in the person's own time zone. Until then no screen, count, message or alert shows or hints at it.
- Upcoming devotionals may sit in this public repo for now. Deleting them later does not remove them from its history.

## Alerts

| Alert | When | Android | iPhone |
| --- | --- | --- | --- |
| Daily alert | 5:30 AM in the person's own time zone. On by default, can be turned off | Firebase | Set by the phone, until the church's Apple account exists |
| Personal reminder | Any time the person picks. Off until they set it. Snooze comes later | Set by the phone | Set by the phone |

- Free Apple accounts cannot use push notifications, so the iPhone moves to Firebase later. Each platform uses one method, so nobody gets two alerts.
- On Android, each phone joins a Firebase topic for its time zone. The timed job sends to the time zones where it has just turned 5:30, only when that day has a devotional.
- The message carries no text. The app checks the switch, then shows the alert. An alert that cannot be delivered expires at the end of its day.
- The app asks for notification permission once after Welcome, and again when someone turns on an alert in Settings.

Reasons: [decision 0008](decisions/0008-daily-alert.md).

## Performance budgets (proposed)

Measure on a mid-range Android phone.

- Today's devotional on screen within 1 second of a cold start.
- Download size under 20 MB.
- Reading works fully offline after the first sync, including days that had not opened yet.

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

- Secrets live only in GitHub Actions secrets and local environment variables, never in commits. This covers the Neon connection string, the Firebase service account key, AWS credentials and the Apple and Google signing keys. Firebase's app settings files (`google-services.json`, `GoogleService-Info.plist`) stay out of the repo too.
- `.mcp.json` holds `${VAR}` references only, never values.
- Every pull request is reviewed for keys.
- The Neon MCP never touches the production branch.

## CI

The `checks` workflow runs Rust format, lint, tests and OpenSpec validation on every pull request (decision 0007). The `apps` workflow builds the apps (decision 0014), and `deploy-api` deploys the server (decision 0017). The commit-message lint is still planned.

| Check | Runs on | When |
| --- | --- | --- |
| Rust format, lint (`clippy`), tests | Linux | Every pull request |
| Commit-message lint (Conventional Commits) | Linux | Every pull request |
| Android build | Linux | Android or core changes |
| iOS build | macOS | iOS or core changes only |

Public repo, so standard GitHub-hosted runners (macOS included) are free. Xcode Cloud (25 compute hours a month with the Apple Developer Program) is the backup for iOS builds. Beta builds are uploaded by hand until after the private beta.

## Distribution

- Sandbox (2026-12-29): Android testers install the app file directly. iPhone installs come from Xcode with a free Apple account, on up to 3 iPhones, and stop opening after 7 days. It uses the test ID `org.godsembassy.selah.dev`.
- iPhone, once the church's Apple account exists: TestFlight. Up to 100 team members need no review. Church members outside the team need a short Apple review. Before the first upload, finish the app's privacy file (risk N19, [issue #75](https://github.com/Invenator/Selah/issues/75)).
- Android beta: the app file, then Play internal testing once a Play account exists.
- Public Android launch: a new personal account needs a closed test with at least 12 testers for 14 straight days, then about 7 days of review. Start that early.
- Store accounts will belong to the church. Neon, AWS and Firebase start on personal accounts and are handed over ([decision 0010](decisions/0010-accounts.md)).

## Beta scope

| In the beta | Later |
| --- | --- |
| Today's devotional | User accounts |
| Past devotionals | Bible version choice |
| Offline reading | Publishing dashboard for the pastor |
| Daily alert and personal reminder | Audio, events, giving, reminder snooze |
| Share, text size, dark mode | Full Bible reader, "Today's path" and "Day complete" screens |

## Timeline

| Dates | Work |
| --- | --- |
| Dec 10-18 | Bridge work and mockups. Gate passed |
| Dec 27-29 | Shared core, devotional files and the Today screens for the sandbox app |
| Dec 29, evening | Shown to the Pastor |
| Dec 30-31 | Database, import tool and API |
| Dec 30 - Jan 7 | Alerts, polish |
| Jan 8 | Private beta |

Stage-by-stage status is in [ROADMAP.md](ROADMAP.md).

**Dec 13 gate: passed** (confirmed 2026-12-18). The test: a screen on an iPhone and on an Android phone shows text produced by Rust through UniFFI. Simulator or emulator counts; a real phone is better. The API, database and Neon are not needed. If one platform fails, it ships to testers as soon as it works, at most about two weeks after the beta date. Feature scope stays the same.

## Ownership

Greatness: Rust core and iOS. David: Android and the API.

## Risks

Open risks are tracked in [RISKS.md](RISKS.md).

## Open questions

- Code license: MIT or Apache-2.0 (see `docs/decisions/0003-code-license.md`).
- Devotional text: who holds the copyright, and how is it licensed? Ask the pastor, after the beta.
- Pastor: how simple must his publishing dashboard be?
