## Why

Each build overwrites the last APK, and `./gradlew clean` deletes it. We hand APKs to testers, so we want to keep them.

## What Changes

- Every packaged APK is copied to `apps/android/apks/`, which Git ignores.

## Capabilities

### New Capabilities

- `local-apk-copies`: keeping the APKs built on a computer.

### Modified Capabilities

None.

## Impact

`apps/android/app/build.gradle.kts` and `README.md`. No change to the app.
