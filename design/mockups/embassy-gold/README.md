# Embassy Gold mockups

One of the three design directions for Selah (iPhone and Android). These are mockups, not app code.

- Live canvas (access is limited to people it is shared with): https://claude.ai/artifact/TXZTgvw37doYxYE1erqBdw
- `project/`: the canvas files. `canvas.json` is the layout; each `.dc.html` file is one board. `Prototype.dc.html` and `AndroidPrototype.dc.html` hold the screens.
- `generators/`: the scripts that write `project/`.

The `.dc.html` files need the claude.ai Design canvas to render. They do not open as normal pages in a browser.

## Rebuild

Run from `design/mockups/embassy-gold/generators`, in this order:

```
for f in proto.py boards.py extra.py tokens.py android.py aboards.py; do python3 $f; done
node test.js && node testa.js
```

Edit the generators, not `project/`, or the next rebuild overwrites your change.

## Notes

- The devotional for 18 December is real. Earlier titles are placeholders. The key verse is KJV.
- The "Selah" wordmark is a text placeholder until there is a church logo.
