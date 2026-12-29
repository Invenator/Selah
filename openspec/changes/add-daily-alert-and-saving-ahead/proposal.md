# Proposal

## Why

The Pastor wants people to be told when the day's devotional is ready, to set their own reminder, and to read the day's devotional even with no internet. People must not learn that later devotionals already exist.

## What Changes

- The phone saves every upcoming devotional and opens each at local midnight.
- A daily alert at 5:30 AM local time: Firebase on Android, set by the phone on iPhone for now.
- A separate personal reminder, set by the phone.

## Capabilities

### New Capabilities
- `daily-alert`: when alerts arrive, how they are sent and how they are turned off.
- `saving-ahead`: what the phone saves, when a devotional opens and what must stay hidden.

### Modified Capabilities
- `ui-flows`: when permission is first given from Settings, only the chosen alert turns on.

## Impact

- `crates/core` (storage, sync, what has opened), both apps (alerts, settings), `crates/api` (timed job), AWS and Firebase setup. New public core functions need both developers' review.
