---
name: obsidian
description: >-
  Knowledge seam for an Obsidian vault of Markdown pages: the index entry
  point and how pages and references are kept.
license: MIT
---

# Markdown knowledge base

A folder's own schema (its `AGENTS.md`, `CLAUDE.md` or `CONTRIBUTING.md`)
wins over this seam.

## Name: entry point

The index page the Knowledge line names. Each folder's `index.md` lists
its pages with their descriptions; where the folder has an index
generator, run it after a change.

## Pages

- Frontmatter holds only `description`: what the page answers.
- Wikilinks; a topic is a page, never a tag.
- A reference kept as received is one file in the references folder;
  figures sit in the attachments folder.
