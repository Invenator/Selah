# Proposal

## Why

The Dec 13 gate is missed: no iPhone or Android screen shows text produced by Rust yet. Every beta feature depends on this bridge, and build setup is the top technical risk (R1).

## What Changes

- Add a Cargo workspace and the shared core in `crates/core`, with one function that returns a line of text.
- Connect the core to Swift and Kotlin with UniFFI.
- Add a SwiftUI app in `apps/ios` that shows the text (owner: Greatness).
- Add a Jetpack Compose app in `apps/android` that shows the text (owner: David).
- Document the build steps for both platforms in `README.md`.

Not included: API, database, Neon, offline storage, devotional content, CI, signing and store uploads.

## Capabilities

### New Capabilities

- `shared-core-bridge`: both apps get their text from the shared Rust core, and can be built from a clean checkout.

### Modified Capabilities

None.

## Impact

- New code in `crates/core`, `apps/ios` and `apps/android`.
- New dependencies: `uniffi` (generates the Swift and Kotlin glue); on Android, JNA (lets Kotlin call native code), Jetpack Compose libraries and the `cargo-ndk` tool.
- The core's public function is a contract between the two developers, so it needs the other developer's review.
