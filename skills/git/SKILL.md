---
name: git
description: >-
  Source seam for Git with a hosted pull or merge request: how a change
  request is opened, versioned, given a verdict and accepted, and the Git
  rules every write follows.
license: MIT
---

# Git

A change request is a branch and its pull or merge request.

## Rules
- Fetch before reading. Stage explicit paths; never `git add -A` in a
  shared tree.
- Commits start with the ticket's identifier (`<ID>: <summary>`) and are
  pushed.
- Never force-push, rewrite published history or discard another
  writer's edits; a conflicting rebase stops and is reported.
- A shared clone is fetch-only; work happens in the ticket's worktree.

## Operation: open
A worktree on the tracker's branch name for the ticket, from
`project/<slug>` when the issue belongs to a project, otherwise from main;
log the branch on the ticket. The first push opens a draft request
`<ID>: <outcome>`. Its body, kept true for the latest version: the one
view that shows the change best (pseudocode, a tree, a diagram), each
agreed check with its result, and what merging could break and whether it
can be undone.

## Operation: add a version
A pushed commit; its SHA names the version. A pipeline job counts only
when it is one of the ticket's checks; the others are reported and gate
nothing.

## Operation: post a verdict
A comment naming the SHA, the verdict and each criterion with its check
and result; findings on lines as review threads. A ready verdict marks
the request ready for review.

## Operation: accept
Into a project branch the agent merges, once the latest verdict is ready
and names the head SHA. Into main the person merges. A project's branch
`project/<slug>` starts from main in each repository it touches, with a
draft request `<project>: <goal>` into main from the start, verified
against the project's goal with its issues' verdicts as evidence. After the merge, delete the
branch and the worktree.
