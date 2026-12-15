# Design

## Context

No `.claude/`, `.mcp.json` or Cargo workspace exists yet. `docs/ARCHITECTURE.md` requires `${VAR}` only and says the Neon MCP never touches production. See proposal.md for motivation.

## Goals / Non-Goals

**Goals:** shared, committed settings that are safe in a public repo.

**Non-Goals:** `/verify` and `/ship-beta` skills (skills get their own PR), commit-message linting, CI, per-user settings.

## Decisions

- **Deny rules plus a PreToolUse hook for pushes.** Deny rules alone miss forms such as `git -C . push` or a bare `git push` on `main`. A short shell script checks both.
- **Format hook runs `rustfmt` on the edited file only.** It works before a Cargo workspace exists and is faster than `cargo fmt --all`.
- **Neon remote server** at `https://mcp.neon.tech/mcp?readonly=true&projectId=${NEON_PROJECT_ID}` with `Authorization: Bearer ${NEON_API_KEY}`. Alternative: read-write, rejected because one mistake could reach production.
- **Xcode server** as `xcrun mcpbridge` (needs Xcode 26.3 or later). On a machine without it, the server fails to start and nothing else is affected.

## Risks / Trade-offs

- Read-only still allows reading production data, and does not select a branch. -> Use a Neon project or key that holds no real data during beta, or revisit.
- Read-only means schema work on a dev branch cannot go through the MCP. -> Use migrations from the command line.
- Guards are not a security boundary. -> PR review and GitHub branch protection on `main` remain the real controls.
- `xcrun mcpbridge` matches Apple's documentation. Each developer must also allow external agents in Xcode > Settings > Intelligence, and full Xcode is not yet installed on this Mac. -> Connect once Xcode is installed.
