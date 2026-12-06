---
title: "Long-Context LLMs Meet RAG - Jin et al. 2024"
type: literature
status: investigating
created: 2026-12-06
updated: 2026-12-06
authors: [Bowen Jin, Jinsung Yoon, Jiawei Han, Sercan O. Arik]
year: 2024
doi: 10.48550/arXiv.2410.05983
url: https://arxiv.org/abs/2410.05983
tags: [hard-negatives, token-budget, long-context, retrieval-augmented-generation, position-bias, distractibility]
related:
  - "[[Experiment - Context Selection Utility]]"
  - "[[06 - Knowledge & Memory/Context Selection]]"
---

# Long-Context LLMs Meet RAG - Jin et al. 2024

## Citation
Jin, B., Yoon, J., Han, J., & Arik, S. O. (2024). *Long-Context LLMs Meet RAG: Overcoming Challenges for Long Inputs in RAG.* arXiv:2410.05983 (v1, 2024-10-08). Accessed: 2026-12-06. Version read: arXiv v1 full PDF (34 pages). A later peer-reviewed venue is `unverified` here. Authors from Google Cloud AI Research and UIUC.

## Research question
With long-context readers, does retrieving more passages keep helping, and if not, why?

## Method
- Section 3.1: NQ (and other datasets in the appendices) with BM25 and e5 retrievers (Recall@40: 0.73 vs 0.90), readers Gemma-7B-Chat, Gemma-2-9B-Chat, Mistral-Nemo-12B-Instruct and Gemini-1.5-Pro; vary the number of retrieved passages up to each model's limit.
- Section 3.2: relate accuracy to recall@k and precision@k.
- Section 3.3: controlled test with **one gold passage plus a varying number of negatives** drawn from e5, Contriever, BM25 or random sampling.
- Section 4: training-free **retrieval reordering** that places the highest-scored passages at the beginning and end of the context. Sections 5-6: fine-tuning methods (not used here).

## Main findings
- With the strong retriever (e5), accuracy follows an **inverted U** as passages increase: it rises, then declines sharply or plateaus; with BM25 it rises more steadily (Section 3.1, Figure 1).
- Recall rises with k while accuracy falls, attributed to **hard negatives**. Precision alone does not explain it: e5 has higher precision than BM25 yet degrades more (Section 3.2, Figure 2).
- In the controlled test, accuracy declines as hard negatives are added, and **negatives from stronger retrievers hurt more** than BM25 or random ones; Gemini-1.5-Pro is robust to random negatives but not to hard ones (Section 3.3, Figure 3).
- Benchmarks built with random distractors (needle-in-a-haystack, RULER) "may not adequately capture the challenges posed by hard negatives" (Section 3.3).
- Reordering gives negligible gains with few passages and significant, consistent gains with many (Section 4, Figure 4).

## Limitations
- Factoid QA (NQ, PopQA and others); one gold passage in the controlled test.
- Mostly small open models plus Gemini-1.5-Pro; magnitudes are model-dependent.
- Not agent memory: no time, updates or provenance.

## Critical assessment
*Interpretation.* This is the most direct evidence that **a better similarity retriever can make the context worse at large budgets**, because its errors are more convincing. It strengthens the mechanism behind the vault's working argument (similarity is not utility) and implies an optimum budget that differs by retriever, so a single fixed budget may favour one strategy by accident. It also shows position engineering (reordering) is an inexpensive, independent lever that must be held constant or reported as its own factor; otherwise it is confounded with selection.

## Relevance to Elio
- [[Experiment - Context Selection Utility]]: (1) evaluate each strategy at **several budgets** (a budget curve), not one; the risk "the context budget may disadvantage one strategy" is real and measurable this way. (2) Build distractor memories as *retriever-specific hard negatives* (the nearest non-answer memories under the similarity baseline's own embedder), not random filler. (3) Fix the ordering rule across conditions, and optionally add reordering as a factor.
- [[06 - Knowledge & Memory/Context Selection|Context Selection]]: supports including distraction risk and redundancy as selection factors, and stopping before the budget is exhausted.

## Useful quotations or passages
- "the quality of generated output initially improves first, but then subsequently declines as the number of retrieved passages increases" (Abstract)
- "LLMs struggle more with hard negatives from stronger retrievers (e.g., e5) compared to those from weaker retrievers (e.g., BM25) or random sampling" (Section 3.3)

## Related
- [[Lost in the Middle - Liu et al. 2024]]
- [[Distracted by Irrelevant Context - Shi et al. 2023]]
- [[RAG or Long-Context - Li et al. 2024]]
