## 1. Document the convention

- [x] 1.1 Add one line to the Workflow section of `CLAUDE.md`: branches are named `<name>/<type>/<short-topic>` (`greatness` or `david`; types as in commits); applies to new branches only.
- [x] 1.2 Create `docs/decisions/0004-branch-naming.md`: date, status, decision, why, alternative considered (`type/name-topic`). Same short style as `0002-commit-lint-tool.md`.

## 2. Verify and open the pull request

- [x] 2.1 Confirm `CLAUDE.md` is still under 200 lines and the current branch name follows the new format.
- [x] 2.2 Run /verify.
- [ ] 2.3 Commit (`docs(claude): ...`), push `greatness/docs/branch-naming`, open a pull request into `main` with a plain-words description.
