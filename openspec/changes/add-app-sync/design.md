# Design

## Context

The core's `sync` asks the server only for changes, saves them, and leaves everything alone when it fails. It blocks for up to 20 seconds. The repo is public, and decision 0010 keeps addresses out of the code.

## Goals / Non-Goals

**Goals:** new days and corrections arrive by themselves; reading never waits for the network when there is something to read.

**Non-Goals:** syncing while the app is closed, a "last updated" line, an offline banner, and removing the backup set.

## Decisions

- **Sync when the app opens or comes back, at most once every 15 minutes.** The time is kept in memory, so a fresh start always asks. After a failure, the next opening asks again. If someone taps Try again while a check is running, or comes back to one that began at least 5 seconds ago, and that check fails, the app asks once more before saying so. The 5 seconds are there because opening the app can ask twice in a moment.
- **The sync runs beside storage, not in its queue.** On iPhone, storage calls take turns, so a slow sync there would hold up every page.
- **Pages reload only when something arrived,** the Reader included, because a past day can be corrected too. Today reloads before the sync counts as finished, so the "isn't here yet" card never flashes by.
- **Today shows it is loading only when it has no devotional and the first check since launch is still running.** With something to read, nothing shows.
- **When that check fails and today has no devotional, Today shows the existing "We couldn't get new devotionals" page.** Try again syncs at once. With a devotional to read, a failure is only logged.
- **One file, `apps/api-url.txt`, for both apps.** Gradle puts it in the Android app, and `build-core.sh` puts it in the iPhone app. Without it the app builds and runs but never syncs, as in CI. A wrong address stops the build.

## Risks / Trade-offs

- [The address can be read out of the app] → It is not a secret. The server's cap and warnings protect it (decision 0017).
- [An iPhone that isn't opened doesn't learn of new days] → Every sync saves all upcoming days, so this only matters when the Pastor sends one late.
- [A devotional taken off the server stays on phones] → Known limit of the API's reply.
