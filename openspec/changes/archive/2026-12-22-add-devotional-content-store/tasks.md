## 1. Add the store

- [x] 1.1 Create `content/devotionals/raw/2026-12-18.txt` with the pastor's WhatsApp text, unchanged.
- [x] 1.2 Create `content/devotionals/2026-12-18.md`: fields at the top, body in Markdown (`*x*` to `**x**`, `_x_` to `*x*`).
- [x] 1.3 Check that the YAML parses and holds 5 prayer points and 3 readings.

## 2. Verify and open the pull request

- [x] 2.1 Run /verify. The skill does not exist yet, so run `cargo fmt --all --check` instead; no Rust files change.
- [x] 2.2 Commit (`feat(import): ...`), push `greatness/feat/devotional-content-store`, open a pull request into `main` with a plain-words description.
