# 0010. Personal accounts now, church accounts later

Date: 2026-12-27. Status: ACCEPTED.

**Decision:** Neon, AWS and Firebase start on personal accounts and are handed to the church after the first showing. Apple and Google Play enrolment waits until the church can enrol as an organization.

**Why:** the church's organization email and papers will not be ready in time, and enrolling as a nonprofit can bring fee waivers and credits.

**What this means:**

- The Selah accounts are opened in Greatness's name with a `+selah` alias of Greatness's personal email (added 2026-12-28). This keeps Selah's sign-ins and mail apart from personal ones. The address itself is not written here, because this repo is public.
- No TestFlight or Play testing yet. The sandbox app is installed directly, with the test ID `org.godsembassy.selah.dev`. The real ID is kept for the church's accounts.
- Apple only transfers apps already released on the App Store, so nothing is uploaded from a personal account.
- Every address and key lives in settings or secrets, never in code, so the handover only changes credentials.
