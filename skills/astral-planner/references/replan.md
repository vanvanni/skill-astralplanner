# Replan handoff

Replan is a separate skill ([skill-replan](https://github.com/vanvanni/skill-replan)) that runs long, durable plans. Astral Planner owns workspace organization and planning inputs. Replan owns its pack, state, tasks and supervisor. Read the installed Replan skill and its references first; its pinned coordinator and schema are authoritative. With Replan missing, write the handoff with status `not exported`.

Preparing a handoff starts no agents, threads or schedules.

## Choose the execution workspace

Read the selected pack's native contract for its paths. For a new pack, follow the installed helper's conventions. Resolve each purpose to its exact integration workspace before export.

- Implementation: bind to the writable component repository. `.replan/NN-name/` in the outer workspace is a planning index that points at the pack there.
- Experiment: bind to the repository that owns the experiment files, and set the task's writable boundary to the experiment and its evidence. When the runner cannot bind that repository, record the blocker and keep the task unexported.
- Research or planning only: `.replan/NN-name/` can be the workspace when the runner can bind there.
- Multi-repository execution needs a pack and binding per repository and a reviewed coordination adapter. The stock helper does not span siblings.
- Independent purposes keep distinct bindings, pack identities and state paths.

Record workspace, pack, state, writable repository, read-only sources, outputs and status authority in the plan index. Keep portable paths in the shared docs. Keep the native absolute binding in the host-local record the coordinator requires. When the native binding would publish a machine-specific path, leave the export pending an approved destination.

**Done when** each purpose has one execution workspace, or a recorded blocker.

## Export

1. For a handoff-only request, write the planning document with status `not exported`. Initialize a new pack only when the owner authorizes export to the named workspace. For an existing pack, use the pack owner's approval and its pinned tooling.
2. Fill scope, features, tasks, acceptance, input pins and review gates. Map project IDs to Replan IDs without renumbering existing work.
3. Write a self-contained `KICKOFF.md` with the owner instruction, purpose, execution mapping, approved decisions, blockers, deliverables, checks, budget, external-action limits and stop boundary.
4. Map a proof-of-concept experiment to tasks that collect and report evidence. Link its brief and decision, and keep dependent implementation blocked until the owner records the decision and the pack owner reconciles the dependency.

Record research and implementation as separate purposes. Launch only on an explicit request, through Replan's own workflow.

**Done when** the native pack validates and the plan index links to it, or the handoff records why export is pending.

## Extended unattended runs

Fill `assets/templates/replan-handoff.md`. It records:

- **Server mapping**: OS, source revisions, unpublished inputs, skill snapshots and digests, writable resources.
- **Authority**: the owner's instruction, allowed actions, provider, model and budget. A timebox grants no permission to add features or deploy.
- **Clock**: a proposal such as 168 elapsed hours. The execution owner records actual start and expiry in UTC; until then the clock is pending launch. A hard wall-clock stop needs an external mechanism that was qualified.
- **Stops**: pause, first review, completion, expiry, missing access, exhausted diagnosed retries.
- **Recovery**: durable state holds the candidate, evidence, reservations, children and the next ready work. Reconcile uncertain external effects before replay and resume the recorded supervisor.
- **Runner proof**: credentials provisioned outside shared docs, headless authentication and refresh, quota limits, disk and runtime resources, workspace binding, skill and policy loading, cancellation and continuation. Mark each untested item unverified.

Report content, portability, pack validation and runner qualification as separate results.

## Moving to another machine

For a new pack, initialize once in the confirmed target workspace. To move an existing pack, follow the pinned coordinator's documented procedure; when none exists, record the migration as blocked. Keep the source paused until its children and continuation are settled and the target binding is qualified. Never leave two machines coordinating the same work. Carry pause and review state across. Workers return artifacts to the integrator and leave copied coordinator state alone. Give each task exclusive ports, data directories and process ownership.
