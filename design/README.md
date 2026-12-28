# design/

Design notes for Selah. This is **not** the app's UI code. App screens live in `apps/ios` and `apps/android`.

## What goes where

| Where | What |
| --- | --- |
| `design/brand/brand-notes.md` (this repo) | Church colours, fonts, tone and where we found them. Facts from the church's public site. |
| `design/themes/` (this repo) | Colours, type and spacing for each theme. The Pastor picked **Morning Light** (`docs/decisions/0005-theme-morning-light.md`). |
| `design/themes/morning-light.md` (this repo) | The design sheet: colours, type, spacing. Both apps build from it. |
| `design/mockups/` (this repo) | Mockups of each proposed theme, iPhone and Android, with the source that builds them. |
| `Selah--design-private` (separate private repo) | Raw inspiration: screenshots of other apps, church site captures, church logo files. |

## Why the raw files are in a private repo

This repo is public. Screenshots of other apps and the church's logo are other people's work. Publishing copies is a copyright risk, so they stay private.

Rule for everyone, including agents: take the idea, not the artwork. Never reuse another app's icons, images or wording in Selah.

## Using the private repo

Clone it next to this repo (not inside it):

```
git clone git@github.com:Invenator/Selah--design-private.git
```

Its README has the filing rules for new screenshots. Mockups are generated from both repos.
