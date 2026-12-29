# API

The server that sends devotionals to phones.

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

It applies every new file in `migrations/` and is safe to run again. To change a table, add a new file. Never edit one that is already on `main`, because databases remember which files they have run.

## Run the server

```
cargo run -p api
curl localhost:8080/v1/devotionals
```

Set `PORT` to use another port. Only your own computer can reach it. On AWS Lambda the same program answers Lambda's requests instead of opening a port. It never runs the migrations itself.

## Test on Postgres

```
DATABASE_URL=postgres://localhost/selah_test cargo test -p api -- --ignored
```

Each test gets its own new database on the same Postgres, deleted afterwards. The tests refuse any address that is not on your own computer. These tests are skipped by a plain `cargo test`, so nobody needs Postgres just to work on the apps.

## For the import tool

- The database keeps `updated_at` itself. It moves only when content changes, so write every file each time and leave `updated_at` out.
- Start the import transaction with `LOCK TABLE devotionals IN ACCESS EXCLUSIVE MODE`. Otherwise a phone that syncs while an import is still running could miss those devotionals for good.
