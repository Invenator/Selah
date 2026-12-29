# Roadmap to a working prototype

Status as of the evening of 2026-12-29. Sandbox app shown to the Pastor and the church's IT team: 9 PM, 2026-12-29. Private beta: 2027-01-08 ([decision 0006](decisions/0006-beta-date-server-first.md)). Later dates are estimates.

Update this file in the same pull request whenever a stage starts, finishes or moves.

## Next, in order

**For the demo (Dec 29, 9 PM)**

Everything the demo needs is on `main`, and the server and alert job are deployed. What is left happens on the phones:

1. **Build and install** (both), from the latest `main`, with the server's address and `google-services.json` (Android). Start fresh, so the first launch shows.
2. **Try on real phones** (both): welcome, sync, personal reminder and share.
3. **Send the Android alert** (Greatness): `send-alert`, to the time zone the demo phone reports. It can be repeated.

Known gap: neither app has its own icon yet.

**After the demo, up to the beta (Jan 8)**

1. **Note what the Pastor and IT team ask for** (both), and decide what goes into the beta.
2. **New devotionals** (Greatness): none is dated after Dec 29. Add each as it arrives, then load it with the [import tool](../crates/import/README.md).
3. **Overnight alert checks** on both phones (both).
4. **Remove the devotionals built into the apps**, once syncing is proven on real phones.
5. **Finish:** app icons, Android under 20 MB (28.8 MB in #72), final builds.
6. **How testers get the beta** (both): the [release plan](../openspec/specs/release-plan/spec.md) says TestFlight and Play internal testing, which wait for the church's accounts ([decision 0010](decisions/0010-accounts.md)). Update one or the other.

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
- The personal reminder, the 5:30 AM alert's phone side and the welcome screens on both phones (#68 to #73). Android's alert is sent by the server.
- Apps sync from the live server when opened (#82, #83).
- The server job that sends Android's 5:30 AM alert, and a command that sends one now (#84). Deployed, and its deploy check passed.
- Both apps are built on every pull request that touches them (#41).
- AWS, Neon and Firebase accounts ([decision 0010](decisions/0010-accounts.md)).

## Still open from the foundation stage

- Protect `main` on GitHub (require a pull request, block force pushes and deletion). See risk R9.

## Daily alert: still to do

- The overnight test on a sleeping Android phone, and an offline one on an iPhone (task 3.4).
- The final repo check (4.1).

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
| 7. Show the Pastor | Dec 29, 9 PM | Android app file for anyone; up to 3 iPhones set up from Xcode | Builds and installs to do |
| 8. Server | Dec 28-29 | Neon tables, import tool, API on AWS Lambda | Done: live on AWS with the Neon sandbox branch loaded, and both apps sync from it |
| 9. Alerts and remaining screens | Dec 28 - Jan 5 | 5:30 AM alert, personal reminder | Built and deployed. Still to do: overnight tests |
| 10. Polish and beta | Jan 6-8 | Final builds; private beta on Jan 8 for Android testers. iPhone testing through TestFlight waits for the church's Apple account | Not started |

After the beta: the church's Apple and Google accounts, then a public App Store submission. No date until the accounts exist. Not part of the beta.

## Risks

| Risk | What to do |
| --- | --- |
| The Android alert doesn't arrive at the demo | Show the switch and the personal reminder |
| The sync fails | Both apps show the devotionals stored inside them |
| No Apple account until the church enrols | Sandbox builds from Xcode, renewed every 7 days |
| Days with no devotional (risk N16) | Both apps offer yesterday's. Agree with the Pastor how far ahead he sends |

The full list is in [RISKS.md](RISKS.md).
