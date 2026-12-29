# Design

## Context

Decisions 0008 (alerts), 0009 (saving ahead) and 0010 (accounts). Free Apple accounts cannot use push notifications.

## Goals / Non-Goals

**Goals:** the right alert at 5:30 AM wherever the person is, and no hint of later devotionals.

**Non-Goals:** snooze, Firebase on iPhone, alerts for anything other than the daily devotional.

## Decisions

- **One Firebase topic per time zone:** `daily-alert-v1.` plus the phone's time zone name, with `/` written as `.` and `+` as `~`. Example: `daily-alert-v1.America.Toronto`. No list of phones is stored.
- **When a phone leaves its topic:** when the alert is off or Android isn't allowing it, because Firebase slows down phones whose messages show nothing. It joins again when Firebase gives the phone a new id, as after a restore.
- **A timed job every 15 minutes,** because every time zone is a multiple of 15 minutes from UTC. It sends to the zones whose local time is 5:30 to 5:44.
- **Data message with no text:** `type` = `daily_devotional`, `date` = the local date, `demo` = `0` or `1`. The app writes the alert, so it can check the switch first. `demo` = `1` skips the once-per-date check.
- **High priority, and expires at local midnight.**
- **Send to the topic, not to one phone, and include old time zone names:** the Android app ignores a message from another time zone's topic, and a phone may report an older name, such as `Asia/Calcutta` for `Asia/Kolkata`. This applies to the send-now command too, with `demo` = `1`; it sends to the one time zone name it is given, so give it the name the phone reports.
- **iPhone:** at every open and sync, reset the alerts for the next 30 saved days. Apple's older notification docs say an app keeps at most 64. They have no fixed time zone, so they follow the phone. The app remembers which dates already alerted, so a flight west does not repeat one.
- **Where the job lives:** in `crates/api`; the job is its own module and program, separate from the API route. How it runs on AWS: decision 0020.

## Risks / Trade-offs

- [The job runs twice for one slot] → The app shows one alert per date.
- [A phone joins two topics after a time zone change] → The app leaves the old topic, ignores anything still sent to it, and shows one alert per date.
- [Android delays the personal reminder] → Ask for "Alarms & reminders" when someone sets one.
