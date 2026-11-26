# {component} instructions

Read the workspace policy first: `{relative-path-to-workspace}/AGENTS.md`. If that file is missing (as in an isolated clone or an external Git worktree), read `.astral/AGENTS.snapshot.md`. If both are missing, stop and report "workspace policy unavailable".

<!-- Fill: use this template for private components only. For public or planned-public components, keep zero trace of the outer workspace and Astral Planner in tracked files and .gitignore; keep any committed AGENTS.md standalone and contributor-safe, and put any local bridge in untracked files excluded via <git-common-dir>/info/exclude. Drop the snapshot sentence for a private component that carries no .astral/AGENTS.snapshot.md, such as a plain folder that exists only inside the workspace. -->

## Local

- Role: {role}
- Checks: {command, or "unknown"}

<!-- Fill: add only rules that apply to this component alone. Shared rules stay in the workspace AGENTS.md. -->
