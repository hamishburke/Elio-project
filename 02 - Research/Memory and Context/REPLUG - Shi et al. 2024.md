---
title: "REPLUG - Shi et al. 2024"
type: literature
status: investigating
created: 2026-12-06
updated: 2026-12-06
authors: [Weijia Shi, Sewon Min, Michihiro Yasunaga, Minjoon Seo, Rich James, Mike Lewis, Luke Zettlemoyer, Wen-tau Yih]
year: 2024
doi: 10.18653/v1/2024.naacl-long.463
url: https://arxiv.org/abs/2301.12652
tags: [retrieval-augmented-generation, utility-based-retrieval, retriever-training, context-management]
related:
  - "[[06 - Knowledge & Memory/Context Selection]]"
  - "[[Experiment - Context Selection Utility]]"
---

# REPLUG - Shi et al. 2024

## Citation
Shi, W., Min, S., Yasunaga, M., Seo, M., James, R., Lewis, M., Zettlemoyer, L., & Yih, W. (2024). *REPLUG: Retrieval-Augmented Black-Box Language Models.* Proceedings of NAACL 2024 (Volume 1: Long Papers). DOI: 10.18653/v1/2024.naacl-long.463 (DOI from Crossref). Preprint: arXiv:2301.12652 (first posted 2023-01-30; v4, 2023-05-24). Accessed: 2026-12-06. Version read: arXiv v4 full PDF; the NAACL camera-ready was not compared.

## Research question
Can retrieval improve a frozen, API-only language model, and can the retriever be trained using the language model's own output likelihood as the signal of which documents are useful?

## Method
- **REPLUG** (Section 3): retrieve top-k documents with Contriever, prepend each document *separately* to the input, run the LM once per document, and ensemble the output probabilities weighted by retrieval score. This sidesteps the context-window limit.
- **REPLUG LSR** (LM-Supervised Retrieval, Section 4): for each retrieved document d, compute the frozen LM's probability of the gold continuation y given (d, x). Turn these into a distribution Q over documents and train the retriever to minimise KL(P_retriever || Q_LM). Only retriever parameters change; the index is periodically re-embedded (Section 4.4).
- Evaluation (Section 6): language modelling on the Pile (bits per byte) with GPT-2, GPT-3, OPT, BLOOM families; MMLU and open-domain QA (NQ, TriviaQA) with Codex.

## Main findings
- REPLUG improves Codex on MMLU by 4.5% and REPLUG LSR by 5.1% (Table 2). On NQ and TQA, REPLUG LSR improves Codex by 12.0% and 5.0% (Table 3).
- REPLUG LSR "consistently performs better than REPLUG by a large margin" on language modelling (Section 6.1, Table 1); up to 6.3% improvement for GPT-3 175B (Section 1).
- Ensembling random documents does *not* help, so the gain is not just an ensembling effect (Section 7.1, Figure 4); about 10 documents already captures most of the gain.

## Limitations
- The utility signal requires a gold continuation y, available in language modelling and supervised QA but not, in general, for an open-ended agent objective.
- The LM-likelihood signal measures how much a document makes the *reference answer* more likely, which rewards documents containing answer strings; it is not the same as task success on multi-step objectives.
- 2023 models; open-domain QA results trail fully fine-tuned retrieval models (the authors attribute part of this to train/test overlap in NQ, Section 6.3).
- The per-document ensemble means documents never interact in context, so complementarity between memories (A plus B needed together) is not modelled.

## Critical assessment
*Interpretation.* REPLUG LSR is the cleanest published operationalisation of "select by expected downstream contribution": the score for a document is how much it helps the reader produce the right output. This is prior art for the vault's central idea, and it shows the idea *works* when a supervision signal exists. Its constraint is the key design problem for Elio: an agent rarely has the gold answer at retrieval time, so "expected contribution" must be estimated from something else (an objective description, a learned predictor, or post-hoc feedback). The experiment should not claim novelty for the general idea of utility-trained retrieval.

## Relevance to Elio
- [[06 - Knowledge & Memory/Context Selection|Context Selection]]: prior art for "expected contribution to the current objective"; supports the working argument where supervision exists.
- [[Experiment - Context Selection Utility]]: an LM-likelihood utility score (probability of the reference answer given each memory) is a cheap, reproducible way to compute per-memory *oracle utility labels* for a constructed benchmark, as an alternative or complement to human-selected relevant context. It also suggests a non-human oracle condition.
- [[Context Selection]]: the per-document scoring ignores interaction; a budgeted selector needs redundancy and complementarity terms that REPLUG does not have.

## Useful quotations or passages
- "We use a training objective which prefers retrieving documents that improve language model perplexity, while treating the LM as a frozen, black-box scoring function." (Section 1)
- "ensembling random documents leads to worse performance" (Section 7.1)

## Related
- [[RECOMP - Xu et al. 2024]]
- [[Self-RAG - Asai et al. 2023]]
