---
name: decision-record
description: Record an explicitly accepted project decision as a numbered ADR in `07 - Decisions/`, or move a proposed ADR to accepted, superseded or abandoned, and keep the Decision Index in sync. Use only when the user (or an agreed process) has actually made the decision; use change-proposal for anything not yet accepted.
---

# Decision record

Decision records capture choices that were actually made. They must never make a proposal look settled.

## Preconditions

- There is evidence of acceptance: the user stated the decision, or an agreed process (e.g. merging a PR that contains a proposed ADR) accepted it. Quote or cite that evidence in the record.
- If acceptance is unclear, stop and use `change-proposal`, or ask the user.

## New decision

1. List `07 - Decisions/` and take the next number: `ADR-NNNN` (four digits, zero-padded).
2. Create `07 - Decisions/ADR-NNNN - <Short Title>.md` from `00 - Start Here/Templates/Decision Record Template.md`. Set `decision_id: ADR-NNNN`, `status: accepted`, dates in YYYY-MM-DD.
3. Fill every section. **Options considered** includes the options rejected and why. **Evidence** links research, experiments and the acceptance evidence. **Review conditions** says what would justify revisiting it.
4. If the decision changes a foundational note (`01 - Vision & Philosophy/`, `AGENTS.md`) or supersedes an earlier ADR, apply the change in the same commit and follow "Superseding" below.

## Changing the status of an existing ADR

- **Proposed → accepted:** fill the Decision section, set `status: accepted`, update `updated:`, record the acceptance evidence, and apply any changes the proposal described.
- **Proposed → abandoned:** set `status: abandoned` and record why. Keep the file.
- **Accepted → superseded:** set `status: superseded`, add `Superseded by [[ADR-MMMM - ...]]` at the top of the body, and link back from the new ADR. Do not delete or rewrite the old decision text.

## Superseding foundational text

When an accepted decision replaces text in a foundational note, keep the history: either move the old wording to a `## Superseded positions` section at the end of the note with the date and ADR link, or move the old note to `99 - Archive/` with `status: superseded` and a link to its replacement.

## Always

- Update the register in `07 - Decisions/Decision Index.md` (number, title, status, date).
- Update `00 - Start Here/Current State.md` via `update-current-state` if the decision changes project direction or stage.
- Add a Development Log entry.
