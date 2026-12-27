# Proposal

## Why

CLAUDE.md says "run /verify" at the end of every task list, but the skill does not exist, so each task list falls back to `cargo fmt --all --check`. There is no CI either (risks R10, N3, N10), and `main` has no GitHub protection (R9). Today the only gate before a merge is whoever remembers to run the checks. The beta is due 2027-01-08, and the API and database work starting now adds more code to check.

## What Changes

- New project skill `/repo-verify-change` in `.claude/skills/repo-verify-change/`. It runs the full pre-pull-request check and prints one line per check. It never fixes or commits anything.
- OpenSpec's own `/openspec-verify-change` stays as it is and is used alongside ours. Ours asks "is this branch safe to open as a pull request?"; OpenSpec's asks "does the code match this change's specs, tasks and design?". The README says which to run when.
- New GitHub Actions workflow `.github/workflows/checks.yml` that runs the same core checks on every pull request.
- The name `/verify` is retired. Every mention of `/verify` in `CLAUDE.md`, `README.md` and `docs/RISKS.md` becomes `/repo-verify-change`. New task lists end with "run /repo-verify-change". Before archiving a change, run `/openspec-verify-change` too.
- A short decision note `docs/decisions/0007-verify-skill-and-ci.md`, the source of truth for later questions: why two skills with these names, the options rejected (keep `/verify`; one merged skill), why a script checks commit subjects for now, why app builds stay out of CI for the beta, and why branch protection requires 0 approvals.
- README setup steps for each developer to turn on OpenSpec's verify skill (it is off in the default `core` profile), and a "which skill when" table.
- Setup steps for the repo owner on GitHub (protect `main`, require the check). These are manual and listed in `design.md` and `README.md`.
- Splits into two pull requests, as `CLAUDE.md` requires skill and `CLAUDE.md` edits to stand alone: (1) the skill plus the rename in `CLAUDE.md`, `README.md` and `docs/RISKS.md`; (2) the workflow.

Not changed: the commit-message linter choice in decision 0002 stays open. This change checks commit subjects with a small script, not a new tool. App builds (iOS, Android) run only in the skill, not in CI.

## Capabilities

### New Capabilities
- `change-verification`: the checks a developer or Claude runs locally before opening a pull request, and how they are reported.
- `pull-request-checks`: the checks GitHub runs on every pull request, and the rules that make them required on `main`.

### Modified Capabilities
None.

## Impact

- New: `.claude/skills/repo-verify-change/SKILL.md`, `.github/workflows/checks.yml`, `docs/decisions/0007-verify-skill-and-ci.md`.
- Edited: `CLAUDE.md` (the `/verify` mentions only), `README.md` (Commands table and setup note), `docs/RISKS.md` (R9, R10, N3, N10).
- `.claude/settings.json` may gain read-only commands for the skill (for example `git ls-files`, `git branch --show-current`). This is part of the skill pull request.
- New dependency: the OpenSpec CLI, pinned, installed in CI so `openspec validate --strict` can run. Reason: it is the only validator for specs and changes.
- GitHub settings change (manual, by the repo owner): branch protection on `main`.
- No clash: OpenSpec's `openspec-verify-change` and our `repo-verify-change` have different names and different jobs. See `design.md`.
