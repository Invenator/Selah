# Design

## Context

Beta scope (`docs/ARCHITECTURE.md`): today's devotional, past devotionals, offline reading, alerts, share, text size, dark mode. Out: accounts, payments, community, audio, Bible version choice, full Bible reader. Today's devotional must show within 1 second of a cold start and read fully offline after the first sync. Screens never call the network or the database; they ask the core. A devotional has the fields in `devotional-content`.

## Goals / Non-Goals

**Goals:**
- One shared list of flows and screens for both apps and the mockups.
- Say what must be the same on both platforms and what may follow each platform.

**Non-Goals:**
- No colours, fonts or spacing (the design sheet after design lock covers those).
- No pixel layouts. Mockups show those.

## Decisions

- **Six flows:** first open, read today, browse the past, reading comfort, share, alerts.
- **Same content and order on both platforms.** Only the chrome (navigation, bars, system controls, permission prompts, share sheet) follows each platform.
- **The Reader is the Today screen for any date.** One layout, so one design.
- **Round 1 mockups:** today, past list, reader with text size, settings, share, plus a flow map. Welcome and the states (empty, offline, error, reminder permission) come in round 2.
- **Key verse is shown in the translation the Pastor quotes,** with its label.
- **Design sheet:** Morning Light, in `design/themes/morning-light.md`. Its "Today's path" and "Day complete" screens come after the beta.

## Risks / Trade-offs

- [This list is a first proposal, written before the pastor has seen any mockup] → Expect changes after the portfolio review, made through a new OpenSpec change.
- [Two platforms drift apart] → The spec fixes the shared parts, and the mockups show both platforms side by side.
