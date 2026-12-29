## 1. Shared types and database

- [ ] 1.1 Add `crates/domain` with the types in the API response.
- [x] 1.2 Add the tables as a migration. `devotionals.date` may be empty and is unique when set.

## 2. Import tool

- [ ] 2.1 Add `crates/import`: check files, load them, and print them as API-shaped JSON for the sandbox backup.
- [ ] 2.2 Add the word check between an original and its Markdown file.
- [ ] 2.3 Load `content/devotionals/undated/` with an empty date.
- [ ] 2.4 Test with the Dec 18 devotional: import twice, then change it.

## 3. API

- [ ] 3.1 Add `crates/api` with `GET /v1/devotionals` and `GET /health`, for AWS Lambda and for running locally.
- [ ] 3.2 Leave undated devotionals out of the response.
- [ ] 3.3 Test it against a real Postgres database.

## 4. Go live

- [ ] 4.1 Add the AWS setup and a deploy that keeps every secret out of the repo.
- [ ] 4.2 Greatness connects the Neon, AWS and Firebase accounts.
- [ ] 4.3 Load the Pastor's devotionals into a Neon development branch and check the live route.

## 5. Verify

- [ ] 5.1 Run /repo-verify-change.
