## Why

The Pastor and the IT team need an app they can hold and test by December 29, before the church has Apple or Google developer accounts. Today both apps show one line of text.

## What Changes

- The shared core stores devotionals and settings on the phone, picks the right one for the user's own date, works out alert times and syncs from the API.
- A backup set of devotionals ships inside the app, so the demo works if the server is late. Greatness approved this on 2026-12-27. It comes out once the server is live.
- Both apps get the Today, Past, Reader and Settings screens in Morning Light.
- Sandbox builds use the app ID `org.godsembassy.selah.dev`, so `org.godsembassy.selah` stays free for the church's accounts.
- GitHub builds both apps on every pull request that touches them.

## Capabilities

### New Capabilities

- `phone-library`: what the shared core keeps on the phone, and what it promises both apps.

### Modified Capabilities

None. Screens follow `ui-flows`. Alert rules are specified in their own change.

## Impact

- `crates/core`: new public functions for Swift and Kotlin, and new dependencies (SQLite, HTTPS, Markdown, JSON).
- `apps/ios`, `apps/android`: starter screens replaced.
- `.github/workflows`: one new workflow. It needs no secrets.
