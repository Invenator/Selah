# Spec Delta

## Purpose

Gives the team one command that checks a change before it becomes a pull request, so the project's rules are checked by a script and not remembered by people.

## ADDED Requirements

### Requirement: One command runs the full pre-pull-request check
The project SHALL provide a Claude Code skill named `/repo-verify-change` that runs every check below and reports the result of each.

#### Scenario: Running the check
- **WHEN** a developer runs `/repo-verify-change` on a branch
- **THEN** every check runs and each one is reported as passed, failed or skipped

### Requirement: The two verify skills have separate jobs
The project SHALL keep OpenSpec's `/openspec-verify-change` (does the code match one change's specs, tasks and design) separate from `/repo-verify-change` (is the branch safe to open as a pull request), and the README SHALL say which to run when.

#### Scenario: Before opening a pull request
- **WHEN** a developer finishes a branch
- **THEN** the README and `CLAUDE.md` tell them to run `/repo-verify-change`

#### Scenario: Before archiving a change
- **WHEN** a developer is about to archive a change
- **THEN** the README tells them to also run `/openspec-verify-change`

### Requirement: Code checks
The check SHALL run the Rust format, lint and test commands listed in `CLAUDE.md`, and report a failure for any that fails.

#### Scenario: A lint warning
- **WHEN** `cargo clippy --all-targets -- -D warnings` reports a warning
- **THEN** the code check is reported as failed and shows the first warning

### Requirement: Hard rules are checked
The check SHALL fail if a changed file appears to contain a secret, key, token or connection string, or if `CLAUDE.local.md` or any `.env*` file is tracked by Git.

#### Scenario: A token in a changed file
- **WHEN** a changed file contains a value that looks like an API token
- **THEN** the secrets check is reported as failed and names the file, without printing the value

### Requirement: Branch and commit conventions are checked
The check SHALL fail if the branch name is not `<name>/<type>/<short-topic>` (for branches created after the naming rule), if a commit subject is not `type(scope): summary` with an allowed type and scope, or if a commit message carries a `Co-Authored-By` or other attribution line.

#### Scenario: A bad commit subject
- **WHEN** a commit on the branch has the subject "update stuff"
- **THEN** the conventions check is reported as failed and names the commit

#### Scenario: An older branch
- **WHEN** the branch was created before the naming rule, such as `feat/core-bridge`
- **THEN** the branch name is not reported as a failure

### Requirement: OpenSpec state is checked
The check SHALL run `openspec validate --strict` and report any active change whose tasks are not all ticked as a warning, not a failure.

#### Scenario: Invalid change
- **WHEN** an active change fails strict validation
- **THEN** the OpenSpec check is reported as failed and shows the validator's message

### Requirement: Core contract changes are flagged
The check SHALL report when a public function marked for export to Swift and Kotlin was added, changed or removed, and say the other person's review is required.

#### Scenario: A changed core function
- **WHEN** the branch changes the signature of a `#[uniffi::export]` function
- **THEN** the report says the change needs the other person's review

### Requirement: Missing tools are never reported as passed
When a tool a check needs is not installed, such as Xcode or the Android SDK, the check MUST be reported as skipped with the reason, and MUST NOT be reported as passed.

#### Scenario: No Android toolchain
- **WHEN** the check runs on a Mac with no Android SDK
- **THEN** the Android build is reported as skipped, not passed

### Requirement: The check only reports
The check MUST NOT edit files, commit, push or fix problems. It SHALL end with the first thing to fix.

#### Scenario: Failures found
- **WHEN** two checks fail
- **THEN** no file changes and the report names the first fix to make
