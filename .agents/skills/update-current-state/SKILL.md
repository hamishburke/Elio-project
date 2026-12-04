---
name: update-current-state
description: The only sanctioned way to change the Elio project's status claims - project stage, active priorities, and the repository and implementation inventory. Requires cited evidence (code, a merged PR, an explicit user statement or an accepted ADR) for every change and keeps other notes linking to the canonical status instead of copying it. Use when the project's stage, priorities or implementation status changes.
---

# Update current state

Status drift is the easiest way for this vault to start lying. Status lives in exactly two canonical notes.

| Fact | Canonical note |
|---|---|
| Project stage, direction, active priorities | `00 - Start Here/Current State.md` |
| Repositories, code inventory, implementation evidence | `05 - Implementation/Current Implementation.md` |

The ownership table is in `00 - Start Here/Vault Conventions.md#Canonical sources and drift prevention`.

## Steps

1. **Identify the claim to change** and which canonical note owns it.

2. **Gather evidence.** Acceptable evidence:
   - Source code you inspected (repository, path, commit).
   - A merged pull request.
   - An explicit statement by the user (record the date).
   - An accepted ADR.

   Not acceptable: an architecture proposal, a roadmap item, an agent's earlier summary, or "it seems likely".

3. **Edit the canonical note.** Record the evidence next to the claim (the Evidence column in Current Implementation, or a dated sentence in Current State). Update `updated:`.
   - A component is only listed as implemented after you have confirmed it in source code; link the path.
   - Do not remove the historical context sections; correct them with dated notes.

4. **Fix stale references in the same change.** Search the vault for statements that restate the old status (e.g. "not yet", "no code", "implemented", the component name) and replace them with links to the canonical note.

5. **Record history.** If the project's stage or direction changed, add a dated entry to `00 - Start Here/Project Evolution.md`. Add a Development Log entry either way.

## Rules

- If evidence is ambiguous, leave the status unchanged and raise it with the user.
- Never upgrade a proposal to implemented, or an experiment to run, without evidence.
- Do not change `Research Priorities.md` ordering without the user's agreement; propose it instead.
