## 1. Shared core

- [x] 1.1 Store devotionals and settings, with the backup set
- [x] 1.2 Return devotionals by the user's local date and hide later ones
- [x] 1.3 Work out alert times and accept each Android alert once
- [x] 1.4 Sync from the API

## 2. Builds

- [x] 2.1 Build both apps on GitHub for pull requests that touch them
- [x] 2.2 Use `org.godsembassy.selah.dev` for sandbox builds

## 3. Android

- [x] 3.1 Today, Past, Reader and Settings in Morning Light
- [x] 3.2 Daily alert through Firebase and the personal reminder
- [x] 3.3 Try it on a real phone

## 4. iPhone

- [x] 4.1 Today in Morning Light
- [x] 4.2 Past, Reader, week strip, calendar and bottom bar, as `ui-flows` describes. Verify with unit tests that future days and days with no devotional cannot be picked, and look the same
- [x] 4.3 Settings, and the text and appearance sheet. Verify the page behind changes at once and the choice survives a restart
- [x] 4.4 Share: preview, picture and text. Verify every key verse in the backup set fits, and dark mode and large text give the same picture
- [x] 4.5 Daily alert and personal reminder set by the phone
- [x] 4.6 Try it on a real phone

## 5. Verify

- [ ] 5.1 Fill the backup set from the Pastor's documents
- [ ] 5.2 Run /repo-verify-change
