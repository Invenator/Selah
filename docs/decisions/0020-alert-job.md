# 0020. How the daily alert job runs

Date: 2026-12-29. Status: PROPOSED, accepted when its pull request is merged. Plan: `openspec/changes/add-daily-alert-and-saving-ahead/` (section 2). Builds on [decision 0008](0008-daily-alert.md) and [decision 0017](0017-api-on-lambda.md).

**Decision:** a second Lambda function, `selah-alerts`, runs every 15 minutes and sends the 5:30 AM alert through Firebase. It is deployed with the API.

| Decision | Why | Turned down | Who decided |
| --- | --- | --- | --- |
| Greatness builds the job instead of David | An alert is wanted for the Pastor demo | Waiting for David | Greatness |
| A second function in the same stack and deploy as the API | One setup, one deploy, and the public API never holds the Firebase key | A route on the API that a timer calls: strangers could call it too | Claude |
| The key is a setting on the function, cut down to the three parts used | The same way as `DATABASE_URL`, and free | AWS Secrets Manager, which costs money per secret | Claude |
| Talk to Google with two plain web requests | Google has no Rust library of its own, and two requests are all the job needs | A community Google library, with many more parts | Claude |
| The job is left out until `selah-setup` is updated and the key secret exists | Merging can't break the API's deploy | Failing the deploy | Claude |
| Once the job is running, a deploy that would delete it fails | A removed secret would otherwise stop the alerts with only a warning | Deleting it with a warning | Claude |
| Every run that has a time zone due signs in to Firebase, and so does the deploy's check | A bad key shows at deploy, not on the morning of an alert | Signing in only when there is something to send | Claude |
| The job works from the time its run was meant for | A late or repeated run sends the same alerts | The time it happens to start | Claude |
| AWS tries a failed run twice more, and emails after a failure | Phones show one alert a day, so a repeat does no harm, and a silent failure would go unnoticed | No retry; no email | Claude |
| `send-alert` takes one time zone, asks for "yes", and runs on a laptop | It can't alert everyone by accident | Sending to every time zone; a button on GitHub | Claude |

**Good to know:**

- The job asks the database for dates most quarter hours, so Neon wakes far more often than before. Watch its usage page.
- A time zone that is new to the world needs an update of the `chrono-tz` library and a deploy.
- A phone set to a plain offset such as `GMT+05:00`, not a named zone, gets no alert.
