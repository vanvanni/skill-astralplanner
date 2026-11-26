# Shared skills that load

## Own them in one place

Keep complete skills in `<workspace>/.agents/skills/<name>/`: `SKILL.md` plus every resource it references. Register each in `docs/skills.md` with source, revision or digest, license, local changes and the harnesses it serves. Edit the canonical copy and update every derived copy from it. Keep Astral Planner there too, as a full copy.

Workspace policy picks the applicable skills, and a decision in `docs/` wins over skill advice. Update skills deliberately and repin them. Leave a running execution pack's skill inputs as they are.

## Loading is a separate job

Reading a path and registering a skill in a harness's catalog are different capabilities, and instruction loading and skill discovery stop at different roots. Verify each from the real launch root.

| Harness | Instructions | Skills |
| --- | --- | --- |
| Claude Code | `AGENTS.md` when no `CLAUDE.md` exists in the folder or above; otherwise `CLAUDE.md` up through parent folders, where `@AGENTS.md` imports the canonical file | `.claude/skills/` from the working folder up to the repository root |
| Codex | `AGENTS.md` from the working folder up to the project root | `.agents/skills/` from the working folder up to the repository root |
| Gemini CLI | `GEMINI.md` by default; `context.fileName` can add `AGENTS.md`; `@file` imports | `.agents/skills/` or `.gemini/skills/` in the workspace; `.agents/skills/` wins within a tier, and `gemini skills install` writes to `.gemini/skills/` |

These rows are candidate locations from the official pages, for the version you have installed. Test native imports and trust or worktree boundaries before relying on them. Pages: [Claude Code memory](https://code.claude.com/docs/en/memory), [Claude Code skills](https://code.claude.com/docs/en/skills), [Codex skills](https://learn.chatgpt.com/docs/build-skills), [Gemini CLI skills](https://geminicli.com/docs/cli/skills/).

Multi-agent wrappers and desktop harnesses (such as T3 Code, Orca, Cursor or OpenCode) run an underlying agent provider and inherit its `AGENTS.md` and `SKILL.md` discovery rules. When a wrapper opens a component repository in a Git worktree located outside the outer workspace folder, relative parent links (`../AGENTS.md`, `../.agents/skills/`) stop resolving; handle those external worktrees like an isolated clone unless the outer workspace root itself is registered as the project or linked workspace folder.

## Pick a strategy per launch root

1. **Sibling layout**: the canonical copy stays at the outer root. Add the harness adapter, then confirm in a real session that it resolves from the component; until then record it as configured, unverified. An outer `.agents/skills/` is not discovered from a component that is its own repository. A pointer `SKILL.md` in `.claude/skills/<name>/` can name the canonical path and tell the agent to read that entry point and resolve resources relative to it.
2. **Component launched without the outer root** (CI, server, another machine, or an external Git worktree from a wrapper like T3 Code or Orca):
   - **Private component**: copy the full pinned skill into each in-use harness's discoverable folder inside that repository, one copy per folder searched (Codex and Gemini CLI share `.agents/skills/`), and carry `.astral/AGENTS.snapshot.md` as the policy. Include in the snapshot, or in local pinned files it links to, the scope, decisions and next work that component needs, and rewrite its links for that checkout. Record the source digest. Verify from a fresh clone or external worktree with the parent absent, and report a missing required input by path.
   - **`public` or `planned-public` component (zero-trace)**: never commit `.astral/` snapshots, workspace pointers or private skills into tracked files or `.gitignore`. Launch from the outer workspace root or rely on a user-level skill install; when an agent launches inside the component or an external worktree, keep any local bridge (`CLAUDE.local.md`, local `.astral/` snapshot, local skill copies) untracked and list its patterns in `<git-common-dir>/info/exclude` (usually `.git/info/exclude`, which Git shares across all worktrees of that repository).
3. **Personal install**: a user-level install can serve many projects. It deploys the workspace's package and does not replace it as the editing home.

Use complete pinned copies for portable distribution. Symlinks and junctions are local conveniences: Git on Windows can check a committed symlink out as a plain file, so verify links after checkout or extraction. Use exact path casing and LF line endings in shared skills. Run bundled scripts through their interpreter.

## Verify availability

From each component launch root, in a real session, confirm and record:

- The skill appears in the catalog.
- Its entry point and one referenced file read from the expected source, identified by source revision or digest.
- Workspace policy loads next to the local instructions.
- No higher-priority copy with the same name shadows it.

Repeat from a standalone checkout or external worktree when the component runs without the outer workspace folder. When tools cannot start that harness, record configured, unverified and the exact remaining check.
