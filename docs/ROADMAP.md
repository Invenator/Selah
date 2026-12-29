# Roadmap to a working prototype

Status as of the early hours of 2026-12-29. Sandbox app shown to the Pastor: evening of 2026-12-29. Private beta: 2027-01-08 ([decision 0006](decisions/0006-beta-date-server-first.md)). Later dates are estimates.

Update this file in the same pull request whenever a stage starts, finishes or moves.

## Next, in order

**Before the Pastor sees it (the evening of Dec 29)**

1. **Apps get devotionals from the server** (Greatness). Open: #82 (iPhone), then #83 (Android).
2. **Check the server** (Greatness). #81 makes a deploy fail if the live server can't return devotionals.
3. **Send one Android alert by hand** (David). Task 2.2 of `add-daily-alert-and-saving-ahead`, not started. Until it exists, Android's daily alert can't arrive.
4. **Try on real phones** (both). Welcome, both alerts, share and the sync. Greatness's iPhone app worked online and offline on Dec 28, before alerts and sync.
5. **Build and install** (both). The Android app file comes from David's laptop, with the server's address and `google-services.json`. Both installs start fresh, so the Pastor sees the first launch.
6. **App icon** (both). iPhone has none and Android still has the default one.

If the sync isn't ready, the apps show the devotionals stored inside them.

**After the demo, up to the beta (Jan 8)**

1. **Timed 5:30 AM job** (David). Tasks 2.1 and 2.3 of `add-daily-alert-and-saving-ahead`.
2. **Overnight alert checks** on both phones (both).
3. **Polish:** Android under 20 MB (the release build was 28.8 MB in #72), final builds.

## Done (on main)

- Foundation: Cargo workspace, UniFFI bridge to both apps, CI checks on every pull request, risk log, decision notes.
- Morning Light chosen by the Pastor ([decision 0005](decisions/0005-theme-morning-light.md)). Mockups and design sheet are in `design/`.
- Shared core: devotionals saved on the phone, opened at local midnight, settings, alert times, sync and share text (#44).
- Android Today screen, tried on a real phone (#46).
- Android Past, Reader, calendar, Settings and Share screens (#48, #49, #50).
- iPhone Today, Past, Reader, calendar, Settings and Share screens (#57, #59, #60, #61). Tried on a real iPhone, online and offline.
- Devotionals: 35 with a date (Nov 2 to Dec 29, with gaps) and 5 undated ones that are never shown ([decision 0012](decisions/0012-november-december-devotionals.md)). Seven are also stored inside the app: Dec 18, 21 to 24, 28 and 29.
- Specs for the server, alerts and saving ahead (`openspec/changes/`).
- Database table, import tool and API (#65, #66, #67, #78), deployed to AWS from GitHub (#74, #79).
- The personal reminder, the 5:30 AM alert's phone side and the welcome screens on both phones (#68 to #73). Android's alert still needs the server to send it.
- Both apps are built on every pull request that touches them (#41).
- AWS, Neon and Firebase accounts ([decision 0010](decisions/0010-accounts.md)).

## Still open from the foundation stage

- Protect `main` on GitHub (require a pull request, block force pushes and deletion). See risk R9.

## Waiting on the server: daily alert

The alerts in both apps are on `main`. Android gets no 5:30 AM alert until David builds the server job:

- The timed job, the send-now command and their tests (tasks 2.1 to 2.3).
- After that, the overnight test on an Android phone (task 3.4) and the final repo check (4.1).

The task list is in `openspec/changes/add-daily-alert-and-saving-ahead/tasks.md`.

## Stages

| Stage | Dates | What | Status |
| --- | --- | --- | --- |
| 1. Foundation | Dec 13-18 | Workspace, first Rust function, apps show it, CI, protect `main` | Done, except protecting `main` |
| 2. Mockups | Dec 18-22 | Screens and flow map in three themes; comparison with real screens later | Done, except the comparison |
| 3. Design lock | Dec 27 | Morning Light. Both apps build from `design/themes/morning-light.md` | Done |
| 4. Devotional files | Dec 27-28 | The Pastor's devotionals as `.md` files | Done for everything received. Nothing yet after Dec 29 |
| 5. Shared core | Dec 27-28 | Saving on the phone, midnight opening, settings, sync | Done |
| 6. Sandbox app | Dec 28-29 | Today screen on both phones, offline. More screens if time allows | Screens, reminder and welcome on both. Both tried on real phones before the alerts were added |
| 7. Show the Pastor | Dec 29, evening | Android app file for anyone; up to 3 iPhones set up from Xcode | 1 iPhone set up |
| 8. Server | Dec 29-31 | Neon tables, import tool, API on AWS Lambda | Live on AWS since Dec 29, with the Neon sandbox branch loaded. Both apps sync from it when opened (`add-app-sync`). Still to do: try that on real phones |
| 9. Alerts and remaining screens | Dec 28 - Jan 5 | 5:30 AM alert, personal reminder | Phone side done. Server job and send-now command not started |
| 10. Polish and beta | Jan 6-8 | Final builds; private beta on Jan 8 for Android testers. iPhone testing through TestFlight waits for the church's Apple account | Not started |

After the beta: the church's Apple and Google accounts, then a public App Store submission. No date until the accounts exist. Not part of the beta.

## Risks

| Risk | What to do |
| --- | --- |
| Android's daily alert can't be shown at the demo | Show the switch and the personal reminder, which needs no server |
| The sync isn't ready or fails | Both apps show the devotionals stored inside them |
| No Apple account until the church enrols | Sandbox builds from Xcode, renewed every 7 days |
| Days with no devotional (risk N16) | Both apps offer yesterday's. Agree with the Pastor how far ahead he sends |

The full list is in [RISKS.md](RISKS.md).
