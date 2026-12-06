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

## Core research question

Can context selection be optimised for downstream answer quality rather than recency or semantic similarity?

## Design hypotheses from the first probe (2026-12-06)

In the initial counterfactual multi-objective probe ([[03 - Experiments/Memory and Context/Experiment - Context Selection Utility]]), three design hypotheses emerged. The evidence is a single exploratory run: 8 and 4 episodes on two quantised local models, over a synthetic corpus in which the two unsourced records are always the false ones:
- **Joint `(Objective, Provenance)` selection (hypothesis):** Conditioning similarity retrieval (`bge-m3(Q+O)`, `BM25(Q+O)`) on the objective *without* provenance metadata concentrated unverified static-conflict claims to $94\text{--}100\%$ at $k=3$ (*objective-similarity trap*, [[06 - Knowledge & Memory/Context Selection]]).
- **Provenance headers may matter even when full history fits (hypothesis):** Provenance-stripped full context scored $0\%$ ($100\%$ static-conflict adoption). Because provenance was the only cue that separated the trap, this needs a corpus with true unsourced and false sourced updates before it can count against "dump everything in long context" approaches.
- **Fixed-$k$ padding may hurt (hypothesis):** Padding an objective+provenance selector from $k=3$ to $k=5$ lowered accuracy on `cydonia-24b` ($100\% \to 62.5\%$, 3/8 episodes, with trap inclusion rising from 0% to 37.5%). `qwen3.8-27b` showed no drop ($75\% \to 75\%$).

## Status

Conceptual proposal; no Elio runtime code exists ([[05 - Implementation/Current Implementation]]). Initial benchmark probe completed in [[03 - Experiments/Memory and Context/Experiment - Context Selection Utility]]; external benchmark validation (`LongMemEval`) remains open.
