---
name: prototype
description: >-
  Build a throwaway prototype that answers one design question. Use when
  the user wants to check whether a state model or logic feels right, or
  to explore what a UI should look like.
license: MIT
---

# Prototype

Throwaway code that answers one question, stated at its top.

- A logic or state question: one self-contained HTML file a non-developer
  drives by buttons, the logic a pure module the page calls, the full
  state shown after every action.
- A look question: about three structurally different variants on the
  real route, over the same data, behind `?variant=`.

It lives beside the code it is for and is never offered for acceptance.
Done when the question and its answer are in the log of the ticket it
serves. The decision enters Source rebuilt in that ticket's change request;
the prototype is removed when the ticket closes. Exploring without a ticket
creates none: the answer stays in the conversation, and the prototype and
any page go when it ends.
