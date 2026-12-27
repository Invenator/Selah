# Risk log

One list of open risks for Selah. Impact and likelihood are High, Medium or Low, and are estimates.

## How to use it

- A pull request that creates, changes or closes a risk updates this file.
- A risk that needs work gets a GitHub issue, linked in the last column.
- Review the list together once a week. Last updated: 2026-12-23. Next review: 2026-12-29.
- Never delete a row. Set its status to Closed.
- The repo is public: no secrets or private details here.

## Risks

| ID | Risk | Impact | Likelihood | Owner | What we do | Status | Issue |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | Rust-to-phone build setup eats days | Medium | Low | Greatness | Greeting from the Rust core shows on iOS and Android (PRs 6 to 8). Changing the text only in the core changed both apps, offline (PR 20). Next: confirm on a real phone, then build features | Mitigated | |
| R2 | WhatsApp formatting breaks the import tool | Medium | Medium | David | Test on at least three devotionals | Open | |
| R3 | Rust is new to us | Medium | High | Both | Small pull requests; Claude explains each one before merge | Open | |
| R4 | Apple review slows over the holidays | Medium | Medium | Greatness | The 2026-12-21 submit-by date passed. Beta uses internal testing, which needs no review. First upload 2026-12-23; send any outside testers' build early | Open | |
| R5 | A secret ends up in the public repo | High | Low | Both | Secrets only in Actions secrets and environment variables; review every PR for keys | Open | |
| R6 | Devotional text has no license | Medium | High | Greatness | Log it; settle with the pastor after the beta | Open | |
| R7 | The read-only Neon MCP can still read production data | High | Medium | David | Keep real data out of the connected project, or restrict which branch Claude can reach | Open | |
| R8 | `npx` runs the newest MCP packages, so a bad release reaches our machines | Medium | Low | Both | Pin package versions | Open | |
| R9 | The push-blocking hook only guards against mistakes, and `main` has no GitHub protection | Medium | Medium | Greatness | Protect `main` on GitHub: require a pull request, block force pushes and deletion. Steps are in `openspec/changes/add-verify-skill-and-ci/design.md` (decision 6); do them after the CI workflow has run once | Open | |
| R10 | No CI yet, with the beta due 2027-01-08 | High | High | Both | The Rust workspace and first function exist. Format, lint and test pass on a laptop (2026-12-23). `/repo-verify-change` now runs them locally (decision 0007). CI workflow `checks` added (change `add-verify-skill-and-ci`, PR 2); close this after it has run on a pull request and `main` requires it. Still to do: a commit message check | Open | |
| N1 | The 2026-12-13 gate (Rust text on both phones) was missed by about 4 days | Medium | Low | Greatness | Gate met on 2026-12-17 (PRs 6 to 8). Keep the Dec 14 to 19 feature work tight | Closed | |
| N2 | README said `cargo test` passes before any workspace existed | Low | Low | Greatness | Workspace now exists. Re-check the README setup steps on a clean clone | Open | |
| N3 | No CI, and the commit-message linter is undecided (decision 0002) | High | High | Both | Pick the linter, add a GitHub Actions workflow, and test it with a bad message. Until then `/repo-verify-change` checks commit subjects locally with a script (decision 0007) | Open | |
| N4 | No LICENSE file in a public repo (decision 0003 open) | Medium | High | Greatness | Choose Apache-2.0 or dual MIT/Apache-2.0 and add it. Does not cover devotional text (see R6) | Open | |
| N5 | Android signing keys could be committed by mistake | High | Low | David | `apps/android/.gitignore` exists but lacks `*.jks` and `*.keystore`. Add them to the root `.gitignore` | Partly done | |
| N6 | The name "Selah" is crowded in the stores and its availability is unchecked | Medium | Medium | Greatness | Check the App Store, Play and a domain before the Apple submission | Open | |
| N7 | A public Android launch needs a Play closed test of 12 testers for 14 days, then about 7 days of review | Medium | High | Greatness | Does not block the beta. Start the closed test early | Open | |
| N8 | Apple, Google Play, AWS and Neon accounts are not confirmed set up | High | Medium | Greatness | Confirm each one. Apple enrolment is the slowest, so start it first. AWS and Neon are needed from 2026-12-24 | Open | |
| N9 | Owner split (Greatness: core and iOS, David: Android and API) was never confirmed by David | Low | Medium | Both | David finished his Android setup and the Android greeting app is merged (PR 8), so he is working to this split | Closed | |
| N10 | `/ship-beta` and `.claude/rules/` do not exist. The old `/verify` name clashed with OpenSpec's verify skill | Low | Medium | Greatness | The check skill is now `/repo-verify-change` (decision 0007). Still to write: `/ship-beta` and `.claude/rules/`, each in its own pull request | Open | |
| N11 | Bible translations: store only the cited verses, or bundle full texts. CLAUDE.md now says store no Bible text | Medium | High | Both | Options: A) references plus KJV key verse (beta); B) cited verses in the pastor's translation; C) bundle public-domain texts (KJV, WEB). Licensed translations need permission. A full text is about 4 to 5 MB, estimated. Ask the pastor which translation he uses | Open | |
| N12 | The API, database and import tool are not started, are built over the holidays, and the beta depends on them | High | Medium | Both | Database and import by 2026-12-27, API live by 2026-12-31. If it is not, revisit the beta date (decision 0006) | Open | |
