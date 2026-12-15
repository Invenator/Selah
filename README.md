# Selah

Selah is a daily devotional app (sample branding: "God's Embassy | Daily Devotional"). A mobile app for iOS and Android that puts the pastor's daily devotionals in one place. Native screens (SwiftUI, Jetpack Compose) over one shared Rust core.

Status: pre-beta. Target: private beta on 2026-12-28.

Architecture and rationale: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md). Decisions: [docs/decisions/](docs/decisions/).

## Security: read first

This repo is public. Never commit secrets: no Neon connection string, no Apple or Google signing keys, no `.env` files. Secrets live in GitHub Actions secrets and local environment variables. `.mcp.json` uses `${VAR}` only.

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

### iOS (Greatness, Mac only)

1. Install Xcode (26.3 or later for the Xcode MCP server).
2. Add the iOS Rust targets:
   ```
   rustup target add aarch64-apple-ios aarch64-apple-ios-sim x86_64-apple-ios
   ```
3. Open `apps/ios` in Xcode and run on a simulator.

### Android (David)

1. Install Android Studio.
2. In Android Studio's SDK Manager, install the NDK.
3. Add the Android Rust targets:
   ```
   rustup target add aarch64-linux-android armv7-linux-androideabi x86_64-linux-android i686-linux-android
   ```
4. Open `apps/android` in Android Studio and run on an emulator or a phone.

You can do steps 1 to 3 now. The build in step 4 needs a small working Rust function pushed to the repo first.

## Commands

| Task | Command |
| --- | --- |
| Format | `cargo fmt --all` |
| Lint | `cargo clippy --all-targets -- -D warnings` |
| Test | `cargo test --workspace` |
| Everything, both apps | `/verify` (Claude Code skill) |
| Release checklist | `/ship-beta` (Claude Code skill) |

Commands marked as skills are created during setup; until they exist, use the cargo commands.

## Working together

- One short-lived branch per task, tracked as a GitHub issue.
- Every change goes through a pull request the other person reviews.
- Changes to `CLAUDE.md`, `.claude/rules/` or skills get their own pull request.
- Commits follow [Conventional Commits](https://www.conventionalcommits.org/), for example `feat(core): add today's devotional lookup`. CI rejects bad messages.
- A new dependency needs a one-line reason in the pull request.
- Planning: OpenSpec. Run `/opsx:propose`, then `/opsx:apply`, then `/opsx:archive`. Two-line fixes skip the proposal.

## Repo layout

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md#repo-layout).

## License

Code: MIT or Apache-2.0, not yet chosen ([decision 0003](docs/decisions/0003-code-license.md)). Devotional text: no license yet; it belongs to its author until settled.
