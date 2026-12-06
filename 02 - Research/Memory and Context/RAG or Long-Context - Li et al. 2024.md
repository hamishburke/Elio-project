---
title: "RAG or Long-Context - Li et al. 2024"
type: literature
status: investigating
created: 2026-12-06
updated: 2026-12-06
authors: [Zhuowan Li, Cheng Li, Mingyang Zhang, Qiaozhu Mei, Michael Bendersky]
year: 2024
doi: 10.18653/v1/2024.emnlp-industry.66
url: https://arxiv.org/abs/2407.16833
tags: [long-context, retrieval-augmented-generation, token-budget, routing, evaluation-confound]
related:
  - "[[Experiment - Context Selection Utility]]"
  - "[[06 - Knowledge & Memory/Context Selection]]"
---

# RAG or Long-Context - Li et al. 2024

## Citation
Li, Z., Li, C., Zhang, M., Mei, Q., & Bendersky, M. (2024). *Retrieval Augmented Generation or Long-Context LLMs? A Comprehensive Study and Hybrid Approach.* Proceedings of EMNLP 2024: Industry Track. DOI: 10.18653/v1/2024.emnlp-industry.66 (DOI from Crossref). Preprint: arXiv:2407.16833 (v2, 2024-10-17). Accessed: 2026-12-06. Version read: arXiv v2 full PDF.

## Research question
When a model can read the whole context, is retrieval still better, and can a model decide per query whether retrieval suffices?

## Method
Nine datasets from LongBench and InfiniteBench (NarrativeQA, Qasper, MultiFieldQA, HotpotQA, 2WikiMultihopQA, MuSiQue, QMSum, En.QA, En.MC) (Section 3.1). Models: Gemini-1.5-Pro, GPT-4o (2024-05-13), GPT-3.5-Turbo (0125) (Section 3.2). RAG: 300-word chunks, top-5 by cosine similarity (Contriever; Dragon in Table 2), ordered by similarity. Long-context (LC): the entire context, truncated to the model's window. Both prompted to answer "based only on the provided passage" to limit parametric leakage. **Self-Route** (Section 4): the model first answers with RAG chunks or declares the query unanswerable; unanswerable queries are routed to LC.

## Main findings
- **LC beats RAG on average for all three models**: by 7.6% (Gemini-1.5-Pro), 13.1% (GPT-4o) and 3.6% (GPT-3.5-Turbo) (Section 3.3, Table 1). The exception is when context far exceeds the window (GPT-3.5-Turbo on the 147k-word InfiniteBench sets), where RAG wins.
- LC and RAG give identical predictions for over 60% of queries (Section 1). Self-Route keeps performance near LC while cutting cost by 65% (Gemini-1.5-Pro) and 39% (GPT-4o) (Section 1, Section 4).
- RAG failure analysis (Section 4.1, Figure 4): (A) multi-step queries whose later retrieval depends on earlier answers, (B) general queries, (C) long complex queries, (D) **implicit queries** needing understanding of the whole context.
- **Synthetic-benchmark artefacts** (Section 5.4, Table 3): on a passkey needle test RAG beats LC (80.34% vs 65.25%), but rephrasing the query as "special token hidden inside the texts" drops RAG to 4.58% while LC stays near 69%. The comparison "highly subjects to artifacts in dataset construction".

## Limitations
- Document QA and summarisation, not agent memory over time; no updates or contradictions.
- RAG baseline is plain top-5 similarity; stronger retrieval (reranking, query rewriting, iterative retrieval) is not tested, so the gap is an upper estimate of LC's advantage over *good* RAG.
- Industry-track paper by Google authors evaluating a Google model among others.
- 2024 models.

## Critical assessment
*Interpretation.* This is the strongest published counter-evidence to a naive version of the vault's working argument. If the full history fits in the window, simply including everything beat similarity retrieval for strong models, so selection under a budget is mainly a *cost* trade-off there, not an accuracy win. The vault's argument is better framed as: when the history exceeds the budget (or cost matters), what selection policy loses least relative to full context? The failure taxonomy is also useful: categories (A), (B) and (D) are exactly where a query-similarity retriever misses the needed memory, which is the regime where objective-sensitive selection is hypothesised to help. The synthetic-artefact result warns that a hand-built benchmark can decide the winner through how queries are phrased relative to evidence.

## Relevance to Elio
- [[Experiment - Context Selection Utility]]: include a **full-context condition** wherever the corpus fits the reader's window (as an upper reference alongside the oracle), and report the budget at which each selection strategy matches it. Tag test items by Li et al.'s failure categories, and pre-register how question wording relates to evidence wording, so the benchmark does not build in a similarity advantage or disadvantage.
- [[06 - Knowledge & Memory/Context Selection|Context Selection]]: challenges the implied claim that selection is needed for quality; supports it for cost and for histories larger than the window. Self-Route also supports step 5 (escalate when context is insufficient).

## Useful quotations or passages
- "when resourced sufficiently, LC consistently outperforms RAG in terms of average performance. However, RAG's significantly lower cost remains a distinct advantage." (Abstract)
- "the evaluation highly subjects to artifacts in dataset construction, showing limitation of synthetic testing" (Section 5.4)

## Related
- [[Long-Context LLMs Meet RAG - Jin et al. 2024]]
- [[Lost in the Middle - Liu et al. 2024]]
- [[LongMemEval - Wu et al. 2025]]
