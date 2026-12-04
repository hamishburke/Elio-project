---
title: Context Selection
type: concept
status: investigating
created: 2026-12-04
updated: 2026-12-04
tags:
  - context-management
  - retrieval
---

# Context Selection

Context is a limited resource constructed for a particular objective.

## Working principle

A memory's relevance is conditional on the current objective. Retrieval should estimate how much a candidate contributes to the task, while accounting for reliability, cost, redundancy and potential distortion.

## Candidate utility model

A conceptual scoring function might combine:

- Expected task contribution.
- Source reliability.
- Temporal validity.
- Token cost.
- Redundancy.
- Conflict or uncertainty.
- Long-term importance.

Do not implement a numerical formula until its terms can be operationalised and evaluated.

## Related

- [[02 - Research/Memory and Context/Objective-Sensitive Context Selection]]
- [[03 - Experiments/Memory and Context/Experiment - Context Selection Utility]]
- [[04 - Architecture/Context Engine]]
