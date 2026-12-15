# claude-code-config Specification

## Purpose

Gives every developer the same Claude Code permissions, guard rails and MCP connections, without putting any secret in the public repo.

## Requirements

### Requirement: Routine commands run without prompting
The shared settings SHALL allow the project's format, lint, test, OpenSpec and read-only Git commands.

#### Scenario: Running tests
- **WHEN** Claude Code runs `cargo test --workspace`
- **THEN** no permission prompt appears

### Requirement: Pushing to main is blocked
The settings SHALL block Claude Code from pushing to `main` or force-pushing.

#### Scenario: Direct push
- **WHEN** Claude Code attempts `git push origin main`, or `git push` while on `main`
- **THEN** the command is refused with a reason

### Requirement: Secret files are not read
The settings SHALL deny Claude Code's file reads of `.env*` files.

#### Scenario: Reading an env file
- **WHEN** Claude Code tries to read `.env`
- **THEN** the read is denied

### Requirement: Edited Rust files are formatted
Rust files that Claude Code edits SHALL be formatted automatically.

#### Scenario: Editing Rust
- **WHEN** Claude Code edits a `.rs` file
- **THEN** the file is formatted

### Requirement: MCP configuration holds no secrets
`.mcp.json` SHALL reference credentials and project identifiers only as environment variables.

#### Scenario: Committed file
- **WHEN** `.mcp.json` is inspected
- **THEN** it contains `${VAR}` references and no literal key or project ID

### Requirement: Database access is read-only
The Neon MCP connection SHALL be read-only and limited to one project.

#### Scenario: Attempted write
- **WHEN** Claude Code tries to modify data through the Neon MCP
- **THEN** the write is not possible

### Requirement: Shared MCP servers
`.mcp.json` SHALL offer the Neon, Xcode, Context7 and mobile MCP servers.

#### Scenario: Opening the repo
- **WHEN** a developer starts Claude Code in the repo and approves the project servers
- **THEN** all four servers are listed
