---
name: frontend
description: >-
  How browser interfaces are designed, built and checked. Extends
  implement.
license: MIT
metadata:
  extends: implement
---

# Frontend

- **Screenshots** on the ticket when the first version renders and at the
  end; a changed view shows before and after.
- **Structure follows the model.** Each pane maps to one concept and
  reads that concept's one owner of state.
- **Quiet UI.** At rest each object is one line: name, status, one key
  value. Few colours, dense but calm (Linear, Vercel, Raycast).
  Everything else opens in place through one expand mechanism across the
  product. Errors, blocking warnings and units stay visible.
- **One visual language** across a product's apps; a difference is a
  defect unless a ruling names it.
- **Components and tokens.** shadcn/ui first; an own component only where
  it has none, once, in the shared shell. One token file; app stylesheets
  hold layout only; one colour per meaning.
- **Times.** Store UTC; show the configured zone through one shared
  formatter.
- **Load on demand.** Lists page by 50 through a server cursor; search
  and sort on the server; a long job shows progress and Cancel.
- **Check.** Walk every affected journey in the real browser, and every
  changed view against the product's recorded UI decisions and the
  person's comments. Fix a broken rule in the shared component.
