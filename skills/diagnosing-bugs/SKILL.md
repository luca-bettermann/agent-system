---
name: diagnosing-bugs
description: >-
  Diagnose a bug or performance regression and decide whether to fix it at
  its source. Use when the user says "diagnose" or "debug this", or
  reports something broken, throwing, failing or slow.
license: MIT
---

# Diagnosing bugs

1. Reproduce it: one command that fails on the reported symptom. If none
   can be built, say what you tried and ask for what would reproduce it.
2. Find the cause.
3. Ask whether the cause will keep producing bugs, and whether it is
   something fundamental the system lacks: a concept it never represents
   properly, so the code around it compensates (missing, approximated
   where it is used, or held in several places that disagree). Name that
   concept. Weigh fixing it at the source by least debt: the bugs it
   removes and prevents against what the change costs; past bugs from the
   same cause are evidence, not the measure. Recommend to the person: fix
   here, or a ticket for the source.
4. Fix through `implement`, with the reproduction as its first failing
   check, or log the reproduction, the cause and the recommendation on a
   backlog ticket.
