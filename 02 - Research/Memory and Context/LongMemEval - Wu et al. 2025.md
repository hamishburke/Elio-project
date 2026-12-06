---
title: "LongMemEval - Wu et al. 2025"
type: literature
status: investigating
created: 2026-12-06
updated: 2026-12-06
authors: [Di Wu, Hongwei Wang, Wenhao Yu, Yuwei Zhang, Kai-Wei Chang, Dong Yu]
year: 2025
doi: 10.48550/arXiv.2410.10813
url: https://arxiv.org/abs/2410.10813
tags: [benchmark, long-term-memory, knowledge-update, temporal-reasoning, abstention, retrieval-augmented-generation]
related:
  - "[[Experiment - Context Selection Utility]]"
  - "[[06 - Knowledge & Memory/Context Selection]]"
  - "[[Temporal Knowledge]]"
---

# LongMemEval - Wu et al. 2025

## Citation
Wu, D., Wang, H., Yu, W., Zhang, Y., Chang, K.-W., & Yu, D. (2025). *LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory.* ICLR 2025. arXiv:2410.10813 (v2, 2025-03-04; header "Published as a conference paper at ICLR 2025"). Benchmark and code: https://github.com/xiaowu0162/LongMemEval. Accessed: 2026-12-06. Version read: arXiv v2 full PDF.

## Research question
How well do chat assistants with memory, and long-context LLMs, remember and use information from long, evolving user-assistant histories; and which design choices in indexing, retrieval and reading matter?

## Method
- **Benchmark** (Section 3): 500 manually created questions covering five abilities: information extraction, multi-session reasoning, **knowledge updates** (recognising that user information changed), **temporal reasoning** (including timestamp metadata), and **abstention** (answering "I don't know" for never-mentioned information). Seven question types (Figure 1). Evidence statements are embedded in task-oriented sessions, often mentioned incidentally, and placed at varied positions; evidence can span up to six sessions (Section 3.2).
- **History compilation**: evidence sessions are inserted among unrelated filler sessions (simulated non-conflicting sessions plus ShareGPT/UltraChat) with plausible timestamps. Standard settings: **LongMemEval_S (about 115k tokens per question)** and **LongMemEval_M (500 sessions, about 1.5M tokens)**; length is freely extensible (Section 3.2).
- **Scoring**: a prompt-engineered GPT-4o judge with per-type prompts; meta-evaluated against expert judgements on 30 questions per type, at 90% or higher agreement in all settings, with some deviation on preference and abstention questions (Appendix, Table 6).
- **Design study** (Sections 4-5): indexing/retrieval/reading framed as four control points (value granularity, key, query, reading strategy). Readers GPT-4o, Llama 3.1 70B and 8B; retriever Stella V5 1.5B. Retrieved items are always sorted by timestamp before reading (Section 5.1).

## Main findings
- Long-context LLMs reading the whole ~115k-token history show a **30% to 60% drop** versus reading only the evidence sessions (oracle) (Section 3.4, Figure 3b). Commercial assistants (ChatGPT, Coze; evaluated August 2024) dropped substantially even on histories about 10x shorter; ChatGPT "tended to overwrite crucial information", Coze missed indirectly provided information (Section 3.4).
- Storing **rounds rather than whole sessions** helps; compressing to extracted facts or summaries hurts overall through information loss but helps multi-session reasoning (Section 5.2, Figure 5).
- Expanding index keys with extracted user facts improves recall@k by 9.4% and QA accuracy by 5.4% (Section 1, Section 5.3, Table 3).
- **Time-aware indexing and query expansion** improves temporal-reasoning recall by 6.8% to 11.3% with a strong LLM doing the expansion (Section 5.4, Table 4).
- **Reading matters even with perfect retrieval**: with oracle retrieval, the reading strategy (Chain-of-Note, JSON formatting) changes GPT-4o accuracy by up to 10 absolute points (Section 5.5, Figure 6).

## Limitations
- Filler sessions are chosen to be non-conflicting; the benchmark is a structured needle-in-a-haystack. Apart from knowledge-update items, it contains few near-miss distractors that a similarity retriever would confuse with evidence.
- Questions are user-centric personal facts; not tasks where the relevant memory is semantically *dissimilar* to the query.
- Judge is GPT-4o; agreement is high but measured on outputs from only two generator models.
- Commercial-system results reflect August 2024 behaviour.

## Critical assessment
*Interpretation.* LongMemEval is the best existing benchmark for Elio's purpose. It already contains knowledge-update, temporal and abstention categories, it is length-extensible (so a fixed context budget really does force selection), and it has oracle evidence annotations, which give a ready upper-bound condition. Two of its findings matter directly for the experiment's design. First, reading strategy can move results as much as retrieval strategy, so the reader prompt must be frozen across conditions. Second, the authors' choice to sort retrieved items by timestamp is a reasonable, published way to make ordering independent of the retrieval strategy, which addresses the position confound from [[Lost in the Middle - Liu et al. 2024]]. Its weakness for the vault's hypothesis is that the evidence is usually lexically related to the question, so it may under-represent the "old, indirect or semantically dissimilar" cases the hypothesis predicts objective-sensitive selection wins on.

## Relevance to Elio
- [[Experiment - Context Selection Utility]]: recommended primary external benchmark (LongMemEval_S or a custom length with a budget well below it), supplemented by a small Elio-specific set of semantically indirect items. Reuse its oracle-evidence condition, its abstention category, and its judge prompts (with a human spot-check). Report per-category results, since strategies may trade off between knowledge-update and multi-session categories.
- [[Temporal Knowledge]]: evidence that explicitly timestamping facts and using time in the query improves retrieval; knowledge updates are an established, measurable category.
- [[Memory Consolidation and Revision]]: fact extraction helps aggregation but loses detail; consolidation is not free.

## Useful quotations or passages
- "Naive time-agnostic memory designs perform poorly on temporal reasoning questions." (Section 1)
- "even with perfect retrieval, a suboptimal reading strategy results in up to a 10-point absolute performance drop" (Section 5.5)
- "the retrieved items are always sorted by their timestamp to help the reader model maintain temporal consistency" (Section 5.1)

## Related
- [[LoCoMo - Maharana et al. 2024]]
- [[MemoryAgentBench - Hu et al. 2025]]
- [[MemConflict - Tao et al. 2026]]
- [[Zep - Rasmussen et al. 2025]]
