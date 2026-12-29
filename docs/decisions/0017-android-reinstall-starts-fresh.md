# 0017. Reinstalling Selah on Android starts fresh

Date: 2026-12-29. Status: ACCEPTED for the beta.

**Decision:** Android doesn't back up anything Selah saves. After a reinstall, or on a new phone, Selah opens like the first time: Welcome, then the page about alerts, and the usual text size and look.

**Why:** Android would bring back Selah's settings, but not its permission to show alerts. Daily alert would be saved as on, Welcome would count as seen, and nothing would ask again, so no alert would ever come. Devotionals are not lost: the app has its own and will download the rest.

**Turned down:**

- *Keep the backup, and note on each phone whether it has asked.* It would keep the text size and look too, but it is more to build and test before the beta. A good next step if people miss their settings.
- *Keep the backup as it was.* Alerts would silently stop.

**Who decided:** Claude, after a code review found the problem. Greatness and David can change it.

**iPhone:** not looked at here.
