# 0006. Beta on 2027-01-08, server first

Date: 2026-12-22. Status: ACCEPTED.

**Decision:** the private beta moves from 2026-12-28 to 2027-01-08, and the server and database are built before it.

**Why:** the 2026-12-21 Apple submit-by date passed and the API, database and import tool are not started. Building them first means testers try the real design, and new devotionals arrive without a new app build.

**Alternative considered:** store the devotionals inside the apps and keep 2026-12-28. Rejected: it needs a new build for new text, and the server still has to be built afterwards.

**Revisit if:** the API is not live by 2026-12-31.
