# 0011. How the November and December devotionals were added

Date: 2026-12-28. Status: ACCEPTED. Pull request #52.

**Decision:** keep the Pastor's text as written, and accept the oddities below for now instead of holding the devotionals back.

**Left as they are (decided by Greatness):**

- 5 Nov has the same prayer points and readings as 2 Nov. It may be a copy slip.
- 1 Dec has the same prayer points and readings as the undated "Be strong in the Lord".
- 2 Nov mentions "the last devotion", which seems to be the undated "The Gift of Men". Readers will not see that one.

**Translation labels:** the Word files named no translation for 3, 6, 25 and 26 Nov. Each quoted verse was compared with the versions on biblehub.com and matched the New King James Version word for word (capitals aside), so they are labelled `NKJV`. If a verse had not matched, the label would have stayed empty.

**Conversion choices:**

- Titles come from the date list and are in capitals, like the earlier files.
- `series` is the same line the earlier files have.
- `blessing` is empty. Closing lines stay in the body.
- Outer quote marks and verse numbers are removed from key verses.
- Underline, colour and highlight are not kept, because Markdown has none. The originals in `content/devotionals/raw/` still have them.

**To revisit:** ask the Pastor about the three items above if readers notice them, or before these files are loaded into the database.
