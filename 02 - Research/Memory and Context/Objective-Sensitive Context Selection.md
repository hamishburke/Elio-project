---
title: Objective-Sensitive Context Selection
type: research
status: investigating
created: 2026-12-04
updated: 2026-12-06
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

## Literature grounding (2026-12-06)

See [[Literature Synthesis - Context Selection and Memory Revision]].

- Selecting context by expected downstream contribution already has supervised prior art ([[REPLUG - Shi et al. 2024]], [[RECOMP - Xu et al. 2024]], [[Self-RAG - Asai et al. 2023]]). The unsupervised, objective-conditioned version remains open.
- The candidate factors above are supported by evidence on position effects ([[Lost in the Middle - Liu et al. 2024]]), distraction by similar content ([[Distracted by Irrelevant Context - Shi et al. 2023]]) and temporal validity ([[Zep - Rasmussen et al. 2025]]).
- The working argument is challenged: when the history fits in the window, full-context reading often wins ([[RAG or Long-Context - Li et al. 2024]]).
- **Initial empirical probe (2026-12-06):** [[03 - Experiments/Memory and Context/Experiment - Context Selection Utility]] offers early, limited evidence bearing on that counter-argument when unverified static conflicts exist (single exploratory run, 8 and 4 episodes, synthetic corpus in which the two unsourced records are always the false ones): provenance-stripped full context scored $0\%$ ($100\%$ static-conflict adoption), `bge-m3(Q+O)` concentrated static traps to $100\%$ at $k=3$ with $0\%$ 3-hop chain recall, and joint `(Objective, Provenance)` selection scored $75\text{--}100\%$ at $k=3$ (~83% fewer words than full context) while fixed-$k$ padding to $k=5$ degraded `cydonia-24b` ($100\% \to 62.5\%$).

## Next step

Extend [[03 - Experiments/Memory and Context/Experiment - Context Selection Utility]] to variable-size (`k <= K_max`) selection with cross-family judging on [[LongMemEval - Wu et al. 2025|LongMemEval]] plus static conflicts.
