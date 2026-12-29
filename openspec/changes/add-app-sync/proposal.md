# Proposal

## Why

The server is live, but neither app asks it for devotionals, so phones only show the few built into them. Corrections and new days need a new build.

## What Changes

- Both apps ask the server for changes when they open, in the background.
- New and corrected devotionals show without restarting the app. On iPhone, the daily alerts are set again.
- Today says so when there is nothing to read and the server couldn't be reached.
- Both apps read the server's address from one file that Git ignores.

## Capabilities

### New Capabilities
- `app-sync`: when the apps sync, what shows meanwhile, and where the server's address comes from.

### Modified Capabilities

None.

## Impact

- `apps/ios`, `apps/android` and `apps/ios/build-core.sh`. The core already has `sync`, so its public functions don't change.
- Both developers put the server's address in `apps/api-url.txt` once.
