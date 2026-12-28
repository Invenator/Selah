# 0009. Upcoming devotionals are saved on the phone

Date: 2026-12-27. Status: ACCEPTED.

**Decision:** the phone downloads every upcoming devotional the server has. Each opens at midnight in the person's own time zone.

**Why:** the Pastor wants the day's devotional to open even with no internet. Months of devotionals are already written, and each is a small text file.

**Rules:**

- Nothing in the app shows or hints that a later devotional exists: no list entry, dot, count, message or alert.
- Once a devotional has opened on a phone it stays open, even if the person travels west.
- An edited devotional is downloaded again at the next sync.

**Accepted limit:** someone technical could read upcoming text from the API, the phone's storage or this public repo. Deleting files later does not remove them from the repo's history.
