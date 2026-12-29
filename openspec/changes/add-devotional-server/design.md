# Design

## Context

Phones read offline and must hide devotionals that have not opened yet. The API runs on AWS Lambda and the database is Postgres on Neon. The repo is public.

## Goals / Non-Goals

**Goals:** one simple route, safe to call again and again; an import that can be re-run.

**Non-Goals:** user accounts, a writing screen for the Pastor, choosing a Bible version.

## Decisions

- **One route, `GET /v1/devotionals`.** It returns every day, or only days changed since `updated_since`. A few hundred small texts fit in one response.
- **`devotionals.date` may be empty.** It stays unique for dated rows (Postgres allows many empty values in a unique column). Each row is also known by its file name, so an undated one can be re-imported without making a copy.
- **The API leaves undated rows out,** so phones never receive them and the apps need no rule of their own.
- **The phone decides what has opened,** because midnight depends on the person's time zone.
- **`server_time` in each response** is what the phone sends next as `updated_since`, so a wrong phone clock cannot skip changes.
- **The import tool reads only our `.md` format.** Google Docs are converted before that and checked by a person.
- **Import is one transaction per file set.** If one file is wrong, nothing is loaded.
- **A new dated file is matched by title to a stored devotional with no date.** Giving a devotional a date changes its file name, so the name alone would store it twice. Capitals and extra spaces are ignored, because dated files write titles in capitals. A stored devotional whose own file is still there is never matched. If more than one could match, the import stops (decision 0018).
- **Rows whose file is gone are listed, not deleted.** This covers a dated file moved to another date, which leaves the old day showing until a person removes it.
- **One place decides about encryption,** for the server, `migrate` and the import tool. Only a database on the same computer is reached without it.
- **`updated_at` changes only when the content changes,** so re-running the import does not make phones download everything again.
- **GitHub deploys the API to Lambda from templates in `infra/aws/`,** with short-lived AWS access and a cap on how many copies run. Reasons: decision 0017.

## Risks / Trade-offs

- [Upcoming text can be read from the API] → Accepted for now (decision 0009).
- [Neon sleeps when unused, so the first call can be slow] → Phones show saved devotionals first and sync in the background.
- [The address is public, so anyone can call it] → A cap, an email warning and an off switch (decision 0017).
