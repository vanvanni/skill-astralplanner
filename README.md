<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/astral-planner-logo-cream.svg" />
    <img src="assets/astral-planner-logo-forest.svg" alt="Astral Planner by VanVanni" width="480" />
  </picture>
</p>

# Astral Planner

**One workspace for your project, every agent on the same page.**

[![skills.sh](https://skills.sh/b/vanvanni/skill-astralplanner)](https://skills.sh/vanvanni/skill-astralplanner)

An agent skill by [VanVanni](https://vanvanni.nl/) that sets up a project workspace: one outer folder holding the shared docs, design, experiments, instructions and skills for a project, around components that stay their own folders or Git repositories.

Say "I want to make an astral planner" and the agent explores what you have, proposes a layout, confirms it with you, and writes it.

```text
<project>/
  AGENTS.md                  map and rules for every agent; CLAUDE.md and GEMINI.md point here
  docs/
    README.md                index, links only
    product.md               outcome, scope, decisions, next work
    workspace.md             repository boundaries, context loading
    skills.md                shared skill registry
    design/                  sources, exports, assets; implementation.md for software-only behavior
    proof-of-concept/        experiments, one question each
  .agents/skills/            canonical shared skills; verify loading per component
  .replan/                   plan index, when you use Replan
  <project>[-<component>]/   fernwood, fernwood-web, fernwood-api
```

It is built to work with [Replan](https://github.com/vanvanni/skill-replan): the workspace holds scope and decisions, and Replan prepares and runs extended execution from them.

## Install

Pick one route per agent, because installing two routes can load the skill twice. These are the documented routes for each tool; confirm the result in your installed version.

<details>
<summary>Any agent (skills.sh)</summary>

```bash
npx skills@latest add vanvanni/skill-astralplanner
```

</details>

<details>
<summary>Claude Code</summary>

```bash
claude plugin marketplace add vanvanni/skill-astralplanner
claude plugin install astral-planner@vanvanni-astral-planner
```

The plugin registers its slash command as `/astral-planner:astral-planner`. Natural-language requests trigger it either way.

</details>

<details>
<summary>Codex</summary>

```bash
codex plugin marketplace add vanvanni/skill-astralplanner
codex plugin add astral-planner@vanvanni-astral-planner
```

Start a new Codex session after installing so the skill loads.

</details>

<details>
<summary>Gemini CLI</summary>

```bash
gemini skills install https://github.com/vanvanni/skill-astralplanner.git --path skills/astral-planner
```

</details>

<details>
<summary>Manual copy</summary>

Copy `skills/astral-planner/` into `.agents/skills/astral-planner/` (Codex, Gemini CLI) or `.claude/skills/astral-planner/` (Claude Code), in your project or your home folder. For a workspace, keep the canonical copy in the workspace's `.agents/skills/` and read [shared skills](skills/astral-planner/references/skills.md) for how each component finds it.

</details>

## What it does

1. **Explores** the root: instructions, docs, design, plans, skills, which folders are repositories.
2. **Picks a branch**: a new workspace, or adoption of what exists. Adoption keeps your names, decisions, plans and local changes.
3. **Asks** only what exploration left open, one decision at a time, with a recommended answer.
4. **Confirms** the tree and the `AGENTS.md` draft before writing.
5. **Writes** the approved docs, the entry point for every component and the skill registry. It adds the proof-of-concept area when you request it or name an experiment.
6. **Verifies** links, leftovers and skill loading from each component, and reports what is still unverified.

## When to reach for it

- You are starting a project with an app, a website or services that will live in separate folders or repositories.
- Your project folder has grown several repos and scattered docs, and each agent starts blind.
- You want shared skills and one set of instructions to load from every component.
- You want experiments kept apart from product code, with a recorded decision at the end.
- You want a Replan handoff prepared for a long unattended run.

## Proof of concept

`docs/proof-of-concept/` holds throwaway code that answers one question for one decision. Each experiment has a brief with a hypothesis, success criteria and a timebox. It ends as graduate (rewrite in a component), archive or discard, always with a recorded decision. Components never import from it. See [the convention](skills/astral-planner/references/proof-of-concept.md).

## Common questions

**Does it create repositories or pick my stack?** No. It creates folders and documents, and leaves repositories, frameworks and hosting as your decisions.

**Does it run my Replan plan?** No. It prepares the handoff. Replan launches and runs it, on your request.

**My project already has `AGENTS.md`, docs and a plan.** The agent adopts them. It merges sections into your `AGENTS.md` and indexes your folders under their own names.

**Why `AGENTS.md` and not `CLAUDE.md`?** `AGENTS.md` is the canonical file. Recent Claude Code versions read it when no `CLAUDE.md` exists in the folder or above. Where a `CLAUDE.md` exists, or for Gemini CLI, the skill writes a short pointer file that imports `AGENTS.md`.

**Does it work with T3 Code, Orca, Cursor or other harnesses?** Yes. Multi-agent wrappers run your underlying provider (Claude Code, Codex, Gemini CLI, OpenCode) and inherit its skill and `AGENTS.md` loading. If a wrapper opens a component in an external Git worktree outside the outer workspace folder, tell the agent during setup so it adds a local `.astral/AGENTS.snapshot.md` fallback and pinned skill copies for private components, or an untracked bridge excluded via `.git/info/exclude` for public components.

**Can the outer workspace be a private Git repo while components are public?** Yes. When the outer root is a private repository (GitHub, Gitea, etc.), Astral Planner adds each independent component repo (`/<component>/`) to the outer `.gitignore` so histories and gitlinks never collide, and lists clone sources in `docs/workspace.md`. Components marked `public` or `planned-public` stay zero-trace: no workspace paths, snapshots, private skills or Astral Planner mentions go into their tracked files or `.gitignore`, and any local bridge stays untracked in `.git/info/exclude`.

## It's working if

- An agent opened in any component can name the next task and the blocking decisions without this chat.
- `AGENTS.md` lists every component with its repository status, entry point and check command or "unknown".
- Every experiment links to its decision and records its result once the run ends.
- Skill and policy loading from each component is recorded as verified or unverified.

## Development

```bash
python -m unittest discover -s tests -v
```

The tests check repository structure: frontmatter, links, templates, manifests and hygiene.

## License

[MIT](LICENSE) · Copyright 2026 Joey de Vries / VanVanni.
