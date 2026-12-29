# 0015. How the server talks to Postgres

Date: 2026-12-28. Status: PROPOSED, accepted when its pull request is merged. Plan: `openspec/changes/add-devotional-server/`.

**Decided by:** Claude, for David and Greatness to review.

**Decision:**

- `tokio-postgres` runs the queries and `refinery` runs the migrations. Migrations are plain SQL files in `crates/api/migrations/`.
- Migrations are run with their own command, `cargo run -p api --bin migrate`.
- The database keeps `updated_at` itself, with a trigger that compares the old and new content.
- An import locks the table while it writes: `LOCK TABLE devotionals IN ACCESS EXCLUSIVE MODE`.

**Why:**

- `sqlx`, the usual choice, can't be used with its migrations turned on. It names an older SQLite than `crates/core` uses, and Cargo allows only one per workspace, even though the server never uses SQLite.
- With the trigger, a fix typed by hand reaches phones just like an import does, and importing the same files again makes nobody download them.
- Without the lock, a phone that syncs while an import is still running gets a `server_time` later than the rows it couldn't see yet, and never asks for them again.

**Rejected:**

- *`sqlx` without its migrations.* It works, but we would have to write our own migration runner.
- *An older SQLite in the core.* It would change the phone apps to suit the server.
- *The import tool sets `updated_at`.* Every other way of changing a row would have to remember to do it too.
