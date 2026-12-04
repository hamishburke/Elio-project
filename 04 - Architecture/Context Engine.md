---
    title: Context Engine
    type: architecture
    status: proposed
    created: 2026-12-04
    updated: 2026-12-04
    ---

    # Context Engine

## Purpose

Construct task-specific model context from persistent knowledge and current state.

## Proposed stages

1. Resolve the current objective.
2. Identify information needs.
3. Retrieve candidate memories and sources.
4. Rank by expected utility, reliability and cost.
5. Remove redundancy and handle conflicts.
6. Construct context within a token budget.
7. Allow iterative retrieval when information is insufficient.
8. Evaluate downstream usefulness.

## Core research question

Can context selection be optimised for downstream answer quality rather than recency or semantic similarity?

## Status

Conceptual proposal. No validated selection algorithm is established.
