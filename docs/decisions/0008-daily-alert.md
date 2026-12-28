# 0008. Daily alert and personal reminder

Date: 2026-12-27. Status: ACCEPTED.

**Decision:** two separate notifications.

- **Daily alert:** 5:30 AM in the person's own time zone, on by default, can be turned off in Settings.
- **Personal reminder:** any time the person picks, off until they set it. Snooze comes later.

Android gets the daily alert from Firebase, sent by a timed job on AWS. The iPhone sets its own from saved devotionals. The personal reminder is always set by the phone.

**Why:**

- Firebase can wake a sleeping Android phone. Alarms the phone sets itself can run an hour late or more.
- Free Apple accounts cannot use push notifications, and enrolment waits for the church (decision 0010).
- Each platform uses one method, so nobody gets two alerts.

**How Android works:** each phone joins a Firebase topic for its time zone. The job runs every 15 minutes and sends to the time zones where it has just turned 5:30, if that day has a devotional. The message has no text. The app checks the switch before showing anything.

**Rejected:**

- *Scheduling in the Firebase console.* It is manual, and no source confirms that sending by local time works with our on/off switch.
- *An alert at upload.* It would tell people that later devotionals already exist.

**Revisit when:** the church's Apple account exists. The iPhone then moves to Firebase and stops setting its own daily alert.
