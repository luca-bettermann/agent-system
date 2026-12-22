---
name: obsidian
description: >-
  Knowledge seam for a vault of knowledge modules: the root module, the
  modules it mounts, the entry point and whose rules hold where.
license: MIT
---

# Knowledge modules

Knowledge is a set of modules: Git repositories of Markdown pages, each
with its own rules in its `AGENTS.md`. The vault the Knowledge line names
is the root module; it mounts the others as folders listed in its
`modules.repos`. Format, mounting and promotion:
`knowledge-modules/index.md`.

Before reading or writing in a module, read its `AGENTS.md`; it wins over
this seam. Write into a module only through the flow it names.

## Name: entry point

The root's `index.md`, then `<module>/index.md` of each mounted module.
