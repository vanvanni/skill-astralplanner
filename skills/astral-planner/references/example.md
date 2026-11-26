# Worked example: Fernwood

Fernwood is a fictional CLI that validates recipe files from an offline fixture, with a marketing website. Every specific below (the file format, the command, the slugs) is illustrative. Take real values from the user's conversation and files, and record unknowns as open.

## Resulting tree

```text
fernwood-workspace/
  AGENTS.md
  CLAUDE.md
  docs/
    README.md
    product.md
    workspace.md
    skills.md
    proof-of-concept/
      README.md
      offline-fixture/
        README.md
        run.sh
        expected.txt
  .agents/skills/astral-planner/
  fernwood/                CLI, own repository
    AGENTS.md
    CLAUDE.md
  fernwood-web/            website, plain folder
    AGENTS.md
    CLAUDE.md
```

The user gave no design input, so there is no `docs/design/`. The user asked for no Replan handoff, so there is no `.replan/`.

## AGENTS.md (excerpt)

```markdown
# Fernwood

CLI that validates recipe files offline, plus its website.

| Path | Holds | Repository | Visibility | Entry point | Checks |
| --- | --- | --- | --- | --- | --- |
| `docs/` | Scope, decisions, experiments | none | private | this file | none |
| `fernwood/` | The CLI | own repo | private | `fernwood/AGENTS.md` | unknown |
| `fernwood-web/` | Marketing site | plain folder | private | `fernwood-web/AGENTS.md` | unknown |

## Read first
- `docs/product.md` before changing scope or behavior.
- `docs/proof-of-concept/README.md` before choosing the CLI toolchain.
```

## docs/product.md (excerpt)

```markdown
## Scope and first milestone
- First milestone: `fern check fixtures/basic` prints the expected report offline.

| ID | Decision | Status | Source |
| --- | --- | --- | --- |
| DEC-001 | CLI toolchain | open | needs the offline-fixture result |
| DEC-002 | Website hosting | open | owner, unanswered |
```

## docs/proof-of-concept/README.md

```markdown
# Proof of concept

Experiments that inform project decisions. Component code never imports from this folder.

- [Offline fixture](offline-fixture/README.md)
```

## docs/proof-of-concept/offline-fixture/README.md (excerpt)

```markdown
# Offline fixture

- Question: can the candidate toolchain read one pinned fixture and print the expected report with no network call?
- Decision: DEC-001. Owner: project owner.
- Candidates: two toolchains named by the owner
- Hypothesis: a clean environment emits the expected findings and exit code.
- Criteria: output and exit code match `expected.txt`; no network access during the run.
- Timebox and stop rule: one session, stop at the first conclusive run.

## Status
open
```

## fernwood/AGENTS.md and fernwood/CLAUDE.md

```markdown
# fernwood instructions

Read the workspace policy first: `../AGENTS.md`. If missing, read `.astral/AGENTS.snapshot.md`. If both are missing, stop and report "workspace policy unavailable".

- Role: the CLI
- Checks: unknown
```

`fernwood/CLAUDE.md` holds `@AGENTS.md`, so Claude Code loads these local rules.

## What the agent asked

1. "I recommend `fernwood/` as its own repository and `fernwood-web/` as a plain folder, with the outer root left a plain folder. Does that match your setup?"
2. "I recommend an offline fixture that prints the expected report as the first milestone. Does that fit?"
3. "I recommend setting up Claude Code and Codex, with no component cloned alone. Is that right?"

The toolchain and hosting stayed open decisions, and the experiment came before any stack choice.
