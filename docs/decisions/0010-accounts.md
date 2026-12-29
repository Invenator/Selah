# 0010. Personal accounts now, church accounts later

Date: 2026-12-27. Status: ACCEPTED.

**Decision:** Neon, AWS and Firebase start on personal accounts and are handed to the church after the first showing. Apple and Google Play enrolment waits until the church can enrol as an organization.

**Why:** the church's organization email and papers will not be ready in time, and enrolling as a nonprofit can bring fee waivers and credits.

**What this means:**

- No TestFlight or Play testing yet. The sandbox app is installed directly, with the test ID `org.godsembassy.selah.dev`. The real ID is kept for the church's accounts.
- Apple only transfers apps already released on the App Store, so nothing is uploaded from a personal account.
- Every address and key lives in settings or secrets, never in code, so the handover only changes credentials.

## Account setup (2026-12-28)

All of these are in Greatness's name for now. No address, key, password or account number is written here, because this repo is public.

| Account | Signed in with | What was set up |
| --- | --- | --- |
| AWS | A `+selah` alias of Greatness's personal email | New account that holds only Selah, on the paid plan, in US East (Ohio). Card on file, spend limit of US$20 a month |
| Neon | The same `+selah` alias | Organization `Selah`, project `selah`, in AWS US East (N. Virginia). Postgres only. A `sandbox` branch made from `production` |
| Firebase | Greatness's main Google account, because an alias is not a separate Google account | Project `selah`, Google Analytics off. Android app `org.godsembassy.selah.dev` |
| GitHub | The existing Selah repo | Two Actions secrets: `DATABASE_URL` and `FIREBASE_SERVICE_ACCOUNT` |

### Decisions

"Turned down" says "not recorded" where nobody wrote down another option.

| Decision | Why | Turned down | Who decided |
| --- | --- | --- | --- |
| Open AWS and Neon with a `+selah` alias | Keeps Selah's sign-ins and mail apart from personal ones, and gives AWS an account that can be handed over whole | A separate Gmail for Selah; an existing AWS account | Greatness |
| AWS paid plan | A free-plan account closes after 6 months or when its credits run out, which would stop the server | Free plan | Greatness, on Claude's advice |
| US$20 a month AWS spend limit | Protects the card. It is the lowest AWS allows | not recorded | Greatness, on Claude's advice |
| AWS and Neon both in N. Virginia. **Replaced on 2026-12-29:** AWS is in Ohio ([decision 0017](0017-api-on-lambda.md)) | Keeps the server close to its database | not recorded | Greatness, on Claude's advice |
| Neon for Postgres only | The app has no sign-in or file uploads, and the API runs on AWS | Neon's extra services and its automatic code setup | Greatness, on Claude's advice |
| A Neon `sandbox` branch that never auto-deletes, used by `DATABASE_URL` | The sandbox app's server will read from it, so nothing touches `production` | Deleting it on a timer | Greatness, on Claude's advice |
| Firebase under Greatness's main Google account | An alias is not a separate Google account | not recorded | Greatness, on Claude's advice |
| Google Analytics off | Firebase is only needed for the daily alert. Analytics collects data about users that we would have to disclose | Analytics on. It can be turned on later | Greatness, on Claude's advice |
| Android app `org.godsembassy.selah.dev` in Firebase | It matches the test ID the Android app already uses (#46) | `org.godsembassy.selah`, kept for the church's accounts | Greatness, on Claude's advice |
| Private values in GitHub Actions secrets | The repo is public | not recorded | Greatness, on Claude's advice |

### Good to know

- **The spend limit is a cap, not a charge.** If Selah reaches it, [AWS pauses the project](https://builder.aws.com/content/3Mp9RzJDaVtCd39TPWUMb6HJZDC/our-top-faqs-for-the-new-aws-experience-answered) until the limit is raised: the server and the Android daily alert stop, but devotionals already saved on phones still open.
- `DATABASE_URL` uses connection pooling. `FIREBASE_SERVICE_ACCOUNT` is the key the server uses to send alerts.
- `google-services.json` goes to David privately and stays out of Git.
- **Nothing is created by hand in AWS Lambda.** The deploy setup creates it once the API is written, along with a separate AWS access for deploying.
