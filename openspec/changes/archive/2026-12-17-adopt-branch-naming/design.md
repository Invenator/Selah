# Design

## Context

`CLAUDE.md` (75 lines, limit 200) holds the Workflow rules. Existing branches use `type/topic` (for example `feat/ios-greeting`). The `guard-push.sh` hook only blocks pushes from `main`, so any other branch name works with it. See proposal.md for motivation.

## Goals / Non-Goals

**Goals:**
- One format both people and Claude can follow without thinking.
- Reuse the commit types so there is one vocabulary, not two.

**Non-Goals:**
- No automated enforcement (hook or CI check). Two people can review names in the PR.
- No renaming of existing branches.

## Decisions

- **Format `name/type/topic`, not `type/name-topic`.** Listing branches then groups by person first. Alternative `type/name-topic` groups by kind of work, which matters less with two people.
- **Names are `greatness` and `david`.** Lowercase first names, matching the GitHub-visible identity of each person.
- **Convention only, no hook.** A hook is more code to maintain and the team is new to this stack. Revisit if names drift.
- **One line in `CLAUDE.md`, detail in a decision note.** Keeps `CLAUDE.md` short as its own rule requires.

## Risks / Trade-offs

- [Claude creates a branch without the prefix] → The rule is in `CLAUDE.md`, which Claude reads every session.
- [Old and new names sit side by side] → Accepted; branches are never deleted, so this fades as new work lands.
