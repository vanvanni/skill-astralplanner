# Proof of concept

`docs/proof-of-concept/` holds throwaway code that answers one question for one decision. It is not a component. Keep a walking skeleton or first version that is meant to survive in its component.

## When to open one

- Open a POC when a material decision depends on an observation that needs a built or running artifact.
- Answer a reading-only unknown by reading, and record it with the decision.
- Put a known deliverable in its component under normal checks.
- Keep editable mockups in `docs/design/` and link the executable experiment from there.

## Layout

```text
docs/proof-of-concept/
  README.md              index: one link per brief
  experiment.md          the brief, for one flat experiment
  <slug>/                one folder per experiment when there are several
    README.md            the brief
    <manifest, lockfile, source, fixtures>
    evidence/            small sanitized results, once the run produces them
    .gitignore           local outputs: .venv/, node_modules/, dist/, .env
```

- Start flat for one experiment: its files sit in `docs/proof-of-concept/` and its brief is `experiment.md`. Group by slug from the start when more are likely.
- Use lowercase kebab-case for new slugs and keep existing slugs.
- Before grouping a flat experiment, list inbound links, anchors and relative resource paths. Move the files into the slug folder, update links and run commands, and keep `experiment.md` as a forwarding page for external links.
- Keep an existing nested repository or bound Replan pack where it is. Adopt its current brief path and put new experiments in separate slug folders.

## Lifecycle

1. **Ask.** State one question, link the decision it informs and name its owner.
2. **Predict.** Write a falsifiable hypothesis, success criteria, method, exclusions and a timebox before building.
3. **Build.** Record the actual start and expiry when the run begins. Build the smallest runnable slice with synthetic or sanitized fixtures. Stop at the declared evidence threshold or at expiry.
4. **Report.** Record the exact candidate, commands, environment, limits, failed attempts and the observed result for each criterion (met, not met, inconclusive). Set the brief to `awaiting-decision`, inconclusive runs included.
5. **Decide.** The decision owner records the chosen option or an explicit deferral, and the disposition, in the decision log.
6. **Close.** Apply the recorded disposition and set the brief to `closed`:
   - **Graduate**: open component work with its own acceptance. Rewrite from the proven behavior by default. Copy code only by recorded decision, with provenance and the component's checks.
   - **Archive**: keep the brief, source and evidence outside build and release inputs.
   - **Discard**: keep the brief and sanitized evidence, repair links, and remove only the scratch paths the owner approved.

Use `assets/templates/poc-brief.md` for each experiment and `assets/templates/poc-index.md` for the area.

## Isolation

- Run from the experiment folder with its own toolchain, manifest and lockfile. Install nothing in the workspace root or in components for it.
- Components work without this folder. They hold no imports, path dependencies, symlinks or build steps that point into it.
- Check workspace tools, build globs, publish rules and deploy discovery that search upward, and exclude the folder where they match.
- Track experiment files in the owning repository. Commit the brief, reproducible source, fixtures, pins, lockfiles and small sanitized evidence. Keep secrets, caches and dependency stores out.
- Link large evidence by pinned revision or digest.

## Authority

| Artifact | Owns |
| --- | --- |
| Brief | Question, criteria, method, evidence, lifecycle status (open, awaiting-decision, closed) |
| Decision log | Approval, chosen option, disposition, affected requirements |
| Work register or Replan registers | Task assignment and progress |
| Index files | Navigation only |

A finished experiment task can leave the experiment awaiting a decision.

## With Replan

Map one experiment to native pack items that collect evidence and report it. Link the brief and the decision from the task. Pin the inputs and name the writable path, the stop and the acceptable evidence. Bind to the repository that owns the experiment files, and keep dependent implementation blocked until the owner records the decision and the pack owner reconciles the dependency.
