# Proposal

## Why

The apps need a server so testers get devotionals without a new build. The Pastor's devotionals now come as Google Docs instead of WhatsApp messages, and the first showing uses a sandbox app because the store accounts do not exist yet.

## What Changes

- New API with one route that returns past and upcoming devotionals.
- New tables in Postgres and an import tool that loads our `.md` files.
- Some devotionals have no date yet. The database allows an empty date, and the server never sends those.
- Devotional files may come from Google Docs or Word. The key verse keeps the Pastor's translation.
- The release plan adds the sandbox app. TestFlight and Play testing wait for the church's accounts.

## Capabilities

### New Capabilities
- `devotional-api`: what the server returns and how phones ask for changes.

### Modified Capabilities
- `devotional-content`: the original text can be a Google Doc export; import rules.
- `release-plan`: sandbox app before the beta, and how builds reach testers.

## Impact

- New crates `domain`, `import` and `api`, and AWS and Neon setup. The phone core reads the API, so changing the response later needs both developers.
