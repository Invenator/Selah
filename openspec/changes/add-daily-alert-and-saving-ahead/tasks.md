## 1. Saving ahead (core)

- [x] 1.1 Store devotionals in SQLite, sync from the API, and return only opened ones.
- [x] 1.2 Test midnight, travel, corrections and hidden upcoming days.

## 2. Server job

Open as of 2026-12-29, David's part. Until it is built, no 5:30 AM alert reaches Android; the iPhone sets its own and doesn't wait. The Android half of 3.4 waits on 2.2, and 4.1 comes last. What the job must send is in `design.md`.

- [ ] 2.1 Add the timed job that finds the time zones at 5:30 AM and sends through Firebase.
- [ ] 2.2 Add a command that sends one alert now, for demos and tests.
- [ ] 2.3 Test time zones, clock changes, topic names and days with no devotional.

## 3. Apps

- [x] 3.1 Android: Firebase, topic for the time zone, alert switch, personal reminder.
- [x] 3.2 iPhone: daily alert from saved days, alert switch, personal reminder.
- [x] 3.3 iPhone: the Welcome screen, and ask for permission after it and from Settings.
- [ ] 3.4 Test one alert overnight on a sleeping Android phone and one offline on an iPhone.
- [x] 3.5 Android: the Welcome screen, and ask for permission after it and from Settings.

## 4. Verify

- [ ] 4.1 Run /repo-verify-change.
