# Adopt an existing project

Merge into what exists. Keep names, instructions, decisions, IDs, live plans and local changes.

## 1. Draft the reconciliation map

In the conversation, record for every top-level folder: current path, purpose, action (keep, add, merge), authoritative source and open conflict. List each existing file that will receive a merge. Assign an owner to each conflict. Present the map in Astral Planner step 3 and apply approved merges in step 5.

**Done when** each folder has one action and each conflict has an owner.

## 2. Merge additively

- Add missing sections to an existing `AGENTS.md`. Keep its product constraints, ownership rules and real commands.
- Index an existing `design/` folder, docs layout or plan folder under its own name. A separate `design/` is as valid as `docs/design/`.
- Link a live Replan pack from the approved workspace index, or from `docs/README.md` under its own name, and reuse an index that exists. Add `.replan/` only when the owner asks for a handoff or an index and none exists.
- Keep the pack, its IDs, pinned coordinator, state and supervisor binding as they are. Use the pack's native migration procedure only on the owner's request.
- When a template section would duplicate an existing one, such as a rules list, add the template's lines under a distinct heading like "Workspace rules" and report them as proposed.
- Move a repository or a live pack only on the owner's explicit direction and with a written migration plan.

**Done when** every added section links to a source that exists and every pre-existing file is unchanged except for the listed merges.

## 3. Respect boundaries

- Record the Git owner of each component and each existing nested repository. Keep current tracking and submodule boundaries unless the owner requests a change.
- Keep build tooling local to its component.
- When a file-sync tool (Syncthing, Dropbox, OneDrive) manages the folder, leave its metadata and ignore files and its configuration as they are. For Syncthing those are `.stfolder`, `.stignore*`, `.stversions`, `.syncthing*`, `~syncthing~*` and `*.sync-conflict-*`.
- Read the immediate entries of named folders and skip a recursive inventory of source and synced metadata.

**Done when** every planned write has a known repository owner and fits the approved writable boundary.

## 4. Maintain

When a component is added, update the map, its entry point, skill loading and context needs. When a decision changes, record what it supersedes and which requirements, designs and tasks it touches. Archive obsolete plans with their identity and evidence.

**Done when** changed decisions, affected tasks and component entry points reflect the approved update.
