# 0012. Undated devotionals, and how November and December were added

Date: 2026-12-28. Status: ACCEPTED. Pull request #52.

**Decision:** a devotional may have no date. It is kept in `content/devotionals/undated/`, stored in the database with an empty date, and never shown in the apps (Greatness). The November and December devotionals go in with the Pastor's text as written, and the oddities below are accepted for now.

**Why:** the Pastor has written devotionals that have no day yet, and the dated ones should not wait for small points to be settled.

**How undated ones stay hidden (Claude):** the server leaves them out of its response, so phones never receive them. The import tool knows each one by its file name, so importing again makes no copy.

**Left as they are (Greatness):**

- 5 Nov has the same prayer points and readings as 2 Nov. It may be a copy slip.
- 1 Dec has the same prayer points and readings as the undated "Be strong in the Lord".
- 2 Nov mentions "the last devotion", which seems to be the undated "The Gift of Men". Readers will not see that one.

**Translation labels:** the Word files named no translation for 3, 6, 25 and 26 Nov. Greatness asked for them to be looked up and left empty if not found. Each quoted verse matched the New King James Version on biblehub.com word for word (capitals aside), so they are labelled `NKJV` (Claude).

**Conversion choices (Claude, approved by Greatness):**

- Titles come from the date list and are in capitals, like the earlier files.
- `series` is the same line the earlier files have.
- `blessing` is empty. Closing lines stay in the body.

**Alternatives considered:**

- Holding the devotionals back until the Pastor answers. Turned down for now.
- Having each app hide undated devotionals. Turned down: not sending them needs one rule in one place.
- Leaving the four translation labels empty. Not needed, since each verse matched.

**To revisit:** ask the Pastor about the three items above if readers notice them, or before these files are loaded into the database.
