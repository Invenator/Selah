# devotional-api Specification

## Purpose

Defines what the server returns, so the phone core and the server can be built separately.

## ADDED Requirements

### Requirement: List devotionals
`GET /v1/devotionals` SHALL return every past and upcoming devotional that has a date, as JSON, sorted by date, with `date`, `title`, `series`, `author`, `key_verse` (`reference`, `translation`, `text`), `body` (Markdown), `blessing`, `prayer_points`, `readings` (`book`, `chapter`) and `updated_at`. The response SHALL also hold `server_time`.

#### Scenario: First sync
- **WHEN** a phone calls the route with no parameters
- **THEN** it gets every dated devotional and the server's time

#### Scenario: An undated devotional
- **WHEN** the database holds a devotional with no date
- **THEN** the route never returns it, with or without `updated_since`

### Requirement: Only what changed
With `updated_since`, the route SHALL return only devotionals changed at or after that time. An invalid time SHALL get a 400 response.

#### Scenario: Nothing changed
- **WHEN** a phone sends the last `server_time` and nothing has changed
- **THEN** `devotionals` is an empty list

#### Scenario: A corrected devotional
- **WHEN** a stored devotional is corrected
- **THEN** the next call with the last `server_time` returns it

### Requirement: Safe errors
Errors MUST NOT show connection details or database messages to the caller.

#### Scenario: Database unreachable
- **WHEN** the database cannot be reached
- **THEN** the caller gets a 5xx response with a short, general message
