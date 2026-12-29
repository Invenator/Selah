# Roadmap to a working prototype

Status as of the evening of 2026-12-28. Sandbox app shown to the Pastor: evening of 2026-12-29. Private beta: 2027-01-08 ([decision 0006](decisions/0006-beta-date-server-first.md)). Later dates are estimates.

Update this file in the same pull request whenever a stage starts, finishes or moves.

## Next, in order

**Before the Pastor sees it (Dec 28-29)**

1. **iPhone Today screen** (Greatness). Built and checked in the simulator. Still to do: try it on a real iPhone.
2. **Android Past, Settings and Share** (David). Built and in review. Merge #48, then #49, then #50. The iPhone will share the same way, so Greatness checks the Share change in the `ui-flows` spec in #48.
3. **Show Dec 24 in the demo** (both). Chosen by Greatness: it is the newest devotional stored in the app. iPhone test builds are fixed to it; Android's still show Dec 18 until its test date is changed. Release builds use the real date, so on Dec 29 they show "Today's devotional isn't here yet".
4. **Install on real phones** (both). The Android app file comes from David's laptop. iPhones are set up from Xcode with the test ID `org.godsembassy.selah.dev`.

The demo needs no server or alerts. It reads the devotionals stored inside the app.

**After the demo, up to the beta (Dec 30 - Jan 8)**

1. **Database tables and import tool** (both), on a Neon development branch.
2. **API** (David), tested on a laptop, then on AWS Lambda. If it is not live by Dec 31, revisit the beta date.
3. **Alerts:** the timed 5:30 AM job and Firebase on Android (David), alerts set by the phone on iPhone (Greatness), and the personal reminder on both.
4. **The other iPhone screens** (Greatness): Past, Reader, Settings, Share.
5. **Polish:** Android under 20 MB (the release build was 27 MB in #46), an overnight alert test, final builds.

## Done (on main)

- Foundation: Cargo workspace, UniFFI bridge to both apps, CI checks on every pull request, risk log, decision notes.
- Morning Light chosen by the Pastor ([decision 0005](decisions/0005-theme-morning-light.md)). Mockups and design sheet are in `design/`.
- Shared core: devotionals saved on the phone, opened at local midnight, settings, alert times, sync and share text (#44).
- Android Today screen, tried on a real phone (#46).
- iPhone Today screen, tried in the simulator.
- Devotionals: 33 with a date (Nov 2 to Dec 24, with gaps) and 5 undated ones that are never shown ([decision 0012](decisions/0012-november-december-devotionals.md)). Five are also stored inside the app: Dec 18 and 21 to 24.
- Specs for the server, alerts and saving ahead (`openspec/changes/`).
- AWS, Neon and Firebase accounts ([decision 0010](decisions/0010-accounts.md)).

## Still open from the foundation stage

- Protect `main` on GitHub (require a pull request, block force pushes and deletion). See risk R9.
- Build both phone apps on every pull request (#41). It still points at the old core branch, so move it to `main` first.

## Stages

| Stage | Dates | What | Status |
| --- | --- | --- | --- |
| 1. Foundation | Dec 13-18 | Workspace, first Rust function, apps show it, CI, protect `main` | Done, except protecting `main` |
| 2. Mockups | Dec 18-22 | Screens and flow map in three themes; comparison with real screens later | Done, except the comparison |
| 3. Design lock | Dec 27 | Morning Light. Both apps build from `design/themes/morning-light.md` | Done |
| 4. Devotional files | Dec 27-28 | The Pastor's devotionals as `.md` files | Done for everything received. Nothing yet after Dec 24 |
| 5. Shared core | Dec 27-28 | Saving on the phone, midnight opening, settings, sync | Done |
| 6. Sandbox app | Dec 28-29 | Today screen on both phones, offline. More screens if time allows | Today done on both; iPhone still to be tried on a real phone. Three more Android parts in review |
| 7. Show the Pastor | Dec 29, evening | Android app file for anyone; up to 3 iPhones set up from Xcode | Not started |
| 8. Server | Dec 30-31 | Neon tables, import tool, API on AWS Lambda | Not started; specs and accounts ready |
| 9. Alerts and remaining screens | Dec 30 - Jan 5 | 5:30 AM alert, personal reminder, the other iPhone screens | Not started |
| 10. Polish and beta | Jan 6-8 | Final builds; private beta on Jan 8 for Android testers. iPhone testing through TestFlight waits for the church's Apple account | Not started |

After the beta: the church's Apple and Google accounts, then a public App Store submission. No date until the accounts exist. Not part of the beta.

## Risks

| Risk | What to do |
| --- | --- |
| The iPhone app can't be installed on a real iPhone in time | Show it in the simulator, next to Android |
| Server work is squeezed into two days after the demo | The demo uses devotionals stored in the app. If the API is not live by Dec 31, revisit the beta date |
| AWS not ready to deploy to | Account set up on Dec 28 ([decision 0010](decisions/0010-accounts.md)). The access used for deploying is still to be created |
| No Apple account until the church enrols | Sandbox builds from Xcode, renewed every 7 days |
| No devotionals after Dec 24 (risk N16) | The demo shows Dec 24. Agree with the Pastor how far ahead he sends |

The full list is in [RISKS.md](RISKS.md).
