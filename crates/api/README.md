# API

The server that sends devotionals to phones. So far it holds only the database table.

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

## Test on Postgres

```
DATABASE_URL=postgres://localhost/selah_test cargo test -p api -- --ignored
```

Each test gets its own new database on the same Postgres, deleted afterwards. The tests refuse any address that is not on your own computer. These tests are skipped by a plain `cargo test`, so nobody needs Postgres just to work on the apps.

## For the import tool

- The database keeps `updated_at` itself. It moves only when content changes, so write every file each time and leave `updated_at` out.
- Start the import transaction with `LOCK TABLE devotionals IN ACCESS EXCLUSIVE MODE`. Otherwise a phone that syncs while an import is still running could miss those devotionals for good.
