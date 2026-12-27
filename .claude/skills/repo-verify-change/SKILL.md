---
name: repo-verify-change
description: Check that the current branch is safe to open as a pull request in this repo - Rust format, lint and tests, secrets, branch and commit rules, OpenSpec validation, public core changes, and the phone app builds. Use before opening a pull request, at the end of every task list, or when the user says "repo verify" or "verify the repo". Reports only; never fixes, edits or commits. Not the same as /openspec-verify-change, which checks that the code matches one change's specs, tasks and design.
allowed-tools: Bash(.claude/skills/repo-verify-change/check-repo.sh*), Bash(cargo *), Bash(openspec *), Bash(git status *), Bash(git diff *), Bash(git log *)
---

Check the current branch against the repo's rules. **Report only.** Never edit a file, commit, push, or fix a problem, even a trivial one. Source of truth for what is checked: `openspec/specs/change-verification/spec.md` and `docs/decisions/0007-verify-skill-and-ci.md`.

Run every check below, in order. Do not stop at the first failure. Run commands from the repo root.

## 1. Repo rules (script)

```
.claude/skills/repo-verify-change/check-repo.sh
```

It prints one line per check: tracked secrets files, secret-like text in added lines, branch name, commit subjects and attribution lines, changed public core (UniFFI) code, and unticked OpenSpec tasks. Copy its lines into the report as they are. It never prints a secret's value, and neither should you.

## 2. Rust

Run these three. A missing `Cargo.toml` means skip.

```
cargo fmt --all --check
cargo clippy --all-targets -- -D warnings
cargo test --workspace
```

On failure, show the first error only (file, line, message).

## 3. OpenSpec

```
openspec validate --all --strict
```

On failure, show the validator's message. Unticked tasks are already reported by step 1 as a warning.

## 4. Phone apps

Build an app only when the branch changed files under `apps/ios`, `apps/android` or `crates/core` (`git diff --name-only origin/main...HEAD`). Otherwise report SKIP with that reason.

- **iPhone:** needs `xcodebuild`. From the repo root run `./apps/ios/build-core.sh`, then `xcodebuild -project apps/ios/Selah/Selah.xcodeproj -scheme Selah -destination 'generic/platform=iOS Simulator' build`.
- **Android:** needs the Android SDK (`$ANDROID_HOME` or `~/Library/Android/sdk`) and `cargo-ndk`. From `apps/android` run `./gradlew assembleDebug`.

If a tool is missing, report **SKIP** and name the missing tool. **Never report a skipped build as passed.** Run `git status --short` before and after the builds; any new file that appears is a FAIL ("generated files not ignored").

## 5. Report

One line per check, in this form, then the first fix:

```
PASS  rust-fmt - ...
FAIL  commit-subjects - not type(scope): summary: ba4dd6b
SKIP  android-build - Android SDK not installed
WARN  core-contract - crates/core/src/lib.rs changed; the other person must review
First fix: <the first FAIL, in one sentence, with the exact command or file to change>
```

- FAIL blocks the pull request. WARN needs a human decision (for example the review of a core change). SKIP says what was not checked.
- If everything passed or was skipped, end with "Safe to open a pull request" and list the SKIPs so they are not forgotten.
- If anything failed, end with the first fix only. Do not list a plan of repairs.
