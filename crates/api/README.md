# API

The server that sends devotionals to phones, and the job that sends the daily alert.

| Route | What it returns |
| --- | --- |
| `GET /v1/devotionals` | Every devotional with a date, sorted by date, and the server's time |
| `GET /v1/devotionals?updated_since=<time>` | Only those changed at or after that time. The phone sends back the last `server_time` |
| `GET /health` | `{"status":"ok"}`. It does not check the database |

Undated devotionals are never sent. Errors look like `{"error":"Server error"}`, and the details are only in the server's log.

## Local database

You need Postgres 17 or newer on your own computer. Never use the production database here.

```
createdb selah_dev
createdb selah_test
export DATABASE_URL=postgres://localhost/selah_dev
```

`DATABASE_URL` is the only place the address goes. Never write it into a file.

## Run the migrations

```
cargo run -p api --bin migrate
```

It applies every new file in `migrations/` and is safe to run again. If the database is not on your computer, it shows the host and asks first. `-- --yes` skips the question, for an automatic deploy. To change a table, add a new file. Never edit one that is already on `main`, because databases remember which files they have run.

## Run the server

```
cargo run -p api
curl localhost:8080/v1/devotionals
```

Set `PORT` to use another port. Only your own computer can reach it. On AWS Lambda the same program answers Lambda's requests instead of opening a port. It never runs the migrations itself.

## The daily alert

`alert-job` runs on AWS every 15 minutes (`infra/aws/README.md`). It only runs there.

To send today's alert to one time zone now, for a demo or a test, run this from the repo root. It needs the Firebase key file, which must stay outside the repo:

```
export GOOGLE_APPLICATION_CREDENTIALS=~/path/to/the-firebase-key.json
cargo run -p api --bin send-alert -- America/Toronto
```

Use the time zone the phone is set to. It asks you to type `yes`, then **every Android phone in that time zone with the daily alert on** shows it. It skips the once-a-day check, so it can be sent again. It does not look in the database, so on a day with no devotional it still says one is ready.

## Test on Postgres

```
DATABASE_URL=postgres://localhost/selah_test cargo test -p api -- --ignored
```

Each test gets its own new database on the same Postgres, deleted afterwards. The tests refuse any address that is not on your own computer. These tests are skipped by a plain `cargo test`, so nobody needs Postgres just to work on the apps.

## Encryption

A Postgres on your own computer is reached without encryption. Any other must offer it, with a certificate we can check, or the connection fails. `sslmode` in the address can't turn this off. The rule is in `src/database.rs`, and the server, `migrate` and the import tool all use it.

## For the import tool

- The database keeps `updated_at` itself. It moves only when content changes, so write every file each time and leave `updated_at` out.
- Start the import transaction with `LOCK TABLE devotionals IN ACCESS EXCLUSIVE MODE`. Otherwise a phone that syncs while an import is still running could miss those devotionals for good.
