# Tasks

## 1. Shared core (Greatness, David reviews)

- [x] 1.1 Add the Cargo workspace and `crates/core` (package `selah-core`); verify `cargo test --workspace` runs
- [x] 1.2 Add UniFFI, `greeting()` with a unit test and the `uniffi-bindgen` binary; verify Swift and Kotlin bindings both generate from the Mac build of the library
- [x] 1.3 Document the core commands in `README.md`; verify they run as written

## 2. iPhone app (Greatness)

- [x] 2.1 Add `apps/ios/build-core.sh`; verify it produces the XCFramework and Swift bindings and Git ignores them
- [x] 2.2 Add the SwiftUI app showing `greeting()`, minimum iOS 17.0; verify it builds in Xcode
- [x] 2.3 Run it on an iPhone simulator; verify with a screenshot that the core's text is shown
- [x] 2.4 Document the iOS steps in `README.md`; verify them on a fresh clone

## 3. Android app (David)

- [x] 3.1 Install Android Studio, NDK r28 or later, the Android Rust targets and `cargo-ndk`; verify `cargo ndk --version` runs
- [x] 3.2 Add the Compose app in `apps/android` (minimum API 26, target 36); verify it builds
- [x] 3.3 Add the Gradle tasks that build the native libraries and Kotlin bindings, and add JNA; verify a clean build produces both without manual steps
- [x] 3.4 Show `greeting()` on screen; verify with an emulator screenshot
- [x] 3.5 Check the Play requirements; verify `zipalign -c -P 16 -v 4` passes on the APK and the target level is 36
- [x] 3.6 Document the Android steps in `README.md`; verify them on a fresh clone

## 4. Integration

- [x] 4.1 Change the text in the core, rebuild both apps with no network at launch; verify both show the new text
- [x] 4.2 Run `/verify` (until that skill exists: `cargo fmt --all --check`, `cargo clippy --all-targets -- -D warnings`, `cargo test --workspace`)

## Workflow follow-up

- Small pull requests: core, then iOS, then Android.
- Mac-only sessions leave group 3 unchecked for David.
- Update risks R1 and R10 in `docs/RISKS.md` after the gate passes.
- Archive the change once both platforms pass.
