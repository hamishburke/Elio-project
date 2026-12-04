---
title: Memory Taxonomy
type: concept
status: proposed
created: 2026-12-04
updated: 2026-12-04
tags:
  - memory
---

# Memory Taxonomy

A provisional taxonomy to help reason about what persistent information might need to represent.

| Category | What it captures | Example |
|---|---|---|
| Episodic | Particular events or experiences | A task failed under a specific configuration |
| Semantic | General facts and relationships | A component has a documented interface |
| Procedural | How to perform an activity | Steps for deploying a service |
| Belief | A proposition currently accepted | A hypothesis supported by several experiments |
| Preference/value | Enduring evaluations or priorities | A preference for explicit provenance |
| Goal/intention | Desired future state or commitment | Investigate context-selection strategies |

These categories may overlap. The purpose is not to force every memory into one box, but to identify different update, retrieval and retention needs.

## Cross-cutting metadata

- Source and provenance.
- Created and observed timestamps.
- Validity interval where relevant.
- Confidence or epistemic status.
- Related entities and concepts.
- Revision history.
- Access scope and sensitivity.
- Retention or archival policy.

## Open questions

- Which categories need separate data structures?
- Which should be derived from others?
- How should memories be merged?
- What should be forgotten, retained or summarised?
