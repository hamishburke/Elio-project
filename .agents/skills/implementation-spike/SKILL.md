---
name: implementation-spike
description: Plan and record the smallest implementation spike that a specific Elio research question or experiment needs - scoped, linked to its hypothesis, and recorded in the implementation inventory only after the code is verified. Use when research or an experiment calls for code; not for building speculative runtime components.
---

# Implementation spike

The project is pre-implementation (see `00 - Start Here/Current State.md`). Code should be pulled into existence by a question, not pushed by an architecture diagram.

## Preconditions

- A specific question, experiment or accepted decision needs the code. Link it.
- The user has agreed that a spike is worthwhile.

## Steps

1. **Define the spike** in the relevant experiment note or a short note in `05 - Implementation/`:
   - The question it serves and what result would make it useful or disposable.
   - The smallest scope that answers it. List what is deliberately out of scope.
   - Where the code will live. Application or runtime code belongs in a code repository, not in the vault (ADR-0001). Experiment harness code may live next to its experiment if it is small; otherwise propose a separate repository to the user.
   - Dependencies, external services, data sent to providers, expected cost.
   - Security and governance: credentials via environment or secret store (never committed), execution boundaries, resource limits. Keep these external controls separate from any modelling of Elio's internal values or identity.

2. **Check build-versus-reuse.** Note existing tools or frameworks that could answer the question without new code, and why they were or were not used.

3. **Build it** (if asked) in small, reviewable commits, with a README stating how to run it and its limitations. Pin dependency versions.

4. **Record it only after verifying it.** Use `update-current-state` to add the component to `05 - Implementation/Current Implementation.md` with the repository path and what was actually verified (e.g. "runs end to end on the pilot prompts", not "implements memory").

5. **Link results back** to the experiment or research note. If the spike is thrown away, record that and why; failed spikes are useful history.

## Rules

- Do not describe architecture proposals as implemented, and do not build components "for later" that no current question needs.
- When the first real runtime code lands, flag to the user that `SECURITY.md` says it should then be updated.
