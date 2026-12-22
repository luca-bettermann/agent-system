---
name: bug-history
description: >-
  Bug-history seam for audit: group the part's past bugs by cause, name
  the concept the system lacks and weigh each source fix. Extends audit.
license: MIT
metadata:
  extends: audit
---

# Bug history

Read the closed bug tickets and fix commits of the part and group them by
cause. For each cause, ask whether it will keep producing bugs, and whether
it is something fundamental the system lacks: a concept it never
represents properly, so the code around it compensates (missing,
approximated where it is used, or held in several places that disagree).
Name that concept. Weigh fixing it at the source by least debt: the bugs
it removes and prevents against what the change costs.
