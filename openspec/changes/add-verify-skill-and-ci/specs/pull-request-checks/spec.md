# Spec Delta

## Purpose

Makes the project's core checks run automatically on every pull request, so a change that breaks them cannot be merged by accident.

## ADDED Requirements

### Requirement: Checks run on every pull request
GitHub SHALL run the format, lint, test and OpenSpec validation checks on every pull request targeting `main`.

#### Scenario: Opening a pull request
- **WHEN** a pull request is opened or updated
- **THEN** the checks run and their result shows on the pull request

### Requirement: A failing check is visible
A pull request that breaks a check MUST show a failed status naming the check that failed.

#### Scenario: Unformatted code
- **WHEN** a pull request contains Rust code that `cargo fmt --all --check` rejects
- **THEN** the format check shows as failed

### Requirement: Checks need no secrets
The workflow MUST NOT need or use any repository secret, and MUST NOT print one.

#### Scenario: Pull request from a fork
- **WHEN** a pull request comes from a fork, where secrets are unavailable
- **THEN** the checks still run

### Requirement: Failing checks block the merge
The `main` branch SHALL require the checks to pass and a pull request before merging, and SHALL block force pushes and deletion.

#### Scenario: Merging a failing pull request
- **WHEN** a pull request has a failed check
- **THEN** GitHub does not allow it to be merged

#### Scenario: Direct push
- **WHEN** someone tries to push straight to `main`
- **THEN** GitHub rejects the push
