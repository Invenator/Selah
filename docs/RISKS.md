# Risk log

One list of open risks for Selah. Impact and likelihood are High, Medium or Low, and are estimates.

## How to use it

- A pull request that creates, changes or closes a risk updates this file.
- A risk that needs work gets a GitHub issue, linked in the last column.
- Review the list together once a week. Last updated: 2026-12-29. Next review: 2026-12-29.
- Never delete a row. Set its status to Closed.
- The repo is public: no secrets or private details here.

## Risks

| ID | Risk | Impact | Likelihood | Owner | What we do | Status | Issue |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | Rust-to-phone build setup eats days | Medium | Low | Greatness | Greeting from the Rust core shows on iOS and Android (PRs 6 to 8). Changing the text only in the core changed both apps, offline (PR 20). Next: confirm on a real phone, then build features | Mitigated | |
| R2 | Words or formatting are lost when the Pastor's Google Docs become `.md` files | Medium | Medium | Greatness | A script compares the words with the original; Greatness reads each file before it is merged | Open | |
| R3 | Rust is new to us | Medium | High | Both | Small pull requests; Claude explains each one before merge | Open | |
| R4 | Apple review slows over the holidays | Medium | Medium | Greatness | No upload until the church's Apple account exists (decision 0010). Until then, iPhone builds come from Xcode and need no review | Open | |
| R5 | A secret ends up in the public repo | High | Low | Both | Secrets only in Actions secrets and environment variables; review every PR for keys | Open | |
| R6 | Devotional text has no license | Medium | High | Greatness | Log it; settle with the pastor after the beta | Open | |
| R7 | The read-only Neon MCP can still read production data | High | Medium | David | Keep real data out of the connected project, or restrict which branch Claude can reach | Open | |
| R8 | `npx` runs the newest MCP packages, so a bad release reaches our machines | Medium | Low | Both | Pin package versions | Open | |
| R9 | The push-blocking hook only guards against mistakes, and `main` has no GitHub protection | Medium | Medium | Greatness | Protect `main` on GitHub: require a pull request, block force pushes and deletion. Steps are in `openspec/changes/add-verify-skill-and-ci/design.md` (decision 6); do them after the CI workflow has run once | Open | |
| R10 | CI does not cover everything, with the beta due 2027-01-08 | Medium | Medium | Both | The `checks` workflow runs format, lint, tests and OpenSpec validation on every pull request (decision 0007). Close this once `main` requires it. The `apps` workflow builds both apps (decision 0014). Still to do: a commit message check | Open | |
| N1 | The 2026-12-13 gate (Rust text on both phones) was missed by about 4 days | Medium | Low | Greatness | Gate met on 2026-12-17 (PRs 6 to 8). Keep the Dec 14 to 19 feature work tight | Closed | |
| N2 | README said `cargo test` passes before any workspace existed | Low | Low | Greatness | Workspace now exists. Re-check the README setup steps on a clean clone | Open | |
| N3 | The commit-message linter is undecided (decision 0002) | Low | Medium | Both | Pick the linter, add it to CI, and test it with a bad message. Until then `/repo-verify-change` checks commit subjects locally with a script (decision 0007) | Open | |
| N4 | No LICENSE file in a public repo (decision 0003 open) | Medium | High | Greatness | Choose Apache-2.0 or dual MIT/Apache-2.0 and add it. Does not cover devotional text (see R6) | Open | |
| N5 | Android signing keys could be committed by mistake | High | Low | David | `apps/android/.gitignore` exists but lacks `*.jks` and `*.keystore`. The root `.gitignore` now blocks signing keys and Firebase files, and CI rejects tracked keystores | Mitigated | |
| N6 | The name "Selah" is crowded in the stores and its availability is unchecked | Medium | Medium | Greatness | Check the App Store, Play and a domain before the Apple submission | Open | |
| N19 | App Store Connect rejects the first iPhone upload. The privacy file (`PrivacyInfo.xcprivacy`) declares `UserDefaults` only, and the Release build also calls file timestamp and disk space functions from the Rust core's library | Medium | High | Greatness | Declare both, with reasons from Apple's list, before any TestFlight or App Store upload. Installs from Xcode are not affected | Open | [#75](https://github.com/Invenator/Selah/issues/75) |
| N7 | A public Android launch needs a Play closed test of 12 testers for 14 days, then about 7 days of review | Medium | High | Greatness | Does not block the beta. Start the closed test early | Open | |
| N8 | Apple and Google Play accounts wait for the church. AWS, Neon and Firebase were set up on 2026-12-28 (decision 0010) | High | Medium | Greatness | Ask the church for its registration papers and D-U-N-S number | Open | |
| N9 | Owner split (Greatness: core and iOS, David: Android and API) was never confirmed by David | Low | Medium | Both | David finished his Android setup and the Android greeting app is merged (PR 8), so he is working to this split | Closed | |
| N10 | `/ship-beta` and `.claude/rules/` do not exist. The old `/verify` name clashed with OpenSpec's verify skill | Low | Medium | Greatness | The check skill is now `/repo-verify-change` (decision 0007). Still to write: `/ship-beta` and `.claude/rules/`, each in its own pull request | Open | |
| N11 | Bible translations: store only the cited verses, or bundle full texts. CLAUDE.md says store no Bible text beyond the key verse | Medium | High | Both | The key verse keeps the Pastor's translation; the Dec 18 one is NKJV, which is copyrighted, so check permission before a public launch. Letting people choose a version comes after the beta. Options: A) references plus key verse (beta); B) cited verses in the pastor's translation; C) bundle public-domain texts (KJV, WEB). Licensed translations need permission. A full text is about 4 to 5 MB, estimated. | Open | |
| N12 | The API, database and import tool are planned for two days (2026-12-30 and 31), over the holidays, and the beta depends on them | High | Medium | Both | The demo on 2026-12-29 uses devotionals stored in the app. API live by 2026-12-31. If it is not, revisit the beta date (decision 0006). Live on 2026-12-29 | Closed 2026-12-29 | |
| N13 | The 5:30 AM alert is late or missing. iPhone alerts only cover saved days, and Android phones can delay messages | Medium | Medium | Both | High-priority Firebase messages; test overnight on a sleeping Android phone; iPhone alerts reset at every open or sync (decision 0008); AWS emails when a run of the alert job fails (decision 0020) | Open | |
| N14 | Upcoming devotionals leak early through a screen, a count, the API or this public repo | Low | Medium | Both | Screens only read opened devotionals. The API and repo are accepted for now; move the files if the Pastor objects | Accepted | |
| N15 | Handing accounts to the church breaks the app. Apple only transfers apps already on the App Store | Medium | Medium | Greatness | Keep every address and key in settings, never in code. Use the test app ID until the church's accounts exist (decision 0010) | Open | |
| N16 | Days with no devotional from the Pastor. Nothing came for 2026-12-25 to 27 (holidays). 2026-12-29 arrived on the evening of 2026-12-28 | Medium | High | Both | The demo follows the phone's real date. A missing day shows "Today's devotional isn't here yet" on both phones, and offers yesterday's if there is one. Idea for later: a screen inviting the user to reflect or give thanks, with the latest devotional one tap away. The daily-alert spec already has a "no devotional" scenario. Also agree with the Pastor how far ahead he sends | Open | |
| N17 | The Android release build is 28.8 MB, over the 20 MB budget (PR 72) | Medium | High | David | Shrink it before the beta. Measure the download size as well as the file | Open | |
| N18 | Strangers flood the public API. Reaching the US$20 AWS spend limit pauses the whole project | Medium | Low | Greatness | At most 5 copies of the server, an email after 1,000 requests in an hour, and an off switch (decision 0017). Phones keep working from saved devotionals. Look at rate limits again before a public launch | Open | |
| N20 | The alert job reads the database most quarter hours, so Neon stays awake more and may use up its monthly allowance. That would stop syncing too | Medium | Low | Greatness | Check Neon's usage page after a week of the job running. If it is high, keep the dates for a while instead of asking every run | Open | |
