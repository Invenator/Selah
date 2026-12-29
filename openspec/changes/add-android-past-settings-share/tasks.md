# Tasks

## 1. Past and Reader (first pull request)

- [x] 1.1 Add the bottom bar with Today and Past. Verify each tab keeps its scroll place, and back from Past shows Today.
- [x] 1.2 Move the devotional's sections into one shared function. Verify Today looks the same as before in light and dark.
- [x] 1.3 Load the opened days and group them by month. Verify with unit tests for order, months, the new year and the saved count.
- [x] 1.4 Build the Past list with loading, empty and error states. Verify against the mockup in light, dark and 200% font.
- [x] 1.5 Build the Reader with a back button and the back gesture. Verify back returns to the same place in the list.
- [x] 1.6 Add the calendar sheet and the week strip. Verify with unit tests that future days and days with no devotional cannot be picked, and that saved upcoming days look like any other future day.
- [x] 1.7 Connect "Read past devotionals" on the Error screen. Verify it opens Past.
- [x] 1.8 Test on a phone in airplane mode, then run /repo-verify-change.

## 2. Settings (second pull request)

- [x] 2.1 Share one settings holder across the app. Verify with a unit test that changing one value keeps the others.
- [x] 2.2 Build the text and appearance sheet, opened from Today and the Reader. Verify the page behind changes at once and the choice survives a restart.
- [x] 2.3 Add the Settings tab with text size, appearance and About. Verify against the mockup in light, dark and 200% font.
- [x] 2.4 Test on a phone, then run /repo-verify-change.

## 3. Share (third pull request)

- [x] 3.1 Draw the share picture. Verify every key verse in the backup set fits, and dark mode and 200% font give the same picture.
- [x] 3.2 Build the preview sheet, opened from Today and the Reader. Verify against the mockup in light and dark.
- [x] 3.3 Open Android's share sheet with the picture and the core's text. Verify on a phone that a messaging app and an email app receive it.
- [x] 3.4 Run /repo-verify-change.
