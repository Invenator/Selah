# 0019. How devotionals are imported, and how we connect to Neon

Date: 2026-12-29. Status: PROPOSED, accepted when its pull request is merged. Plan: `openspec/changes/add-devotional-server/` (group 2). How to use it: [crates/import/README.md](../../crates/import/README.md).

| Decision | Why | Turned down | Who decided |
| --- | --- | --- | --- |
| When an undated devotional gets a date, find its row by title | Its file name changes, so the name alone would store it twice | Matching by file name only | Not recorded (in the brief David gave Claude) |
| Stop if several rows match | A wrong guess would put a date on the wrong devotional | Picking one | Not recorded (same brief) |
| Ignore capitals and extra spaces in titles | Dated files write titles in capitals | An exact match | Claude, approved by David |
| Stop if a dated and an undated file share a title | The undated one was probably left behind and would be stored twice | Loading both | David, on Claude's advice |
| List rows whose file is gone, and never delete them | A missing file can be a mistake | Deleting them; saying nothing | Claude, approved by David |
| Any database on another computer must use encryption with a checked certificate, whatever the address says | The library's default quietly goes without | Trusting `sslmode` in the address | Claude, approved by David |
| `migrate` also asks before a remote database, and `--yes` skips it | It changes tables, and an automatic deploy can't answer | Asking only in the import tool | David, on Claude's advice |
| `rustls` for encryption, with its built-in list of certificate authorities | Works the same on a laptop and on Lambda. The phone core already uses it | The system's own encryption library | Claude |

**Good to know:** two devotionals may share a title. That only matters while one of them has no date.
