# 0016. Alert wording, and one switch never turns on the other

Date: 2026-12-28. Status: ACCEPTED.

**Decision:** both apps use the same words, and follow the same rule for permission.

| Alert | Title | Text |
| --- | --- | --- |
| Daily alert | Today's devotional is ready | Take a few quiet minutes with God. |
| Personal reminder | Time for your devotional | Your reminder to read today. |

- Allowing notifications after Welcome turns the daily alert on.
- Someone who first allows them later, by turning on one switch in Settings, gets only that one. This also holds if iOS refuses first and they then allow it in the phone's settings.

**Why:** the reminder comes every day, even on days with no devotional, so its words must not promise one. Someone who said "Not now" and later asks for an 8 PM reminder has not asked for an alert at 5:30 AM.

**Turned down:** turning the daily alert on whenever permission is given, which is what decision 0008's "on by default" could be read to mean.

**Who decided:** proposed by Claude, accepted by Greatness. David still has to agree for Android.

The exact behaviour is in the `daily-alert` and `ui-flows` specs of the `add-daily-alert-and-saving-ahead` change. Builds on [decision 0008](0008-daily-alert.md).
