# 0002. Conventional Commits linter

Date: 2026-12-12. Status: PROPOSED, not yet confirmed. Tool not verified. As of 2026-12-18 no CI exists in the repo.

**Decision needed:** which tool fails a pull request when a commit message breaks Conventional Commits.

**Why we need one:** Claude pushes commits under our names. The rule is also in CLAUDE.md, but the check catches mistakes.

**Candidates:**

| Tool | For | Against |
| --- | --- | --- |
| cocogitto | Written in Rust, matches our stack, no Node needed | Verify its GitHub Action works on our setup |
| commitlint | Widely used, many examples | Needs Node in CI |

**Recommendation:** cocogitto. Confirm with a test pull request containing a bad message before relying on it.
