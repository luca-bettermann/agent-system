# agent-system

agent-system adapts [agent-harness](https://github.com/luca-bettermann/agent-harness) to a vault of knowledge modules, Linear and Git: bucket seams for the three tools, workflow seams that say how issues are scoped, built and reviewed, and a few extra skills. Plain Markdown skills in the [Agent Skills](https://agentskills.io) format.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/system-layers-dark.svg">
  <img alt="agent-system builds on agent-harness and defines an agentic ecosystem; the layer above, a lab, workgroup or project, is not defined here." src=".github/system-layers-light.svg">
</picture>

agent-harness is the same for everyone. agent-system changes with the ecosystem. The layer above, `agent-<place>`, is yours: the folder's `AGENTS.md` with its Buckets block, people and hosts, and any seams of your own.

## Install

In the folder your sessions start in, after agent-harness:

```sh
npx skills@1.11.0 add luca-bettermann/agent-system -p -s '*'
```

Mount [knowledge-modules](https://github.com/luca-bettermann/knowledge-modules) in your vault first, as its README says: it defines the module format the `obsidian` seam points to. Then run the harness setup (`.agents/skills/harness/setup.md`) and name the bucket seams in the Buckets block, for example:

```
## Buckets
- Knowledge: the root module `~/notes`, mounting `knowledge-modules` and `group-wiki` (seams: obsidian)
- Tasks: Linear team ENG (seams: linear)
- Source: GitHub `me/...` (seams: git)
```

To upgrade, run `npx skills@1.11.0 update -p --source luca-bettermann/agent-system --discover` in the same folder; your own seams stay.

## The buckets and their tools

<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/ecosystem-dark.svg">
  <img alt="Knowledge in an Obsidian vault, Tasks in Linear and Source in Git on GitHub or GitLab form a triangle around agentic sessions; every session loads AGENTS.md, the principles and the bucket seams, and each skill brings its seams. From the sessions, distill writes Knowledge, scope writes Tasks and implement writes Source; verify loops on implement. Loops: retro on the session, garden on Knowledge, triage on Tasks, audit on Source." src=".github/ecosystem-light.svg">
</picture>

## Projects and issues

<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/projects-dark.svg">
  <img alt="Issues branch from their project branch and merge back into it automatically on a ready verdict; the project branch merges into main when you accept it. A standalone issue branches from main and merges when you accept it." src=".github/projects-light.svg">
</picture>

agent-system adds one level above the harness's ticket:

- An **issue** is the ticket: the largest result one agent session can finish and you can accept on its own, with as many acceptance criteria as it needs. The session plans its parts as vertical slices and may hand them to subagents; an issue is never split into sub-issues.
- A **project** groups issues toward one longstanding goal. Its own goal and criteria live in the Linear project, and it has a branch `project/<slug>` in each repository it touches.

Acceptance follows the target branch, as a rule you set:

- an issue that belongs to a project merges into the project branch **automatically**, once its verdict is ready;
- whatever merges into `main` (a project, or an issue that stands alone) is **accepted by you**, after `verify` checks it; for a project, against its goal and criteria, with its issues' verdicts as evidence. While a result only you can give is pending, the request stays a draft.

Whoever closes an issue or project removes what it created, whatever the result ([`linear`](skills/linear/SKILL.md), Created resources); a project branch goes only after its merge or the project's cancellation.

## Bucket seams

Picked by the Buckets block; each fills its bucket's slots.

| Seam | Bucket | Says |
| --- | --- | --- |
| [`obsidian`](skills/obsidian/SKILL.md) | Knowledge | How a vault mounts knowledge modules, where to enter, and that each module's own rules win. |
| [`linear`](skills/linear/SKILL.md) | Tasks | How issues, projects and their states map onto Linear, who closes them, and when what an agent creates is removed. |
| [`git`](skills/git/SKILL.md) | Source | How a branch and its pull or merge request carry a change request, who merges, what goes when the ticket closes, and the Git rules. |

## Workflow seams

Loaded with the skill they extend.

| Seam | Extends | Says |
| --- | --- | --- |
| [`required-checks`](skills/required-checks/SKILL.md) | `scope` | The checks an issue must carry: kept behaviour, budgets, runtime checks, the agreed mock-up. |
| [`engineering`](skills/engineering/SKILL.md) | `implement` | The order for weighing debt, parts as vertical slices, tests, settings, logs, messages, effects in the world. |
| [`frontend`](skills/frontend/SKILL.md) | `implement` | Rules for browser interfaces: screenshots, quiet UI, components and tokens, times, loading, checks. |
| [`design-report`](skills/design-report/SKILL.md) | `scope` `distill` | The visual page for sign-off while scoping, then its text and SVGs moved into Linear and Knowledge. |
| [`adr`](skills/adr/SKILL.md) | `implement` `audit` `distill` | Which decisions about Source become ADRs, where and in what form. |
| [`deep-modules`](skills/deep-modules/SKILL.md) | `audit` | Module depth: hotspots, the deletion test, structure metrics, design it twice. |
| [`bug-history`](skills/bug-history/SKILL.md) | `audit` | Past bugs grouped by cause, each source fix weighed by least debt. |
| [`writing-for-agents`](skills/writing-for-agents/SKILL.md) | `retro` | How to write skills, seams and always-loaded instructions. |

## Extras

Skills you call by name or that match by their description.

| Skill | Does |
| --- | --- |
| [`writing`](skills/writing/SKILL.md) | Rules for text people read, and for scientific manuscripts. |
| [`research`](skills/research/SKILL.md) | Answer from Knowledge, then primary sources, then `distill`. |
| [`diagnosing-bugs`](skills/diagnosing-bugs/SKILL.md) | Reproduce, find the cause, and decide whether to fix it at its source. |
| [`prototype`](skills/prototype/SKILL.md) | A throwaway prototype that answers one logic or UI question. |
| [`coordinating`](skills/coordinating/SKILL.md) | Rules for a coordinator running other agents. |

## Change a skill

Validate it with `uvx --from skills-ref agentskills validate skills/<name>`. Then copy your installed skills folder (`.agents/skills`) to a temporary folder, put the changed skill in it, and run `load` from there:

```sh
node <tmp>/harness/load.mjs session --instructions <absolute path of your AGENTS.md> --tested < /dev/null
echo '{"hook_event_name":"PostToolUse","tool_name":"Skill","tool_input":{"skill":"implement"}}' | node <tmp>/harness/load.mjs skill --tested
```

A bucket seam shows in the `session` output, a workflow seam in the `skill` output for each skill it extends (name it in place of `implement`). Check that no warning shows and the changed text appears once, then remove the temporary folder.

## Sources

Built on agent-harness and Matt Pocock's [skills](https://github.com/mattpocock/skills): `adr`, `deep-modules`, `engineering` (its tests and vertical slices), `prototype`, `research` and `writing-for-agents` derive from his, and his licence travels with them. The change request body in `git` follows Dex Horthy's [`show-me`](https://github.com/humanlayer/humanlayer) (HumanLayer, Apache-2.0).

## Licence

MIT. See [LICENSE](LICENSE) and, for the skills built from Matt Pocock's, [LICENSE-mattpocock-skills](LICENSE-mattpocock-skills).
