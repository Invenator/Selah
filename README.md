# Selah

Selah is a daily devotional app (sample branding: "God's Embassy | Daily Devotional"). A mobile app for iOS and Android that puts the pastor's daily devotionals in one place. Native screens (SwiftUI, Jetpack Compose) over one shared Rust core.

Status: pre-beta (2026-12-29). The shared Rust core (`crates/core`), the screens on both phones (Today, Past, Settings, Share) and CI exist, and so do the database, import tool and API. The server is live, both apps sync from it, and both have the 5:30 AM alert and the personal reminder. Targets: a sandbox app shown to the Pastor and the church's IT team on the evening of 2026-12-29 and the private beta on 2027-01-08. What to work on next: [docs/ROADMAP.md](docs/ROADMAP.md).

Architecture and rationale: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md). Decisions: [docs/decisions/](docs/decisions/).

## Security: read first

This repo is public. Never commit secrets: no Neon connection string, no AWS or Firebase keys, no Apple or Google signing keys, no `.env` files. Secrets live in GitHub Actions secrets and local environment variables. `.mcp.json` uses `${VAR}` only.

## Setup

### Everyone

1. Install Git and the GitHub CLI (`gh`), then run `gh auth login`.
2. Install Rust with rustup: https://rustup.rs
3. Clone the repo:
   ```
   git clone https://github.com/Invenator/Selah.git
   cd Selah
   ```
   Or over SSH:
   ```
   git clone git@github.com:Invenator/Selah.git
   ```
4. Install Claude Code and sign in with your own Claude account.
5. Run `cargo test` at the repo root. It should pass.

### Neon MCP (optional, for Claude Code)

Claude Code reads the database through `.mcp.json`. The connection is read-only and limited to one project.

