---
title: "Lost in the Middle - Liu et al. 2024"
type: literature
status: investigating
created: 2026-12-06
updated: 2026-12-06
authors: [Nelson F. Liu, Kevin Lin, John Hewitt, Ashwin Paranjape, Michele Bevilacqua, Fabio Petroni, Percy Liang]
year: 2024
doi: 10.1162/tacl_a_00638
url: https://arxiv.org/abs/2307.03172
tags: [long-context, position-bias, retrieval-augmented-generation, context-management, evaluation-confound]
related:
  - "[[06 - Knowledge & Memory/Context Selection]]"
  - "[[Experiment - Context Selection Utility]]"
---

# Lost in the Middle - Liu et al. 2024

## Citation
Liu, N. F., Lin, K., Hewitt, J., Paranjape, A., Bevilacqua, M., Petroni, F., & Liang, P. (2024). *Lost in the Middle: How Language Models Use Long Contexts.* Transactions of the Association for Computational Linguistics, 12. DOI: 10.1162/tacl_a_00638. Preprint: arXiv:2307.03172 (v3, 2023-11-20). Accessed: 2026-12-06. Version read: arXiv v3 full PDF (the version the arXiv page states was accepted to TACL). Code and data released by the authors.

## Research question
How well do language models use information in long input contexts, and does performance depend on *where* in the context the relevant information sits?

## Method
Two controlled tasks (Sections 2-3):
- **Multi-document QA** on NaturalQuestions-Open: exactly one Wikipedia paragraph contains the answer, plus k-1 distractor passages retrieved by Contriever (MS-MARCO fine-tuned) that do not contain an annotated answer. The number of documents (10, 20, 30) controls context length; reordering controls the position of the answer document. Metric: whether any gold answer string appears in the output.
- **Synthetic key-value retrieval** over JSON (75, 140, 300 pairs; roughly 4K, 8K, 16K tokens).
Models: MPT-30B-Instruct, LongChat-13B (16K), GPT-3.5-Turbo (4K and 16K, 0613), Claude-1.3 (8K and 100K); GPT-4 on a 500-example subset (Appendix D). Section 4 varies architecture (encoder-decoder Flan-T5/UL2), query-aware contextualization and instruction tuning. Section 5 is an open-domain QA case study varying the number of retrieved documents k.

## Main findings
- Accuracy follows a **U-shaped curve over the position of the relevant document**: highest at the start (primacy) or end (recency), lowest in the middle (Section 2.3, Figure 5).
- For GPT-3.5-Turbo, worst-case (middle) accuracy with 20 or 30 documents falls **below its closed-book accuracy of 56.1%** (Section 2.3; Table 1). Table 1 oracle accuracy (answer document alone) is 88.3% for GPT-3.5-Turbo, so the gap between "right document present, badly placed" and "right document alone" is large.
- Extended-context variants perform nearly identically to their shorter counterparts when the input fits both (Section 2.3).
- Query-aware contextualization (query before and after the data) gives near-perfect key-value retrieval but "minimally changes trends in multi-document QA" (Section 4.2).
- Open-domain case study: reader accuracy **saturates long before retriever recall**; going from 20 to 50 retrieved documents gains only about 1.5 points (GPT-3.5-Turbo) and about 1 point (Claude-1.3) (Section 5, Figure 11). The authors suggest reranking relevant material towards the start and ranked-list truncation.

## Limitations
- Models are 2023-generation; later long-context models may show a flatter curve. This note does not establish whether the effect persists for current models (see [[Long-Context LLMs Meet RAG - Jin et al. 2024]] for a later, related result).
- One relevant document per question; real memory tasks often need several pieces combined.
- Distractors are retrieval-hard negatives ordered by decreasing relevance. With random distractors (Appendix B) absolute accuracy is higher but models "still struggle to reason over their entire input context"; randomising distractor order gives the same trends (Section 2.1, footnote 4; Appendix C). The setting remains QA over Wikipedia.
- Substring-match accuracy can reward verbose answers.

## Critical assessment
*Interpretation.* This is the clearest evidence that **what is selected and where it is placed are confounded**. Any comparison of retrieval strategies at a fixed budget will also differ in where each strategy's useful memory ends up in the prompt, because each strategy orders its output differently. If the objective-sensitive condition happens to put its best item first while the similarity condition buries it among near-duplicates, part of the measured "selection" effect is a position effect. The saturation result also argues against assuming that a larger budget is a neutral upper bound.

## Relevance to Elio
- [[Experiment - Context Selection Utility]]: position must be controlled. Options: a fixed ordering rule applied identically across conditions (for example, score-descending), or randomised order with several permutations per item, reporting best/worst-case spread as the paper recommends (Section 1).
- [[06 - Knowledge & Memory/Context Selection|Context Selection]]: supports including "risk of distracting or biasing the model" as a selection factor; adding a relevant-but-buried item can be worse than omitting context entirely.
- [[Context Selection]]: placement belongs in the context-construction step, not only ranking.
- Supports the vault's view that more context is not automatically better; it does not by itself show that objective-sensitive scoring beats similarity.

## Useful quotations or passages
- "performance can degrade significantly when changing the position of relevant information" (Abstract).
- "model performance saturates long before retriever recall saturates" (Section 1).
- To claim robust long-context use, "it is necessary to show that its performance is minimally affected by the position of the relevant information" (Section 1).

## Related
- [[Distracted by Irrelevant Context - Shi et al. 2023]]
- [[Long-Context LLMs Meet RAG - Jin et al. 2024]]
- [[RAG or Long-Context - Li et al. 2024]]
- [[Context Engine]]
