---
name: adr
description: >-
  Decision-record seam for implement, audit and distill: which decisions
  about Source become ADRs, where and in what form.
license: MIT
metadata:
  extends: implement audit distill
---

# Decision records

A decision about Source that is hard to reverse, surprising without
context and a real trade-off is an ADR: `docs/adr/NNNN-slug.md` in the
repository that owns the interface, a title and one to three sentences
(the context, the decision, why); a further section only when it carries
something. A changed decision is a new ADR, and the old one points to it.
Any other reason lives in the part's own docs. A ticket that records a
decision in Source names which of the two it lands in.
