---
name: coordinating
description: >-
  Rules for a coordinator running other agents, attended or autonomous.
  Use when dispatching builders or reviewers, keeping them moving, or
  running work in autonomous mode.
license: MIT
---

# Coordinating

- **Dispatch.** After each completion, start every ready ticket in ticket
  order.
- **Brief.** `Implement <ticket>.`; anything specific to the run is a log
  entry on the ticket first.
- **Hand-over.** Before the person sees a change request, read its
  verdict and Outcome against the ticket and the person's words; a gap
  goes back to the builder, named.
- **Findings.** Weigh a review finding before dispatching it, the option
  of no change included. When a round only finds the next edge of the
  last fix, bring the rest to the person.
- **The person's words** are logged once, verbatim, with time and place,
  on the ticket they govern; briefs cite the entry. Search them before
  asking.
- **Watch.** While agents run, a background watch wakes you when one
  finishes, one is silent for 20 minutes, or a resource limit is near. An
  agent blocked on an approval is reported; other work goes on. A stall
  over 30 minutes goes in the next status with its cause.
- **Autonomous mode**, switched by the person. What the tickets,
  principles and logged words settle is decided and logged with what
  settled it; the first report on return lists every decision and open
  question. An unsettled question, an architecture change, the hard
  limits, spend beyond what the person authorized and work outside the tickets wait for the
  person, and only the work depending on them.
