# 0011. Log the decisions behind every change

Date: 2026-12-28. Status: ACCEPTED when this note is merged.

**Decision:** every pull request has a "Decisions" section that says what was chosen, why, what was turned down and who decided. Lasting decisions also get a note in this folder.

**Why:** Claude writes most of the changes, and Greatness and David check its work afterwards. The code shows what changed, but not which choices were made or whether a person or Claude made them.

**How it works:**

- The rule is in `CLAUDE.md`, which Claude reads in this repo on the web and in the terminal.
- `.github/pull_request_template.md` puts the section in pull requests opened on the GitHub website. Pull requests opened by Claude through the API skip the template, so the `CLAUDE.md` rule covers those.
- A replaced decision is marked and linked, never deleted.

**Alternatives considered:**

- A note in this folder for every small choice. Turned down: too many files to review.
- One running decision log file. Turned down: two people editing the same file causes merge conflicts, and the choice sits away from its code.

**Scope:** new pull requests only. Older ones are not rewritten. No automatic check enforces this yet; it is checked in review.
