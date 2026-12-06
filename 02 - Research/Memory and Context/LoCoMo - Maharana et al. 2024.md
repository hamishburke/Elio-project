---
title: "LoCoMo - Maharana et al. 2024"
type: literature
status: investigating
created: 2026-12-06
updated: 2026-12-06
authors: [Adyasha Maharana, Dong-Ho Lee, Sergey Tulyakov, Mohit Bansal, Francesco Barbieri, Yuwei Fang]
year: 2024
doi: 10.18653/v1/2024.acl-long.747
url: https://arxiv.org/abs/2402.17753
tags: [benchmark, long-term-memory, conversational-memory, temporal-reasoning, retrieval-augmented-generation]
related:
  - "[[Experiment - Context Selection Utility]]"
  - "[[Temporal Knowledge]]"
---

# LoCoMo - Maharana et al. 2024

## Citation
Maharana, A., Lee, D.-H., Tulyakov, S., Bansal, M., Barbieri, F., & Fang, Y. (2024). *Evaluating Very Long-Term Conversational Memory of LLM Agents.* Proceedings of the 62nd Annual Meeting of the ACL (Volume 1: Long Papers). DOI: 10.18653/v1/2024.acl-long.747 (DOI from Crossref). Preprint: arXiv:2402.17753 (v1, 2024-02-27). Project: https://snap-research.github.io/locomo. Accessed: 2026-12-06. Version read: arXiv v1 full PDF; the ACL camera-ready was not compared.

## Research question
How well do LLMs, long-context LLMs and RAG systems remember and reason over very long multi-session conversations, beyond the five-session horizon of earlier datasets?

## Method
A machine-human pipeline (Section 3): two LLM agents with personas and a **temporal event graph** of causally linked life events converse across sessions, using a Generative-Agents-style reflect-and-respond memory, with image sharing. Human annotators then edit for long-range consistency; they edited about 15% of turns (Section 3.4). Result: **50 conversations, about 300 turns and 9K tokens on average, up to 35 sessions** (Section 1, Table 1). Tasks (Section 4): QA in five categories (single-hop, multi-hop, temporal, open-domain knowledge, **adversarial/unanswerable**), scored by normalised token F1; event-graph summarisation; multimodal dialogue generation. Baselines (Section 5): Mistral-7B, Llama-2-70B-chat, gpt-3.5-turbo, gpt-4-turbo with truncated contexts; gpt-3.5-turbo-16k as long-context; RAG with the DRAGON retriever over raw dialogue, extracted "observations" (assertions about speakers) or session summaries, with gpt-3.5-turbo-16k as reader.

## Main findings
- Best base model (gpt-4-turbo) scores 32.4 overall QA F1 versus a human score of 87.9 (Section 6.1, Table 2).
- The long-context model's adversarial-question score drops to 2.1%, versus 22.1% (Llama-2-Chat) and 70.2% (gpt-4-turbo with 4K context) (Section 6.1). Long contexts made models hallucinate answers to unanswerable questions.
- **RAG over extracted observations beats RAG over raw logs** by about 5% with top-5 retrieval, and the gain "falters with an increase in the number of retrieved observations" (Section 6.1, Table 3). Session summaries did not help despite high recall, attributed to information loss.
- Temporal reasoning and open-domain questions are hardest; open-domain performance *degrades* under RAG, attributed to improper retrieved context (Section 6.1).

## Limitations
- Dialogues are LLM-generated then human-edited; the authors state they "may not fully reflect the nuances of real-world online conversations" (Limitations).
- Token-F1 struggles with verbose LLM answers (Limitations). Later work, including [[Mem0 - Chhikara et al. 2025]], switched to LLM-judge scoring, which makes cross-paper numbers hard to compare.
- At about 9K tokens per conversation, the whole history fits in many current context windows, so LoCoMo no longer forces selection under a budget unless the budget is imposed artificially.
- No explicit knowledge-update or contradiction category; temporal questions concern *when* things happened, not which value is *currently* valid.
- Whether all 50 conversations are publicly released is `unverified` here.

## Critical assessment
*Interpretation.* LoCoMo is the de facto benchmark for commercial memory systems, so reusing it gives comparability. But for the Elio experiment it is weak: the histories are short enough to fit in context, and it does not test the cases where objective-sensitive selection should matter (old, indirect, superseded information). Its most useful findings are about *representation* (extracted observations beat raw turns; summaries lose information) and about *budget* (more retrieved observations can hurt), plus the adversarial result showing that more context can increase false answering.

## Relevance to Elio
- [[Experiment - Context Selection Utility]]: usable as a secondary, comparability benchmark with an imposed budget well below the conversation length; not sufficient as the primary test. Include an unanswerable/abstention category, since context volume affects it strongly.
- [[Memory Consolidation and Revision]]: evidence that converting episodes into assertions can help retrieval, and that summarisation loses answer-relevant detail.
- [[Temporal Knowledge]]: temporal reasoning was the weakest category, but LoCoMo does not test temporal *validity*.

## Useful quotations or passages
- "it is important to reduce the signal-to-noise (SNR) ratio in retrieved contexts for models to utilize the context accurately" (Section 6.1; the authors evidently mean increasing the signal-to-noise ratio).
- "LLMs can be easily misled into generating hallucinations when they are subjected to long contexts" (Section 6.1).

## Related
- [[LongMemEval - Wu et al. 2025]]
- [[Generative Agents - Park et al. 2023]]
- [[Mem0 - Chhikara et al. 2025]]
