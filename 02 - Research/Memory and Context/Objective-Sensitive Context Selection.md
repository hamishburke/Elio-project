---
title: Objective-Sensitive Context Selection
type: research
status: investigating
created: 2026-12-04
updated: 2026-12-04
tags:
  - memory
  - retrieval
  - context-management
---

# Objective-Sensitive Context Selection

## Central question

Can context selection be optimised for downstream answer quality rather than recency or semantic similarity?

## Working argument

A memory's relevance is conditional on the current objective. A detail from a previous conversation may be irrelevant to one task and essential to another. Retrieval should therefore begin with the objective and expected contribution, not simply the newest or most textually similar memory.

## Candidate selection factors

- Expected contribution to the current objective.
- Reliability and provenance.
- Temporal validity.
- Token cost.
- Redundancy with selected context.
- Contradiction with other information.
- Importance to long-term understanding.
- Risk of distracting or biasing the model.

## Possible pipeline

1. Identify the current objective.
2. Generate candidate memories.
3. Evaluate each candidate's expected utility and cost.
4. Construct context within a token budget.
5. Allow additional retrieval if the context is insufficient.
6. Evaluate downstream task quality and retrieval cost.
7. Record what helped, misled or was missing.

## Evaluation challenge

Semantic similarity and recency are easy to measure. Expected contribution is harder. The system needs task-level evaluation, controlled comparisons and careful avoidance of judging retrieval quality solely by the same model that performed retrieval.

## Next step

Develop a benchmark of tasks where the useful context is not necessarily the most recent or semantically similar.
