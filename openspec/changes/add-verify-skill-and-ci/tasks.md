## 1. Skill and rename (pull request 1, branch `greatness/feat/verify-skill`)

- [x] 1.1 Confirm no skill named `repo-verify-change` exists in `~/.claude/skills/` or `.claude/skills/`; if one does, stop for a decision
- [x] 1.2 Add `.claude/skills/repo-verify-change/SKILL.md` with the checks in design.md; verify by running it on a clean branch (all pass or skip) and on a branch with a deliberate bad commit subject (that check fails)
- [x] 1.3 Add the read-only commands the skill needs to `.claude/settings.json`; verify the file parses as JSON and no command can write or push
- [x] 1.4 Replace each `/verify` with `/repo-verify-change` in `CLAUDE.md` and `README.md`; verify `grep -rn "/verify" CLAUDE.md README.md` finds nothing
- [x] 1.5 Add `docs/decisions/0007-verify-skill-and-ci.md` with the decisions, the rejected options (keep `/verify`; one merged skill) and the reasons; update `docs/RISKS.md` N10 (closed once merged) and the R9, R10 and N3 notes; verify every decision in design.md appears in the note
- [x] 1.6 Add the "which skill when" table and the steps to turn on OpenSpec's verify (`openspec config profile`, then `openspec update`) to `README.md`; verify that after following them `ls ~/.claude/skills` shows `openspec-verify-change`
- [ ] 1.7 Both developers turn on OpenSpec's verify; verify each runs `/openspec-verify-change` once on an active change
- [ ] 1.8 Run `/repo-verify-change` on the branch; verify the report shows no failures

## 2. CI workflow (pull request 2, branch `greatness/ci/checks`)

- [ ] 2.1 Add `.github/workflows/checks.yml` as in design.md; verify with `actionlint` or a YAML parse, and that it uses `pull_request`, `contents: read` and no secrets
- [ ] 2.2 Open the pull request and wait for the `checks` job; verify it passes
- [ ] 2.3 Push a throwaway branch with a badly formatted Rust file, open a draft pull request, and verify `checks` fails on the format step; close the draft without deleting the branch
- [ ] 2.4 Add the GitHub setup steps to `README.md` under a short "Repo owner setup" heading; verify they match design.md decision 6

## 3. GitHub settings (repo owner, manual, after 2.2)

- [ ] 3.1 Set Actions workflow permissions to read-only; verify in Settings > Actions > General
- [ ] 3.2 Create the `protect-main` ruleset with the five rules in design.md; verify a push to `main` is rejected and a pull request with a failed check cannot be merged
- [ ] 3.3 Turn on secret scanning and push protection; verify both show as enabled
- [ ] 3.4 Update `docs/RISKS.md` R9 and R10 to Closed with the date

## 4. Wrap up

- [ ] 4.1 Run `/repo-verify-change` (the skill from 1.2) on every branch before merging
