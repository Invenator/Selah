# Morning Light mockups (theme 3)

Clickable iPhone and Android mockups for the "Morning Light" direction. These are design references, not app code, and no theme has been chosen yet.

The live, clickable canvas is on claude.ai and private to the team.

## What is here

| Folder | Contents |
| --- | --- |
| `project/` | The design canvas files. `canvas.json` lays them out. iPhone boards have no prefix; Android boards start with `Android`. |
| `generators/` | Python scripts that build the boards and the Android prototype. |

The `.dc.html` files only render inside a claude.ai design canvas, which supplies `support.js`. Opening one directly in a browser shows nothing useful.

## Rebuilding

`project/Prototype.dc.html` (the iPhone prototype) is edited by hand. Everything else comes from the scripts. From `generators/`, run in this order:

```
python3 gen.py
python3 gen2.py
python3 gen3.py
python3 android_proto.py
python3 android_boards.py
```

`cr.py` is a small contrast-ratio helper used to check the colours.

## Before building from this theme

"Today's path" and "Day complete" are not in the `ui-flows` spec. Choosing this theme means adding them there first.

Devotional titles for December 1 to 17 are placeholders.
