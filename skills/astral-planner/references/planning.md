# Planning that survives a fresh context

## Start small

Capture the outcome, audience, constraints, approved choices, non-goals and first milestone in `docs/product.md`. Split it into separate documents once a section passes about 150 lines or gains its own owner. Keep an existing product document under its own name.

Sort each unknown by what resolves it:

- **Discoverable fact**: read the repository, the supplied source or the documentation.
- **Reversible proposal**: record the assumption, mark it proposed and continue.
- **Owner decision**: explain the consequence, ask one question and block only the dependent work.
- **Prerequisite experiment**: when a decision needs a built artifact to observe, run a proof of concept (`references/proof-of-concept.md`).

## Requirements, decisions and work

Use existing IDs. For a new project, `REQ-001` and `DEC-001` help once two files refer to each other.

- A **requirement** names observable behavior, source, approval status (approved, proposed, open) and verification (planned, verified) with its evidence.
- A **decision** records the choice, rationale, trade-off, status and affected requirements. Keep rejected alternatives with the decision.
- A **work item** states outcome, linked requirement or decision, dependencies, owning component and writable boundary, inputs, acceptance check, deliverable and where status lives.

Slice work into end-to-end visible increments before wide infrastructure. Size each item to one bounded session with an independently verifiable result. A cross-cutting refactor uses expand, migrate, contract stages.

An item is ready when its prerequisites are resolved, inputs exist, ownership is clear, scope is authorized and acceptance is testable. Parallel work follows ownership and dependency boundaries. A shared contract has one integrator.

## One status authority

A small backlog lives in `docs/product.md` or the user's tracker. State which. After a Replan export the pack's registers own execution status; project documents keep scope and decision authority and link to the registers. Reconcile later changes with the pack owner, especially while a run is active.

A result is done when the accepted behavior has evidence against the actual candidate. Implemented, reviewed and verified are three separate claims. A checkpoint records the revision, changed behavior, checks run, blockers and next action, and reads without chat history.
