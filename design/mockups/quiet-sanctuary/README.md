# Quiet Sanctuary (theme 2 of 3)

Mockups for the Pastor: a quiet, serif reading theme, for iPhone and Android. These are design files, not app code.

## What is here

- `project/`: the design canvas as saved, one `.dc.html` file per board plus `canvas.json` (board layout). `Main.dc.html` and `Android-Main.dc.html` are the covers. `Prototype.dc.html` and `AndroidPrototype.dc.html` are the clickable prototypes.
- `generators/`: the Python and JavaScript that generate every file in `project/`.

## Viewing

The `.dc.html` files run inside the claude.ai Design canvas, which supplies `support.js`. That runtime is not ours, so it is not copied here, and the files do not render in a plain browser.

## Rebuilding

```
./generators/build.sh            # writes into project/
./generators/build.sh /tmp/out   # or somewhere else
```

Needs only Python 3.

## Notes

- The 18 December devotional is real (`content/devotionals/`). Titles for earlier days are placeholders.
- "Selah" is a text wordmark until the church logo arrives. No church logo or other app's artwork is in this folder.
- Android icons in `generators/icons/` are Material Symbols, licensed under Apache 2.0 (`generators/icons/LICENSE`).
