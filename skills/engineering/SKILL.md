---
name: engineering
description: >-
  How code, tests, CI and configuration are built: weighing debt, parts as
  vertical slices, tests, settings, console and logs, messages, boundaries
  and effects in the world. Extends implement.
license: MIT
metadata:
  extends: implement
---

# Engineering

- **Weighing debt.** Where options differ, weigh in the order safety,
  fundamental soundness, speed, amount of code, dependencies, security.
- **Parts** are vertical slices (tracer bullets), each checkable on its
  own, the unit a subagent takes. A change that breaks every caller at
  once goes expand, migrate, contract, inside its issue.
- **Tests.** Red before green, one behaviour per cycle, through the public
  interface; the expected value from an independent source (a literal, a
  worked example, the spec). Mock only at system boundaries; each boundary
  has one shared test harness, and a side that can't run in a test is a
  minimal fake of its published contract. Use the smallest real input
  that shows the failure; a slow job gets smaller inputs, never a longer
  timeout.
- **Derived values** are stored only when deriving is costly and inputs
  rarely change, keyed by the version or hash of those inputs.
- **Dependencies** between repositories: published versions, a compatible
  range plus an exact lock.
- **Settings** are read once, in one typed module per component holding
  every default; values from the environment and an optional `.env`,
  listed in a committed `.env.example`. Code never writes settings.
- **Console and logs.** The console is for people: one line per action,
  replaced by its outcome (`✓`, `✗`, `!`), progress for any wait over a
  second, width independent of the data. Detail goes to a log file in the
  component's data folder, rotated at 5 MB, three kept (Python: `rich`,
  `logging`).
- **Messages** name things as the person knows them (a part, a device, a
  time, a count) and say what to do; ids only in details or the log.
- **Module READMEs**: the concept, how its files work together, what is
  out of scope, what it depends on.
- **A browser interface**: read `frontend` first.
- **Boundaries** land with the check that fails when they are broken.
- **Warnings.** A proof run ends without warnings, or the ticket says why
  one stays.
- **Effects in the world** (devices, money, messages sent). A gate that
  refuses or stops exists only by a person's cited ruling or for physical
  safety at the device's owner; missing or stale input is reported and
  stops nothing. A cancellation authorizes no replay; a retry only
  re-establishes a lost connection.
