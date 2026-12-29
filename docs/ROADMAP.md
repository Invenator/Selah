# Roadmap to a working prototype

Status as of the early hours of 2026-12-29. Sandbox app shown to the Pastor: evening of 2026-12-29. Private beta: 2027-01-08 ([decision 0006](decisions/0006-beta-date-server-first.md)). Later dates are estimates.

Update this file in the same pull request whenever a stage starts, finishes or moves.

## Next, in order

**Before the Pastor sees it (Dec 28-29)**

1. **Try the alerts on real phones** (both). Both apps have the daily alert, the personal reminder and the welcome screens (#68 to #73). On Android the reminder works, but no 5:30 AM alert arrives until the server job is built.
2. **Dec 29 devotional** (Greatness). In the repo (#62). It is in both apps' built-in set (#63), so it shows once they are rebuilt.
3. **App icon** (both). iPhone has none and Android still has the default one.
4. **Install on real phones** (both). Greatness's iPhone works, online and offline. The final Android app file comes from David's laptop.

The demo reads the devotionals stored inside the app, so it needs no server.

**After the demo, up to the beta (Dec 30 - Jan 8)**

1. **Server go live** (Greatness, David): connect the Neon, AWS and Firebase accounts, then load the devotionals into a Neon development branch and check the live route. If the API is not live by Dec 31, revisit the beta date.
2. **The 5:30 AM job** (David), then the overnight test on both phones.
3. **Polish:** Android under 20 MB (the release build was 28.8 MB in #72, with Firebase), final builds.

## Done (on main)

- Foundation: Cargo workspace, UniFFI bridge to both apps, CI checks on every pull request, risk log, decision notes.
- Morning Light chosen by the Pastor ([decision 0005](decisions/0005-theme-morning-light.md)). Mockups and design sheet are in `design/`.
- Shared core: devotionals saved on the phone, opened at local midnight, settings, alert times, sync and share text (#44).
- Android Today screen, tried on a real phone (#46).
- Android Past, Reader, calendar, Settings and Share screens (#48, #49, #50).
- iPhone Today, Past, Reader, calendar, Settings and Share screens (#57, #59, #60, #61). Tried on a real iPhone, online and offline.
- Devotionals: 35 with a date (Nov 2 to Dec 29, with gaps) and 5 undated ones that are never shown ([decision 0012](decisions/0012-november-december-devotionals.md)). Six are also stored inside the app: Dec 18, 21 to 24, and 28.
- Daily alert, personal reminder, welcome and alerts screens on iPhone (#68 to #70) and Android (#71 to #73).
- Server code: database tables, API, import tool and AWS deploy (#65 to #67, #74, #78).
- Both apps are built on every pull request that touches them ([decision 0014](decisions/0014-app-builds-in-ci.md)).
- Specs for the server, alerts and saving ahead (`openspec/changes/`).
- AWS, Neon and Firebase accounts ([decision 0010](decisions/0010-accounts.md)).

## Still open from the foundation stage

- Protect `main` on GitHub (require a pull request, block force pushes and deletion). See risk R9.

## Waiting on the server: daily alert

The Android side of the alerts is built (#71 to #73) and the iPhone's is on `main`. Android gets no 5:30 AM alert until David builds the server job:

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
| 6. Sandbox app | Dec 28-29 | Today screen on both phones, offline. More screens if time allows | Screens done on both and tried on real phones |
| 7. Show the Pastor | Dec 29, evening | Android app file for anyone; up to 3 iPhones set up from Xcode | 1 iPhone set up |
| 8. Server | Dec 30-31 | Neon tables, import tool, API on AWS Lambda | Code on `main`: tables, API, import tool, encrypted connections and AWS deploy. Still to do: connect the accounts, load a Neon development branch and check the live route |
| 9. Alerts and remaining screens | Dec 28 - Jan 5 | 5:30 AM alert, personal reminder | Both apps done. Still to do: the server job and the overnight test |
| 10. Polish and beta | Jan 6-8 | Final builds; private beta on Jan 8 for Android testers. iPhone testing through TestFlight waits for the church's Apple account | Not started |

After the beta: the church's Apple and Google accounts, then a public App Store submission. No date until the accounts exist. Not part of the beta.

## Risks

| Risk | What to do |
| --- | --- |
| Android has no 5:30 AM alert by the demo | Show the personal reminder, which needs no server |
| Server work is squeezed into two days after the demo | The demo uses devotionals stored in the app. If the API is not live by Dec 31, revisit the beta date |
| AWS not ready to deploy to | Account set up on Dec 28 ([decision 0010](decisions/0010-accounts.md)). The access used for deploying is made by `infra/aws/setup.yml` ([decision 0017](decisions/0017-api-on-lambda.md)) |
| No Apple account until the church enrols | Sandbox builds from Xcode, renewed every 7 days |
| Days with no devotional (risk N16) | Both apps offer yesterday's. Agree with the Pastor how far ahead he sends |

The full list is in [RISKS.md](RISKS.md).
