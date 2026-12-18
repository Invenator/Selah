# Proposal

## Why

Branch names today carry no owner. With two people building Selah and a rule to never delete branches, the branch list will grow and nobody can tell at a glance whose branch is whose. The conventions are also written nowhere: `CLAUDE.md` only says "short-lived branch".

## What Changes

- New branch name format: `<name>/<type>/<short-topic>`.
  - `name`: `greatness` or `david`.
  - `type`: the same types as commit messages (feat, fix, docs, refactor, test, chore, ci, build).
  - `short-topic`: kebab-case, a few words.
  - Example: `greatness/docs/branch-naming`, `david/feat/android-greeting`.
- Applies to new branches only. Existing branches keep their names; none are renamed or deleted.
- One line added to the Workflow section of `CLAUDE.md`.
- A short decision note `docs/decisions/0004-branch-naming.md` explaining the choice.

## Capabilities

### New Capabilities
None. This is a team convention, not system behaviour.

### Modified Capabilities
None.

This change sets `skip_specs: true` in `.openspec.yaml`: it changes documentation only.

## Impact

- `CLAUDE.md` (one line added; file stays under 200 lines).
- `docs/decisions/0004-branch-naming.md` (new).
- No code, CI, hooks or dependencies change. The `guard-push.sh` hook only checks for `main`, so it is unaffected.
- `CLAUDE.md` changes go in their own pull request, so this PR contains nothing else.
