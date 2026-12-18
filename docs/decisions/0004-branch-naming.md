# 0004. Branch naming

Date: 2026-12-17. Status: ACCEPTED.

**Decision:** new branches are named `<name>/<type>/<short-topic>`.

- `name`: `greatness` or `david`.
- `type`: a commit type (feat, fix, docs, refactor, test, chore, ci, build).
- `short-topic`: a few words, kebab-case.
- Examples: `greatness/docs/branch-naming`, `david/feat/android-greeting`.

**Why:** two people share the repo and branches are never deleted, so the list keeps growing. The name prefix shows whose branch is whose at a glance, including in `git branch -a`.

**Alternative considered:** `type/name-topic` (for example `feat/greatness-ios-greeting`). Rejected: it groups by kind of work, which matters less than grouping by person with two people.

**Scope:** new branches only. Existing branches keep their names and none are renamed. Names are checked in pull request review; no hook enforces them.
