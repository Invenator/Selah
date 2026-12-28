## Context

Screens may not touch the network or the database (modularity rule 1), so both live in the core. The apps pass in the phone's local date and time, because the core has no time zone database.

## Decisions

- **One object, `DevotionalLibrary`.** Each app opens it once. It holds the SQLite file, and every call goes through it.
- **Devotionals are stored as the API's JSON, one row per date.** A new API field needs no change to the phone's database. The date is its own column, for sorting.
- **SQLite is built into the app** instead of using the phone's copy, so every phone behaves the same.
- **The core splits Markdown into blocks.** Swift and Kotlin only draw them, so bold text and lists match on both phones.
- **Hiding future devotionals is the core's job.** `devotional` and `past` refuse later dates, so a screen can't reveal one by mistake. The core remembers the newest date it opened, so flying west hides nothing. A jump of more than a day is treated as a wrong clock.
- **The backup set never overwrites server text.** It only fills dates the server hasn't sent.
- **`sync` blocks until it finishes.** The apps call it on a background thread. This avoids an async runtime in the core.

## Risks

- The new dependencies add to the download size. Check it against the 20 MB budget on a release build.
- The backup set makes it possible to demo without the server. The release-plan rule still stands: testers must not get text only through new builds.
