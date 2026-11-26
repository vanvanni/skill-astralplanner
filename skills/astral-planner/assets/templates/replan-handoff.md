# {project-name} Replan handoff

Status: {not exported / exported}. This document grants no launch authority.

## Purpose and authority

- Owner instruction: {quote and source}
- Purpose and exclusions: {what the run does and skips}
- Allowed external actions: {list, or "none"}
- Provider, model and worker budget: {values}
- Stops: {pause, first review, completion, expiry, missing access, exhausted diagnosed retries}

## Execution mapping

- Execution workspace, pack, state and coordinator: {logical paths and mapping key}
- Host binding: {reference to the native host-local record}
- Writable repository and revision: {value}
- Read-only inputs, skill snapshots and digests: {list}
- Output paths: {list}
- Status authority: {native register links, or "workspace backlog until export"}

## Clock

- Timebox: {for example 168 elapsed hours}
- Start and expiry (UTC): {pending launch; the execution owner records them}
- Hard stop mechanism: {how it is enforced, or "none"}

## Readiness

| Area | Result |
| --- | --- |
| Content populated | {verified / unverified} |
| Pack validated by the Replan helper | {verified / unverified} |
| Skills and policy load on the server | {verified (how) / unverified} |
| Headless authentication and quota | {verified / unverified} |
| Runner qualified, cancellation and continuation | {verified / unverified} |

## Recovery

- Native kickoff and handoff: {paths}
- Rule: resume the bound supervisor; reconcile unknown external effects before replay.

<!-- Fill: write unverified for everything not observed. A populated file is not a qualified runner. Keep portable paths here; the native absolute binding lives in the host-local record. -->
