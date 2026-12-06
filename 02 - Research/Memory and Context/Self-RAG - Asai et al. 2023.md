---
title: "Self-RAG - Asai et al. 2023"
type: literature
status: investigating
created: 2026-12-06
updated: 2026-12-06
authors: [Akari Asai, Zeqiu Wu, Yizhong Wang, Avirup Sil, Hannaneh Hajishirzi]
year: 2023
doi: 10.48550/arXiv.2310.11511
url: https://arxiv.org/abs/2310.11511
tags: [adaptive-retrieval, self-reflection, retrieval-augmented-generation, relevance-judgement, citation]
related:
  - "[[06 - Knowledge & Memory/Context Selection]]"
  - "[[Experiment - Context Selection Utility]]"
---

# Self-RAG - Asai et al. 2023

## Citation
Asai, A., Wu, Z., Wang, Y., Sil, A., & Hajishirzi, H. (2023). *Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection.* arXiv:2310.11511 (v1, 2023-10-17; marked "Preprint"). Accessed: 2026-12-06. Version read: arXiv v1 full PDF. Later peer-reviewed publication is `unverified` here.

## Research question
Can a single LM learn to decide *when* to retrieve, judge whether each retrieved passage is relevant and whether its own output is supported by it, and use those judgements to steer generation?

## Method
The LM is trained to emit **reflection tokens** (Section 3): `Retrieve` (whether to retrieve now), `IsRel` (is the passage relevant), `IsSup` (is the generated segment supported by the passage) and `IsUse` (overall usefulness). A critic model, distilled from GPT-4 judgements (Section 3.2.1), labels training data offline; the generator (Llama 2 7B and 13B) is trained on 150k instances. At inference, retrieval fires when the probability of `Retrieve=Yes` exceeds a threshold, each passage is processed in parallel, and a segment-level beam search ranks candidates by a weighted sum of critique-token probabilities. Tasks: PopQA, TriviaQA, PubHealth, ARC-Challenge, biography generation, ASQA (with citation precision/recall) (Section 4).

## Main findings
- Self-RAG outperforms the paper's baselines, including retrieval-augmented Llama 2-chat and, on several tasks, ChatGPT (Table 2, Section 5.1).
- Ablation: "Retrieve top 1" (always retrieve and use the top passage, as in conventional RAG) "causes a large drop in PopQA and ASQA" relative to relevance-aware selection (Section 5.2, Table 3a).
- Raising the `IsSup` weight raises citation precision but lowers MAUVE fluency (Figure 3b), an explicit trade-off between grounding and fluency.
- The retrieval threshold strongly changes retrieval frequency; the accuracy cost of retrieving less is small on PubHealth and larger on PopQA (Figure 3c), so whether to retrieve is task-dependent.

## Limitations
- Relevance and support judgements are distilled from GPT-4; the paper reports high agreement with humans on a manual assessment but the critic inherits GPT-4's biases.
- Single-turn knowledge tasks over Wikipedia; no persistent memory, timestamps or contradictions.
- The ablation that removes relevance-aware selection is run on 50k-instance models and, for ASQA, on 150 sampled instances (Section 5.2).

## Critical assessment
*Interpretation.* Self-RAG is evidence for two parts of the vault's proposed pipeline: deciding whether retrieval is needed at all, and filtering candidates by a judged relevance/support signal rather than raw retriever rank. It is also a caution: the judge is a model, so "relevance" is whatever the distilled critic learned. That is exactly the risk the vault names ("avoidance of judging retrieval quality solely by the same model that performed retrieval"). Its gains over top-1 retrieval show that rank alone is a weak baseline, which means the Elio experiment should compare against a *relevance-filtered* similarity baseline, not only raw top-k.

## Relevance to Elio
- [[Experiment - Context Selection Utility]]: add an LLM-judged relevance (rerank/filter) baseline. If the objective-sensitive condition is itself LLM-scored, it must beat a generic LLM relevance judge to show that the *objective* adds something beyond reranking.
- [[06 - Knowledge & Memory/Context Selection|Context Selection]]: supports step 5 ("allow additional retrieval if the context is insufficient") and retrieval-on-demand.
- Separation of selector and evaluator: Self-RAG's critic is used both to select and to score support; Elio's design should avoid this coupling in evaluation.

## Useful quotations or passages
- "indiscriminately retrieving and incorporating a fixed number of retrieved passages, regardless of whether retrieval is necessary, or passages are relevant, diminishes LM versatility or can lead to unhelpful response generation" (Abstract)
- "Using the top passages regardless of their relevance (Retrieve top 1) as in conventional RAG approaches causes a large drop in PopQA and ASQA" (Section 5.2)

## Related
- [[REPLUG - Shi et al. 2024]]
- [[RECOMP - Xu et al. 2024]]
