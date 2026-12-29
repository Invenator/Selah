# Design

## Context

The repo has no Rust, Swift or Kotlin code. On the Mac, Xcode 27.3, an iOS 27.3 simulator and the three iOS Rust targets are installed. It has no Java, Android Studio or NDK, so the Android half is built and checked on David's machine. See proposal.md for motivation.

## Goals / Non-Goals

**Goals:**
- Prove the full path from Rust to a screen on both platforms.
- Leave a build setup that later features reuse unchanged.

**Non-Goals:**
- Visual design, navigation, `crates/domain`, automatic builds in CI, release signing.

## Decisions

- **Package name `selah-core` in `crates/core`.** A package named `core` would clash with Rust's built-in `core` library.
- **One function, `greeting() -> String`, exported with UniFFI macros.** Macros avoid a separate interface file. UniFFI 0.33, with `Cargo.lock` committed so both machines use the same version.
- **Bindings generator inside the workspace** (a `uniffi-bindgen` binary in `selah-core`, behind a feature). A globally installed tool could drift from the library's version.
- **Library types `cdylib` and `staticlib`.** Android loads the first, iOS links the second.
- **iOS: a script, `apps/ios/build-core.sh`,** builds the device and both simulator targets, joins the simulator ones, packages an XCFramework and writes the Swift bindings under `apps/ios/build/` (already ignored by Git). Run it before opening or building in Xcode. An Xcode build phase was considered and rejected for now: script sandboxing makes running Cargo there fragile.
- **Android: Gradle tasks,** not a shell script, because David's operating system is not recorded and Gradle runs on all of them. One task runs `cargo ndk` for `arm64-v8a`, `armeabi-v7a`, `x86_64` and `x86`; one generates the Kotlin bindings. Both write under `app/build/`. Register them with the `androidComponents` API: UniFFI's sample uses `libraryVariants`, which the current Android Gradle plugin no longer offers by default.
- **Android tool floors:** NDK r28 or later and Android Gradle plugin 8.5.1 or later (16 KB pages by default), JNA 5.17.0 or later (its 16 KB fixes), target and compile level 36. David picks the current stable versions above these.
- **Minimum OS:** iOS 17.0 and Android API 26. Confirmed as covering the church's phones.
- **App identifier:** `org.godsembassy.selah` on both platforms, named for the church. It cannot change once the app is uploaded to a store.

## Risks / Trade-offs

- Build setup takes longer than expected (R1). -> Do the core first, then check each platform on its own.
- The Android half waits on David's setup. -> iOS can land in its own pull request. The change stays open until both pass.
- The iOS script must be re-run after core changes. -> Document it; automate later.
- Stripping symbols from the library can stop binding generation. -> Leave symbol stripping off in this change.
