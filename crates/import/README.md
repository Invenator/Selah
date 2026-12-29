# Import tool

Checks the devotionals in `content/devotionals` and loads them into Postgres. Run it from the repo root.

| Command | What it does |
| --- | --- |
| `cargo run -p import -- check` | Checks every file and lists every problem, by file and field |
| `cargo run -p import -- load` | Checks, then loads everything into `DATABASE_URL`, or nothing if anything is wrong |
| `cargo run -p import -- json --from 2026-12-18` | Prints dated devotionals as JSON for the apps' backup set. Without `--from`, all of them |
| `cargo run -p import -- words` | Compares each original in `raw/` with its `.md` file |

## Good to know

- Loading twice is safe. Phones only download what changed.
- **Giving an undated devotional a date:** move its file out of `undated/`, rename it to the date and add the `date` field. Keep the title the same until it is loaded, because the tool finds the stored copy by title. Rename its original in `raw/` too.
- If it says several undated devotionals have the title, nothing was loaded. Remove the copy you don't want from the database, then load again.
- Rows whose file is gone are listed and left alone. If such a row has a date, phones still get it.
- `json` only prints. `crates/core/seed/devotionals.json` belongs to the apps: ask Greatness before replacing it.
- `words` marks what a person should look at with `CHECK`. It also prints the readings from both sides, to compare by eye.

## Try it on your own computer

Set up a local database first: see [crates/api/README.md](../api/README.md).

```
export DATABASE_URL=postgres://localhost/selah_dev
cargo run -p api --bin migrate
cargo run -p import -- load
```

Tests: `DATABASE_URL=postgres://localhost/selah_test cargo test -p import -- --ignored`

## Load the Neon sandbox branch (Greatness)

Only the sandbox branch. **Never the production branch.**

1. Update your copy of `main` and check the files: `cargo run -p import -- check`
2. In the Neon console, open the project, choose the **sandbox** branch and press **Connect**. Turn **Connection pooling** off and copy the address. Note its host: it starts with `ep-`. Check that it is not the production branch's host.
3. In the terminal, type this and press Enter. Then paste the address and press Enter again. Nothing shows as you paste, and the address stays out of your terminal's history:

   ```
   read -rs DATABASE_URL && export DATABASE_URL
   ```

   Never put the address in a file, a chat or a pull request.
4. Create the tables. Compare the host it shows with the one from step 2, then type `yes`:

   ```
   cargo run -p api --bin migrate
   ```

5. Load the devotionals. Check the host again, then type `yes`:

   ```
   cargo run -p import -- load
   ```

   The first time, everything is listed as added. Run it again and everything should be unchanged.
6. Look at the result: run `cargo run -p api`, then in a second terminal `curl localhost:8080/v1/devotionals`. Undated devotionals must not be there.
7. Forget the address: `unset DATABASE_URL`, or close the terminal.

If it fails:

- **`invalid peer certificate` or `server does not support TLS`:** the connection was not safe, so it stopped before sending the login. Check the address.
- **`DATABASE_URL is not a valid Postgres address`:** copy it again, without quotes or a `psql` in front. If it has `sslmode=verify-full`, change that to `sslmode=require`: the certificate is checked either way.
- **`relation "devotionals" does not exist`:** do step 4 first.
