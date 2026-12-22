---
name: deep-modules
description: >-
  How to review code structure by module depth: hotspots, the deletion
  test, one adapter or two, and designing a deepening twice. Extends
  audit.
license: MIT
metadata:
  extends: audit
---

# Deep modules

Judge structure by depth (Parnas's information hiding, Ousterhout's deep
modules): much behaviour behind a small interface, tested through it. The
interface is everything a caller must know, ordering and error modes
included. Start at the hotspots: files that change often, from
`git log --since='6 months ago' --format= --name-only | sort | uniq -c | sort -rn`.

- **Deletion test.** Delete the module in thought: if its complexity
  vanishes it was a pass-through; if it reappears in its callers it earns
  its keep.
- **One adapter** behind a port is indirection; two make it real.
- **Restructure by numbers.** Measure the import graph before and after
  (cycles between modules, widest interface, edges crossing modules) with
  grimp (Python) or dependency-cruiser (TypeScript), and land the agreed
  target as their contracts (import-linter, dependency-cruiser rules).
- **Design it twice.** A picked candidate's ticket designs the interface
  twice, radically differently, and compares the two.
