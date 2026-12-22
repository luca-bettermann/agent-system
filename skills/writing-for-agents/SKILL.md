---
name: writing-for-agents
description: >-
  Writing what agents read. Use when creating or editing a skill, a seam
  or always-loaded instructions; extends retro.
license: MIT
metadata:
  extends: retro
---

# Writing for agents

- Every always-loaded word (instructions, bucket seams, each description)
  costs on every turn. Inline what every run needs; put the rest in a
  file behind one line that names when to read it.
- A description decides whether a skill loads: lead with the trigger, one
  per case.
- Test each sentence against what the model does anyway. One that changes
  nothing is deleted whole; one too weak gets a stronger word.
- Write down only what looking at the environment can't find: the
  convention, the reason, the gotcha.
- Every step ends on a checkable, exhaustive criterion ("every modified
  module accounted for").
- State the target behaviour; a prohibition stays only where no positive
  form exists.
- Prefer one word the model already knows (*red* test, *tracer bullet*)
  to a sentence.
