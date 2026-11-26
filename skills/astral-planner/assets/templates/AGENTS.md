# {project-name}

{One sentence: what this project is and who it is for.}

## Map

| Path | Holds | Repository | Visibility | Entry point | Checks |
| --- | --- | --- | --- | --- | --- |
| `docs/` | Scope, decisions, design, experiments | {outer private repo, or none} | private | this file | none |
| `{component}/` | {role} | {repo / worktree / submodule / plain folder} | {private / public / planned-public} | `{component}/AGENTS.md` | {command, or "unknown"} |

<!-- Fill: one row per existing component, using adopted paths. Remove rows for folders that do not exist. -->

## Read first

- `docs/product.md` before changing scope or behavior.
- `docs/workspace.md` for repository boundaries and context loading.
- `docs/proof-of-concept/README.md` before choosing a technology that has an open experiment.
- `docs/skills.md` for the shared skills and where each harness finds them.

<!-- Fill: link each context source at its adopted path and drop bullets for files that do not exist. -->

## Rules

- Keep one home per fact. Link to it instead of copying it.
- Report decisions as approved, proposed or open, and behavior as planned or verified.
- Keep experiment code out of components. Graduate a result through a recorded decision.
- Keep `public` and `planned-public` components zero-trace: never commit workspace paths, `.astral/` snapshots, private skills or Astral Planner references into them.
- Use relative paths. Keep credentials and machine-specific paths out of shared files.
- Coordinate overlapping edits. One integrator owns this file and cross-component contracts.
