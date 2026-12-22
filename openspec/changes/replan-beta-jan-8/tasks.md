## 1. Record the decision

- [x] 1.1 Add `docs/decisions/0006-beta-date-server-first.md`.

## 2. Update the docs

- [x] 2.1 Update `docs/ROADMAP.md` with the new stages and dates.
- [x] 2.2 Update the target, timeline and status in `docs/ARCHITECTURE.md` and `README.md`.
- [x] 2.3 Update `docs/RISKS.md`: R4, R10, N8 and a new risk N12.
- [ ] 2.4 Update the target date in `CLAUDE.md` in its own pull request.

## 3. Verify and archive

- [x] 3.1 Run /verify. The skill does not exist yet, so run `cargo fmt --all --check` instead; no Rust files change.
- [ ] 3.2 Archive the change with `/opsx:archive` after both pull requests merge.
