---
title: Experiment - Context Selection Utility
type: experiment
status: proposed
created: 2026-12-04
updated: 2026-12-04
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

## Results

Not yet run.

## Risks

- Labels may encode the experimenter's assumptions about relevance.
- The evaluator may favour one retrieval style.
- Tasks may be too easy or too artificial.
- The context budget may disadvantage one strategy.