1. In the [Neon Console](https://console.neon.tech), create an API key. Admins: switch to the organization, then **Settings** > **API keys**, and pick a project-scoped key. Others: profile menu > **Settings** > **API keys** (a personal key). The key is shown once.
2. Copy the project ID from the project's **Settings** > **General** page.
3. Set both as environment variables. On macOS, add these lines to `~/.zshrc` in a text editor:
   ```
   export NEON_API_KEY="your-key"
   export NEON_PROJECT_ID="your-project-id"
   ```
   On Windows, add them under **Edit environment variables for your account**.
4. Open a new terminal, start `claude` in the repo, approve the project's MCP servers, and check `/mcp`.

Never put either value in a file inside the repo.

### The server's address (both apps)

The apps get new devotionals from our server. Its address stays out of this public repo, so each of us puts it in a file that Git ignores. Without the file, the apps build and run but only show what is built into them.

1. Find the address: AWS console > CloudFormation (Ohio) > `selah-api` > **Outputs** > `ApiUrl`. David gets it from Greatness, privately.
2. On a Mac, run this from the repo root and press Enter. Then paste the address and press Enter again:
   ```
   read -r url && echo "$url" > apps/api-url.txt
   ```
   On Windows, make `apps/api-url.txt` in a text editor, holding only the address.
3. Build again. For the iPhone app, run `./apps/ios/build-core.sh` first.

Each clone and worktree needs its own copy of the file.

### iOS (Greatness, Mac only)

1. Install Xcode 27 or later. The project file uses a format older versions cannot open.
2. Add the iOS Rust targets:
   ```
   rustup target add aarch64-apple-ios aarch64-apple-ios-sim x86_64-apple-ios
   ```
3. From the repo root, build the Rust core for iOS:
   ```
   ./apps/ios/build-core.sh
   ```
   Run it again after any change in `crates/core` or `apps/api-url.txt`.
4. Open `apps/ios/Selah/Selah.xcodeproj`, pick an iPhone simulator and press Run.

### Android (David)

1. Install Android Studio, then the NDK (r28 or later) from **SDK Manager** > **SDK Tools**. The project pins version `30.0.16248370` in `app/build.gradle.kts`; tick **Show Package Details** to pick it.
2. Update Rust and add the Android targets:
   ```
   rustup update
   rustup target add aarch64-linux-android armv7-linux-androideabi x86_64-linux-android i686-linux-android
   ```
3. Install `cargo-ndk`:
   ```
   cargo install cargo-ndk
   ```
4. Open `apps/android` (not the repo root) in Android Studio and press Run. Gradle builds the Rust core and the Kotlin bindings automatically.
5. Every APK you build is also copied to `apps/android/apks/`, named by date and time. Git ignores that folder. Android Studio's Run button is skipped, because its APK only installs from a computer.

Note: Gradle calls cargo at `~/.cargo/bin/cargo`, so Rust must be installed with rustup.

### Repo owner setup on GitHub (once)

GitHub settings are not in the repo, so the repo owner sets them by hand. Everything below is on github.com, on the repo page. Do step 4 only after the `checks` workflow has run on at least one pull request, because GitHub offers a check for selection only after it has run.

1. **Settings > Actions > General:** allow actions, and set **Workflow permissions** to **Read repository contents**.
2. **Settings > Code security:** turn on **Secret scanning** and **Push protection** (free on public repos).
3. Open or update any pull request and wait for the `checks` job to finish.
4. **Settings > Rules > Rulesets > New branch ruleset.** Name it `protect-main`, set Enforcement to **Active**, target the **Default branch**, and tick: **Restrict deletions**, **Block force pushes**, **Require a pull request before merging** (required approvals: 0), and **Require status checks to pass** with `checks` added.
5. Leave the **Bypass list** empty so the rule applies to admins too.
6. Check: a direct push to `main` is rejected, and a pull request with a failed `checks` job cannot be merged.

What the `checks` job runs: no tracked `.env*`, `CLAUDE.local.md` or signing keys; `cargo fmt`, `clippy` and `test`; and OpenSpec validation of all specs plus any change the pull request touches. It needs no secrets. Phone app builds, branch names and commit subjects are checked only by `/repo-verify-change`. Reasons: `docs/decisions/0007-verify-skill-and-ci.md`.

## Commands

| Task | Command |
| --- | --- |
| Format | `cargo fmt --all` |
| Lint | `cargo clippy --all-targets -- -D warnings` |
| Test | `cargo test --workspace` |
| Check a branch before a pull request | `/repo-verify-change` (Claude Code skill in this repo) |
| Check a change against its plan | `/openspec-verify-change` (OpenSpec's own skill) |
| Release checklist | `/ship-beta` (Claude Code skill) |

`/ship-beta` does not exist yet. CI (the `checks` workflow) runs the core checks on every pull request, but still run `/repo-verify-change` yourself first: it also checks branch and commit rules and the phone apps.

### Which check when

| Skill | Question it answers | Run it |
| --- | --- | --- |
| `/repo-verify-change` | Is this branch safe to open as a pull request? Format, lint and tests, secrets, branch and commit rules, OpenSpec validation, changed public core code, phone app builds | At the end of every task list, and before every pull request |
| `/openspec-verify-change` | Does the code match this change's specs, tasks and design? | Before archiving a change |

`/repo-verify-change` only reports. It never fixes, edits or commits. A SKIP means a check could not run (for example, no Android SDK), not that it passed. Why there are two skills: `docs/decisions/0007-verify-skill-and-ci.md`.

**Turn on OpenSpec's verify skill** (once per person, from the repo root). It is off in OpenSpec's default profile:

1. `openspec config profile`, then pick the expanded workflows.
2. `openspec update`
3. Check: `ls ~/.claude/skills | grep openspec-verify-change` shows the skill, and `git status` shows no new files in the repo.

## Shared core

The logic both apps share is in `crates/core`. UniFFI writes the Swift and Kotlin code that calls it. Each app's build does this for you; to run it by hand from the repo root:

```
cargo build -p selah-core
cargo run -p selah-core --features bindgen --bin uniffi-bindgen -- generate target/debug/libselah_core.dylib --language swift --no-format --out-dir target/bindings
```

Use `--language kotlin` for Android. The library file ends in `.dylib` on macOS, `.so` on Linux and `.dll` on Windows (where the name has no `lib` prefix).

## Design repo (private)

UI inspiration and raw church brand material live in a separate private repo, [Selah--design-private](https://github.com/Invenator/Selah--design-private). It holds screenshots of other apps and church logo files, which must not be published here. This repo keeps only the safe results in `design/` (brand notes, later the design sheet).

Clone it next to this repo, not inside it (needs access; ask Greatness):

```
git clone git@github.com:Invenator/Selah--design-private.git
```

Its README has the filing rules. Take the idea, not the artwork: never reuse another app's icons, images or wording in Selah.

## Working together

- One short-lived branch per task, tracked as a GitHub issue.
- Every change goes through a pull request the other person reviews.
- Changes to `CLAUDE.md`, `.claude/rules/` or skills get their own pull request.
- Commits follow [Conventional Commits](https://www.conventionalcommits.org/), for example `feat(core): add today's devotional lookup`. A commit-message check in CI is planned ([decision 0002](docs/decisions/0002-commit-lint-tool.md)); until it exists, follow the format by hand.
- A new dependency needs a one-line reason in the pull request.
- Every pull request lists its decisions: what, why, what was turned down and who decided. Lasting ones also get a note in [docs/decisions/](docs/decisions/) ([decision 0011](docs/decisions/0011-log-decisions.md)).
- Planning: OpenSpec. Run `/opsx:propose`, then `/opsx:apply`, then `/opsx:archive`. Two-line fixes skip the proposal.

## Repo layout

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md#repo-layout).

## License

Code: MIT or Apache-2.0, not yet chosen ([decision 0003](docs/decisions/0003-code-license.md)). Devotional text: no license yet; it belongs to its author until settled.
