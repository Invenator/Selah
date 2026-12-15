# Tasks

## 1. Settings and guard rails

- [x] 1.1 Create branch `chore/claude-code-config` from `main`; verify `git log main..HEAD` is empty
- [x] 1.2 Add `.claude/hooks/guard-push.sh`; verify by piping sample JSON that pushes to `main` and force pushes are blocked and a feature-branch push passes
- [x] 1.3 Add `.claude/settings.json` with allow, deny, guard hook and rustfmt hook; verify it parses as JSON and the rustfmt hook formats a sample `.rs` file

## 2. MCP servers

- [x] 2.1 Add `.mcp.json` with Neon (read-only, project-scoped) and Xcode; verify it parses and contains no literal secrets

## 3. Integration

- [x] 3.1 Run the full check (cargo commands once a workspace exists) and `openspec validate add-claude-code-config`
- [x] 3.2 Commit as `chore(claude): add shared settings and MCP config`, push, open a pull request

## 4. Setup docs

- [x] 4.1 Add Neon setup steps to `README.md`; verify the variable names match `.mcp.json` and no value is included

## 5. More MCP servers

- [x] 5.1 Add the Context7 and mobile servers to `.mcp.json`; verify it parses, keeps Neon and Xcode and holds no literal secrets

## Workflow follow-up

- Merge PR #1 before PR #2.
- Archive the change after review.
