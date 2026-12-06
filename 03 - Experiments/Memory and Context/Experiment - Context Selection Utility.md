---
title: Experiment - Context Selection Utility
type: experiment
status: proposed
created: 2026-12-04
updated: 2026-12-06
tags:
  - memory
  - retrieval
  - context-management
---

# Experiment: Context Selection Utility

## Research question

Does selecting memories by estimated usefulness to the current objective improve downstream task performance compared with recency-based or semantic-similarity retrieval?

## Hypothesis

Objective-sensitive selection will improve performance on tasks where relevant information is old, indirect or semantically dissimilar to the current request.

## Candidate conditions

- Recent memories.
- Highest semantic similarity.
- Hybrid recency and similarity.
- Objective-sensitive ranking.
- Oracle condition using human-selected relevant context, as an upper-bound comparison.

## Method

1. Construct a small, labelled memory corpus with timestamps and provenance.
2. Create tasks whose answers depend on different subsets of the corpus.
3. Ensure useful memories vary in age and surface similarity.
4. Apply each retrieval strategy with the same context budget.
5. Run the same downstream model and task prompt.
6. Evaluate answer quality, factual grounding, omissions, token cost and latency.

## Literature review, 2026-12-06

The design above predates the literature grounding in [[02 - Research/Memory and Context/Literature Synthesis - Context Selection and Memory Revision]]. The design itself is unchanged. Before pre-registration (using the `design-experiment` skill), the review recommends:

- **Benchmark.** Use [[02 - Research/Memory and Context/LongMemEval - Wu et al. 2025|LongMemEval]] as the external benchmark. Extend its histories so a fixed budget forces selection. Add a small Elio-built set with semantically indirect evidence, static-conflict items ([[02 - Research/Memory and Context/MemConflict - Tao et al. 2026|MemConflict]]) and retriever-specific hard negatives.
- **Baselines to add:**
  - BM25 and a *strong* embedding retriever;
  - MemoryBank-style decay;
  - the Generative Agents score;
  - an **LLM reranker**: the objective-sensitive condition must beat generic LLM judgement, not just similarity;
  - no memory;
  - **full context** where the history fits;
  - REPLUG-style utility labels alongside the human oracle.
- **Controls:**
  - one ordering rule for all conditions (position effects, [[02 - Research/Memory and Context/Lost in the Middle - Liu et al. 2024|Liu et al.]]);
  - a curve of results across context budgets instead of one budget;
  - a frozen reader prompt;
  - a judge from a different model family than the selector, plus a human spot-check;
  - counterfactual items to block answers the model already knows from pretraining;
  - pre-registered rules for how closely query wording may match evidence wording.
- **Hypothesis wording.** Counter-evidence ([[02 - Research/Memory and Context/RAG or Long-Context - Li et al. 2024|Li et al.]]) suggests restating the hypothesis as: least loss relative to full context under a budget, with a decisive advantage expected only when the history exceeds the window or the evidence is indirect.
- **Novelty.** Selection trained for downstream utility exists already ([[02 - Research/Memory and Context/REPLUG - Shi et al. 2024|REPLUG]], [[02 - Research/Memory and Context/RECOMP - Xu et al. 2024|RECOMP]]). The open question is selection conditioned on the agent's objective with no gold answer.

## Results

Not yet run.

## Risks

- Labels may encode the experimenter's assumptions about relevance.
- The evaluator may favour one retrieval style.
- Tasks may be too easy or too artificial.
- The context budget may disadvantage one strategy.
