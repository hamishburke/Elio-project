---
title: Context Engine
type: architecture
status: proposed
created: 2026-12-04
updated: 2026-12-06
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
6. Construct context within a token budget (allowing variable-size early stopping when information needs are satisfied).
7. Allow iterative retrieval when information is insufficient.
8. Evaluate downstream usefulness.

## Concept and evidence

The question this engine serves, the candidate utility factors and the evidence so far are in [[06 - Knowledge & Memory/Context Selection]]. The figures are in [[03 - Experiments/Memory and Context/Experiment - Context Selection Utility]].

## Design hypotheses from the first probe (2026-12-06)

The evidence is a single exploratory run on two quantised local models, over a synthetic corpus in which the unsourced records are always the false ones. Each item below is a hypothesis, not a design constraint:

- **Select on objective and provenance jointly.** Conditioning similarity retrieval on the objective without provenance metadata pulled unverified claims into the budget (the *objective-similarity trap*).
- **Keep provenance headers even when the full history fits.** Provenance-stripped full context adopted the static conflicts. This needs a corpus with true unsourced and false sourced updates before it counts against long-context approaches.
- **Prefer variable-size selection to fixed-$k$ padding.** Padding the best selector from $k=3$ to $k=5$ lowered accuracy on one model and not the other.

## Status

Conceptual proposal. Implementation status is recorded only in [[05 - Implementation/Current Implementation]], and experimental progress in [[03 - Experiments/Memory and Context/Experiment - Context Selection Utility]].
