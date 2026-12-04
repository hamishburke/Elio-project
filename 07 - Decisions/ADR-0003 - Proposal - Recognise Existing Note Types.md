---
title: ADR-0003 - Proposal - Recognise Existing Note Types
type: decision
status: proposed
created: 2026-12-05
updated: 2026-12-05
decision_id: ADR-0003
tags:
  - vault-conventions
  - metadata
related:
  - "[[ADR-0002 - Shared Agent Skills and Repository Checks]]"
---

# ADR-0003: Proposal — Recognise Existing Note Types

## Status

Proposed. No change to the convention or checker has been accepted or applied.

## Context

The vault check reports 20 type warnings. The notes use four type values—`concept`, `implementation`, `history` and `planning`—that are absent from both the documented type list in [[00 - Start Here/Vault Conventions#Types]] and the checker's `KNOWN_TYPES`. ADR-0002 explicitly left open whether to add these types or retype the notes.

## Current position

The current type list is: `overview`, `vision`, `principles`, `research`, `literature`, `experiment`, `architecture`, `specification`, `decision`, `idea`, `question`, `log`, `resource`, `status`, `handbook`, `navigation`.

## Proposed change

Add `concept`, `implementation`, `history` and `planning` to the documented type list and to `KNOWN_TYPES` in `scripts/vault_check.py`. The change registers categories already used in the vault; it does not change the meaning or content of the notes that use them.

## Decision


## Options considered

1. **Keep the current list and accept the warnings.** This preserves the convention unchanged but leaves the checker reporting intentional existing classifications as drift.
2. **Retype the affected notes using existing types.** This avoids adding types but would make several notes less accurately classified; for example, implementation plans and conceptual notes would be forced into broader categories.
3. **Add the four existing types to the convention and checker.** This aligns the documented metadata vocabulary with observed usage and removes the warnings without changing note content.

## Rationale

**Observed facts:** `python3 scripts/vault_check.py` reports 20 type warnings. The four warning values already appear in notes whose subjects match those categories. ADR-0002 records this exact choice as open.

**Interpretation:** Adding the four categories is the least disruptive way to make the documented vocabulary, existing notes and mechanical check agree. The categories are descriptive metadata, not new project principles.

## Counter-arguments

Adding categories can make the vocabulary harder to maintain and encourage overlapping type labels. Retyping may be preferable if some of these categories are redundant with existing ones. The proposal should therefore be revisited if their use becomes inconsistent or unclear.

## Consequences

If accepted, the type list and checker must be updated together. The 20 existing warnings should then disappear without changing the affected notes. The unrelated missing-frontmatter warning in Vault Inventory is addressed separately.

## Review conditions

Review the type list if new values are introduced without a clear distinction, or if the four proposed types become unused or overlap substantially with existing categories.
