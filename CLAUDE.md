# CLAUDE.md

Selah (repo: github.com/Invenator/Selah). Church devotional app (iOS and Android). Two people build it with Claude Code: Greatness (Rust core, iOS) and David (Android, API). Target: private beta 2027-01-08.

Full design: `docs/ARCHITECTURE.md`. Decisions: `docs/decisions/`. App behaviour specs: `openspec/`.

## Hard rules

- The repo is PUBLIC. Never write secrets, keys, tokens or connection strings into any file. Use environment variables or GitHub Actions secrets. In `.mcp.json` use `${VAR}` only.
- Never touch the production Neon branch. Use a dev branch.
- Never commit `CLAUDE.local.md`, `.env*`, signing keys or Firebase files (`google-services.json`, service account keys).
- Commits follow Conventional Commits: `type(scope): summary`. Types: feat, fix, docs, refactor, test, chore, ci, build. Scopes: core, domain, api, import, ios, android, ci, docs, claude.
- Never push to `main`. Work on a short-lived branch and open a pull request.
- Never delete branches, local or remote, including after a pull request is merged.
- Commits and pull request bodies carry no `Co-Authored-By`, "Requested by" or other attribution lines. They go out under the person's GitHub login (Invenator).

## Stack

- iOS: SwiftUI. Android: Jetpack Compose.
- Shared core: Rust, exposed to Swift and Kotlin with UniFFI. Phone storage: SQLite.
- API: Rust, Axum, AWS Lambda. Database: Postgres on Neon.
- CI: GitHub Actions. Planning: OpenSpec.

## Layout

```
crates/domain    shared data types (core and API)
crates/core      phone logic, exposed to Swift and Kotlin
crates/api       Axum server for AWS Lambda, and the timed alert job
crates/import    checks the .md devotionals, loads Postgres
apps/ios         SwiftUI app
apps/android     Compose app
openspec/        specs and change proposals
docs/decisions   one short note per decision
design/          church brand notes and design sheet (not app code); rules in design/README.md
```

## Related repo

UI inspiration and raw church material live in the private repo `Invenator/Selah--design-private`, cloned next to this one (`../Selah--design-private`). Never copy its third-party screenshots or church assets into this public repo. Take the idea, not the artwork.

## Modularity rules

1. Screens never call the network or the database. They call the core.
2. Each new feature gets its own module, screen folder and API route.
3. The core's public functions are a contract. Changing one needs the other person's review.
4. A new dependency needs a one-line reason in the pull request.

## Data model

Tables: `authors`, `devotionals` (one per date, unique; a devotional with no date yet has an empty date and is never shown), `prayer_points`, `readings`. Body is Markdown. Store no Bible text beyond the key verse: readings are references only. The key verse keeps the translation the Pastor quotes, with its label.

## Commands

- Format: `cargo fmt --all`
- Lint: `cargo clippy --all-targets -- -D warnings`
- Test: `cargo test --workspace`
- Full check before a pull request: `/repo-verify-change`. Before archiving a change: `/openspec-verify-change`. Release: `/ship-beta`.

## Workflow

- Use OpenSpec for any change bigger than a two-line fix: `/opsx:propose`, then `/opsx:apply`, then `/opsx:archive`.
- Every task list ends with "run /repo-verify-change".
- Name new branches `<name>/<type>/<short-topic>`: name is `greatness` or `david`, type is a commit type. Example: `david/feat/android-greeting`. Old branches keep their names.
- Keep pull requests small. Explain each change in plain words in the PR description; the team is new to Rust.
- Changes to this file, `.claude/rules/` or skills go in their own pull request.
- Keep this file under 200 lines. Put area-specific rules in `.claude/rules/`.

## Log decisions

Applies to every Claude session: web, app and terminal. Greatness and David review Claude's work from these notes.

- Every pull request description has a `## Decisions` section. For each choice, give: what was chosen, why, what was turned down, and who decided (Greatness, David or Claude).
- Log a choice when a reviewer could reasonably have picked differently: behaviour, wording, data, a tool, a default, something left out, or a departure from a spec or mockup. Always log the ones Claude made alone.
- No such choices: write "None". Never leave the section out.
- Keep it current: when a later commit or a chat changes a decision, update the section before merging.
- A decision that outlives the pull request (architecture, product behaviour, process, accounts) also gets a note in `docs/decisions/`, in the same pull request. If a later one replaces it, mark the old note as replaced and link the new one. Never delete it.
- Never guess who decided or why. Write "not recorded" if you don't know. No secrets or private details.
- Naming who decided is not an attribution line.

## Performance budgets

Today's devotional on screen within 1 second of cold start. Download under 20 MB. Reading works fully offline after first sync, including upcoming days once they open. Measure on a mid-range Android phone.

## Beta scope

In: today's devotional, past devotionals, offline reading with upcoming days saved ahead, 5:30 AM daily alert, personal reminder, share, text size, dark mode.
Out: user accounts, payments, community features, any other server push, publishing dashboard, Bible version choice, audio, full Bible reader.

Never show or hint that a later devotional already exists (no counts, dots, messages or alerts). See decisions 0008 and 0009.

## Style

- Explain Rust concepts simply when introducing them.
- Be concise on specific asks. Give detail when asked for research.
- Look: mid-premium and refined.
