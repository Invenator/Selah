# 0007. Check skill and CI

Date: 2026-12-23. Status: ACCEPTED. Plan: `openspec/changes/add-verify-skill-and-ci/`.

**Decision:** the repo has two verify skills with different jobs, and a GitHub Actions workflow for the core checks.

| Skill | Question | Owner |
| --- | --- | --- |
| `/repo-verify-change` | Is this branch safe to open as a pull request? | This repo (`.claude/skills/repo-verify-change/`) |
| `/openspec-verify-change` | Does the code match this change's specs, tasks and design? | OpenSpec (in each person's `~/.claude/skills/`) |

Every task list ends with "run /repo-verify-change". A change is also checked with `/openspec-verify-change` before it is archived.

**What `/repo-verify-change` checks:** Rust format, lint and tests; no secrets or tracked `.env*`, `CLAUDE.local.md` or signing keys; branch name; commit subjects and no attribution lines; `openspec validate --all --strict`; unticked OpenSpec tasks (warning); changes to public UniFFI code (warning, the other person must review); phone app builds. A missing tool is reported SKIP, never PASS. It only reports and never fixes or commits.

**Why two skills:** they answer different questions. OpenSpec's skill needs a change; ours also works on a branch with no change, and checks the repo's own rules.

**Rejected:**
- *Keep the name `/verify`.* It clashes in meaning with OpenSpec's `/opsx:verify` (risk N10).
- *One merged skill named `/openspec-verify-change`.* OpenSpec regenerates that skill on `openspec update` and it lives in each person's `~/.claude/skills/`, so we cannot extend it. A project skill with the same name could be shadowed by a personal copy.

**CI:** one job, `checks`, on every pull request to `main`: tracked-file check, format, lint, tests, and OpenSpec validation of all specs plus the changes the pull request touches (untouched changes are not validated in CI, so one broken change cannot block every other pull request; the skill validates everything). No secrets are needed, and it uses `pull_request` (not `pull_request_target`) with read-only permissions. Not in CI for the beta: phone app builds (they need macOS and Android runners; replaced by [0014](0014-app-builds-in-ci.md)), branch-name and commit-subject checks (commit linter is decision 0002, still open).

**Branch protection on `main`:** set by the repo owner by hand in GitHub, after the workflow has run once: require a pull request and the `checks` job, block force pushes and deletion, empty bypass list. Required approvals stay at 0 for now; `CLAUDE.md` asks for the other person's review only on core contract changes. Steps: `openspec/changes/add-verify-skill-and-ci/design.md`, decision 6.

**Where this is written down:** this note (why, rejected options), `CLAUDE.md` and the README Commands table (what to run), the specs `change-verification` and `pull-request-checks` (what each check must do, in `openspec/specs/` once the change is archived), and `docs/RISKS.md` (what is still open). If they disagree, fix them to match this note.

**Known limits:** the secrets scan is a pattern list, a safety net and not a guarantee. The commit-subject check is a script, not the linter chosen in decision 0002.
