---
title: "Factual Knowledge Acquisition in Pretraining - Chang et al. 2024"
type: literature
status: investigating
created: "2026-12-10"
updated: "2026-12-10"
authors: [Hoyeon Chang, Jinho Park, Seonghyeon Ye, Sohee Yang, Youngkyung Seo, Du-Seong Chang, Minjoon Seo]
year: 2024
doi:
url: https://arxiv.org/abs/2406.11813
tags: [training-dynamics, forgetting, knowledge-acquisition, path-dependence, continual-learning]
related:
  - "[[02 - Research/Learning and Development/Literature Synthesis - Continual Learning and Parametric Adaptation]]"
  - "[[02 - Research/Learning and Development/Literature Synthesis - Exposure Order and Path Dependence]]"
  - "[[08 - Ideas & Questions/Should Any Persistent Learning Live in Model Weights Rather Than Explicit Memory?]]"
---

# Factual Knowledge Acquisition in Pretraining - Chang et al. 2024

## Citation

Chang, H., Park, J., Ye, S., Yang, S., Seo, Y., Chang, D.-S., & Seo, M. (2024). *How Do Large Language Models Acquire Factual Knowledge During Pretraining?* Advances in Neural Information Processing Systems 37 (NeurIPS 2024). arXiv:2406.11813. https://arxiv.org/abs/2406.11813.

Accessed: 2026-12-10. Version read: arXiv v3 HTML (2024-11-12), first ~100K characters via a summarising fetch. Appendix H (effect of previous encounter count) was in the unread remainder and is `unverified`. NeurIPS venue from the proceedings listing in search results.

## Research question

How do LLMs acquire and retain factual knowledge during pretraining, and how do model scale, training stage, batch size and the pattern of exposures (single, duplicated, paraphrased) affect it?

## Method

- **Models (§3):** OLMo-1B and OLMo-7B intermediate checkpoints, training resumed with their original optimiser states at early, mid and late pretraining stages.
- **Injected knowledge (§3):** a *Fictional Knowledge* dataset of 120 invented entity descriptions with 1,800 cloze probes at three depths: memorisation, semantic generalisation (paraphrase) and compositional generalisation.
- **Schedules:** inject once; inject the same passage 10 times every 100 steps (duplication); inject 10 different paraphrases every 100 steps.
- **Metrics:** log-probability of probe targets over steps; effectivity (immediate gain), retainability (fraction of gain kept after *t* steps), decay constant.

## Main findings

- Knowledge is acquired by small probability increments at each exposure, followed by forgetting that dilutes the gain (abstract, §4.1, Fig. 2).
- Forgetting follows a power law in training steps since the last exposure (§4.3, Fig. 4).
- More pretraining data (later checkpoints) did not improve acquisition effectivity; larger models did (§4.2, Fig. 3).
- Duplicated exposure gives larger immediate gains but faster forgetting than paraphrased exposure (§4.1, §4.3, Table 2).
- Larger batch size improves robustness to forgetting (§4.3, Fig. 5).
- Facts must recur within a "learnability threshold" interval to accumulate; rarer facts may never be retained, which the authors use to explain long-tail difficulty and the benefit of deduplication (§4.4). The threshold is an estimate (footnote 7).

## Limitations

- Fictional single-entity facts; no evaluation of generated text (Appendix A).
- Very early pretraining not analysed; batch size and learning rate varied only coarsely (Appendix A).
- Facts, not interpretive frameworks or values; one model family.

## Critical assessment

*Interpretation (mine).* For parametric learning, this is evidence *against* strong primacy: what sticks is governed by recency of last exposure and frequency of recurrence, not by what came first. A single early encounter is largely diluted by later training. If Elio ever learns in weights, early exposures would leave durable traces only if they are revisited or shape *how* later data is learned. This paper does not test the second route. [[Curriculum Learning - Bengio et al. 2009]] gives some evidence that ordering can change which solution is reached.

## Relevance to Elio

- Bears on the parametric arm of the path-dependence question and on [[08 - Ideas & Questions/Should Any Persistent Learning Live in Model Weights Rather Than Explicit Memory?]]: parametric memory of single exposures is lossy and recency-dominated.
- Gives a contrast case for [[03 - Experiments/Intellectual Development/Experiment - Exposure Order and Interpretation]]: an explicit-memory agent can retain an early interpretation verbatim, so its order effects could be *more* durable than a weight-trained model's. That is a hypothesis, not a finding.

## Useful quotations or passages

- "progressively increasing the probability of factual knowledge presented in the pretraining data at each step" (abstract).
- "There is a power-law relationship between training steps and forgetting of acquired factual knowledge" (§5).

## Related

- [[02 - Research/Learning and Development/Literature Synthesis - Exposure Order and Path Dependence]]
- [[Loss of Plasticity - Dohare et al. 2024]]
