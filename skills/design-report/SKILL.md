---
name: design-report
description: >-
  Design report seam for scope and distill: a visual page for a person's
  sign-off while scoping, then its move into Linear and Knowledge.
license: MIT
metadata:
  extends: scope distill
---

# Design report

A visual report that lets a person see a proposal and sign it off. While
scoping, ask the person whether the design can be mapped out; for almost
any project or issue it can. Then it is a published page, edited in place.
Once the tickets are cut, its text and SVGs move into a Linear document on
the project or ticket, and the page is deleted once they show there. When
scoping ends without tickets, the page is deleted once `distill` has taken
what the person wants kept.

In order, briefly: the problem; the design as a diagram with its parts and
owners; each change with where it lands (architecture changes marked); the
alternatives with the reason each lost; the plan and what is unchecked;
the open decisions.

Draw each diagram as an SVG file, written directly: one claim each,
labelled arrows, a caption, readable on light and dark backgrounds. On the
page, embed it inline; in Linear, upload the same file and insert it as an
image. To change a diagram, edit the SVG and replace it.

The ticket keeps the criteria, rulings and long reasoning. Quote each
sign-off in the ticket's log. When the ticket closes, `distill` moves what
lasts, text and SVGs, into the concept's page in Knowledge.
