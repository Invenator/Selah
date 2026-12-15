# Proposal

## Why

Two people build Selah with Claude Code, but the repo has no shared Claude Code setup. Without it, permissions, guard rails and MCP servers differ per machine, and the repo's hard rules rely on memory.

## What Changes

- Add `.claude/settings.json`: allowed commands, denied commands and hooks.
- Add a hook script under `.claude/hooks/` that blocks pushes to `main`.
- Add `.mcp.json` for the Neon, Xcode, Context7 and mobile MCP servers, with secrets as `${VAR}` only.
- Document the two environment variables in `README.md` (this branch is stacked on the docs branch from PR #1).

## Capabilities

### New Capabilities

- `claude-code-config`: the shared Claude Code guard rails and MCP connections for this repo.

### Modified Capabilities

None.

## Impact

Developer tooling only; no app code. Delivered in its own pull request, separate from PR #1.
