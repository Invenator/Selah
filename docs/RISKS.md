# Risk log

One list of open risks for Selah. Impact and likelihood are High, Medium or Low, and are estimates.

## How to use it

- A pull request that creates, changes or closes a risk updates this file.
- A risk that needs work gets a GitHub issue, linked in the last column.
- Review the list together once a week. Next review: 2026-12-22.
- Never delete a row. Set its status to Closed.
- The repo is public: no secrets or private details here.

## Risks

| ID | Risk | Impact | Likelihood | Owner | What we do | Status | Issue |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | Rust-to-phone build setup eats days | High | Medium | Greatness | Do it first, before any features | Open | |
| R2 | WhatsApp formatting breaks the import tool | Medium | Medium | David | Test on at least three devotionals | Open | |
| R3 | Rust is new to us | Medium | High | Both | Small pull requests; Claude explains each one before merge | Open | |
| R4 | Apple review slows over the holidays | High | Medium | Greatness | Submit by 2026-12-21 | Open | |
| R5 | A secret ends up in the public repo | High | Low | Both | Secrets only in Actions secrets and environment variables; review every PR for keys | Open | |
| R6 | Devotional text has no license | Medium | High | Greatness | Log it; settle with the pastor after the beta | Open | |
| R7 | The read-only Neon MCP can still read production data | High | Medium | David | Keep real data out of the connected project, or restrict which branch Claude can reach | Open | |
| R8 | `npx` runs the newest MCP packages, so a bad release reaches our machines | Medium | Low | Both | Pin package versions | Open | |
| R9 | The push-blocking hook only guards against mistakes, and `main` has no GitHub protection | Medium | Medium | Greatness | Protect `main` on GitHub: require a pull request, block force pushes and deletion | Open | |
| R10 | No Rust code or CI yet, with the beta due 2026-12-28 | High | High | Both | Push the first working Rust function and CI checks | Open | |
