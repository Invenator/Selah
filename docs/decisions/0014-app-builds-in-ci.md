# 0014. Build both apps on GitHub

Date: 2026-12-28. Status: ACCEPTED. Plan: `openspec/changes/add-sandbox-app/`.

**Decided by:** Greatness (to build both apps in CI).

**Decision:** a second workflow, `apps`, builds the Android and iPhone apps on pull requests that touch `apps/`, `crates/core`, `crates/domain`, the Cargo files or the workflow itself. It needs no secrets. This replaces one line of [0007](0007-verify-skill-and-ci.md): app builds were to stay out of CI for the beta.

**Why:** both apps now have real screens on a shared core, so a change on one side can break the other. We want to know before trying it on a phone.

**What it does:** Android builds the test app and runs its unit tests on Linux. iPhone builds the Rust core and the simulator app on GitHub's `xcode-27` Mac runner. Both test builds are kept for 7 days.

**Not covered:** Android emulator tests, iPhone tests, release builds and signed builds.

**Rejected:** *required check on `main`.* A workflow limited to some folders never reports on other pull requests, so a required check would block them.
