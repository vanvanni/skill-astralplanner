# {project-name} workspace

Components, visibility, entry points and check commands are in the map in `AGENTS.md`.

## Repository boundaries

- Outer workspace: {plain folder, or private Git repository with host/remote}. When the outer workspace is a Git repository, independent component repositories are listed in the outer `.gitignore` (`/<component>/`) so nested repos never create accidental gitlinks or mix histories.

| Component | Visibility | Tracking | Clone source | Local bridge |
| --- | --- | --- | --- | --- |
| `{component}/` | {private / public / planned-public} | {own repo / plain folder / submodule} | {remote URL or "local only"} | {`AGENTS.md` + optional `.astral/` snapshot for private; untracked via `<git-common-dir>/info/exclude` for public} |

<!-- Fill: one row per component so a new machine or server can recreate the workspace from this private doc without Git submodules. Delete rows for folders that do not exist. -->

## Context loading

Workspace policy is `AGENTS.md` at the root. Each private component launch root loads it through its entry point; isolated clones and external Git worktrees of private components carry `.astral/AGENTS.snapshot.md`, refreshed from the root file, plus the scope, decisions and next work they need.

`public` and `planned-public` components keep zero trace of this workspace and Astral Planner in tracked files and `.gitignore`. Any local bridge files, snapshots or skill copies placed inside them stay untracked and are excluded in `<git-common-dir>/info/exclude`.

<!-- Fill: record which source revision owns the policy ("none: the outer root is not a repository" is valid) and how snapshots update. A snapshot rewrites root-relative paths so they resolve from the component, or says they are workspace-only. Delete the snapshot or public-component paragraph if not applicable, and delete empty sections. -->
