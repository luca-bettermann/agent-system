---
name: linear
description: >-
  Tasks seam for Linear: what one issue is, how the ticket states and
  operations map onto it, and how what an agent creates stays tied to its
  issue.
license: MIT
---

# Linear

A ticket is a Linear issue, a log entry a comment on it, through the
Linear MCP server.

## Name: what one outcome is here
One issue is the largest result one agent session can finish and a person
can accept on its own; when in doubt, one issue rather than two, never
sub-issues. A project groups issues over weeks or more; its description
holds its goal and criteria with checks, approved like an issue's.
`verify` judges the project's requests into main against that goal and
those criteria, with its issues' verdicts as evidence. Project states:
Backlog, Planned (authorized by the person), In Progress (from its first
issue), Completed (its request into main accepted in every repository),
Canceled (with the reason, its open issues closed or moved).

## State: backlog
Backlog.
## State: to scope
The custom state "To scope" (category Backlog).
## State: ready
Todo.
## State: in progress
In Progress; no In Review state.
## State: closed
Done; Canceled, with its reason; Duplicate, linked to the original.
## State: retired
Archived, keeping its closed state. An issue Linear archives on its own
counts as retired; `triage` removes what it still holds.

## Operation: create
Search open and canceled issues first, archived included: a finding with
the outcome of a Backlog or To scope issue becomes a line there. At the
workspace issue limit, run `triage` to consolidate first. Blockers are
blocked-by relations.
## Operation: edit
The description holds the outcome and, under
`## Criteria (approved <date, time>)`, a checklist, each with its check.
That stamp is the version a verdict names; it changes when the person
approves changed criteria or checks, and stays when one is ticked. Add or
remove single labels; never replace the set.
## Operation: set state
The assignee stays the accountable person.
## Operation: set order
Priority, then blockers.
## Operation: log entry
A comment starting with its kind in bold (`**Outcome**`, `**Verdict**`,
`**Reason**`).
## Operation: tick a criterion
`- [x]`, with a link to the result.
## Operation: close
Log the outcome or the reason, set the state, then remove what the issue
created (Created resources). A project closes the same way, by the agent
that sees its last request accepted or is told to cancel it, else by the
next `triage`.
## Operation: retire
GraphQL `issueArchive`, with the API key from the environment.

## Created resources
Every branch, worktree, folder, process, page, instance or upload names
its issue, or its project where several issues share it.

- While that issue or project is open, only its agents touch it. Stop only
  processes you started, by PID.
- It goes when its issue closes (Done, Canceled or Duplicate), a shared
  one when the project closes: removed by whoever closes, one by one by
  exact name. A process ends sooner, with the step or wait it serves.
- What `distill` still needs is named in the closing comment and goes
  when the issue is retired.
- `triage` starts from the resources that exist: those of a closed or
  archived issue are removed, unless its closing comment keeps them; those
  that name none are reported.
