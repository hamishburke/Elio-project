---
title: "RECOMP - Xu et al. 2024"
type: literature
status: investigating
created: 2026-12-06
updated: 2026-12-06
authors: [Fangyuan Xu, Weijia Shi, Eunsol Choi]
year: 2024
doi: 10.48550/arXiv.2310.04408
url: https://arxiv.org/abs/2310.04408
tags: [context-compression, token-budget, selective-augmentation, retrieval-augmented-generation, faithfulness]
related:
  - "[[06 - Knowledge & Memory/Context Selection]]"
  - "[[Experiment - Context Selection Utility]]"
---

# RECOMP - Xu et al. 2024

## Citation
Xu, F., Shi, W., & Choi, E. (2023). *RECOMP: Improving Retrieval-Augmented LMs with Compression and Selective Augmentation.* arXiv:2310.04408 (v1, 2023-10-06). Code: https://github.com/carriex/recomp. Accessed: 2026-12-06. Version read: arXiv v1 full PDF. The file name uses 2024 because the paper is commonly cited as an ICLR 2024 paper; that venue is `unverified` here (the arXiv record lists no venue).

## Research question
Can retrieved documents be compressed into short textual summaries, trained for the downstream LM's end-task performance, so that the reader gets most of the benefit of retrieval at a fraction of the tokens, and can the compressor decide to add nothing?

## Method
Retrieve, Compress, Prepend (Section 2-3). Two compressors:
- **Extractive**: a dual encoder that selects sentences from retrieved documents, trained with a contrastive objective where positive sentences are those that most improve the target LM's likelihood of the gold output.
- **Abstractive**: a T5-large encoder-decoder distilled from GPT-3.5 summaries; for each training example the target is whichever candidate summary (or the empty string) gives the best end-task score. When no summary helps, the target is empty, giving **selective augmentation** (Appendix A.1).
Tasks: language modelling (WikiText-103; GPT-2, GPT2-XL, GPT-J) and open-domain QA (NQ, TriviaQA, HotpotQA; Flan-UL2 20B; transfer to LLaMA-13B in Table 10). Baselines include prepending full documents, BM25/Contriever/DPR sentence selection, off-the-shelf T5 summarisation, and oracle compressors.

## Main findings
- On NQ the abstractive compressor reaches a 5% token compression rate while losing 2 EM points versus prepending all five documents; TQA 5% and 3.7 EM; on multi-hop HotpotQA the extractive compressor works better (11% rate, 2.4 EM loss) (Section 5, Table 2).
- **Oracle compressions beat prepending everything**, "suggesting that removing irrelevant information benefit the model" (Section 5, Table 2).
- The abstractive compressor prepends a summary for only 33% of language-modelling examples (Section 5), and 4-24% of abstractive training targets are empty because retrieval hurt for those inputs (Section 6).
- Manual check (authors, 30 summaries per dataset) finds the trained compressor *less faithful* than GPT-3.5 but more comprehensive; on HotpotQA only 67% faithful (Table 4).
- Transfer to a different reader (LLaMA-13B) is weaker and sometimes no better than baselines (Section 6, Table 10).

## Limitations
- The utility labels need a gold output, like [[REPLUG - Shi et al. 2024]].
- Faithfulness evaluated by the authors on small samples; abstractive compression introduces unsupported content.
- Compressors are tuned to one reader LM; utility is reader-specific.

## Critical assessment
*Interpretation.* Two results matter for Elio. First, the oracle-beats-full result is direct evidence that **the right subset under a small budget can outperform the full set**, which is the premise of the Context Selection Utility experiment. Second, abstractive compression trades tokens for faithfulness, which matters for a system that must preserve provenance: a summary of memories is a new, unsourced claim unless linked back. Selective augmentation ("retrieve nothing") is a condition the vault's design does not yet name.

## Relevance to Elio
- [[Experiment - Context Selection Utility]]: include a *no-memory* condition and allow strategies to use less than the budget; record tokens actually used. If compression is ever a condition, measure faithfulness separately from answer quality.
- [[Provenance and Confidence]]: compressed or summarised memory must remain traceable to its sources.
- [[06 - Knowledge & Memory/Context Selection|Context Selection]]: supports the claim that budgeted selection can beat "more context"; again shows utility training works when gold outputs exist.

## Useful quotations or passages
- "If the retrieved documents are irrelevant to the input or offer no additional information to LM, our compressor can return an empty string, implementing selective augmentation." (Abstract)
- "our abstractive compressors were less faithful compared to the original GPT-3.5, while improving comprehensiveness" (Section 6, Table 4)

## Related
- [[REPLUG - Shi et al. 2024]]
- [[Self-RAG - Asai et al. 2023]]
- [[Lost in the Middle - Liu et al. 2024]]
