---
title: "Factual Knowledge Acquisition in Pretraining - Chang et al. 2024"
type: literature
status: investigating
created: "2026-12-10"
updated: "2026-12-11"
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

Accessed: 2026-12-10. Version read: arXiv v3 HTML (2024-11-12), first ~100K characters via a summarising fetch; re-checked 2026-12-11 against the full arXiv v3 PDF text for the claim-verification table. Appendix H (effect of previous encounter count) is not relied on here. NeurIPS venue from the proceedings listing in search results.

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
- Duplicated exposure gives larger immediate gains but faster forgetting than paraphrased exposure, ending at a similar level of improvement by the end of training (§4.1, §4.3, Table 2).
- Larger batch size improves robustness to forgetting (§4.3, Fig. 5).
- Facts must recur within a "learnability threshold" interval to accumulate; rarer facts may never be retained, which the authors use to explain long-tail difficulty and the benefit of deduplication (§4.4). The threshold is an estimate (footnote 7).

## Claim verification

Checked on 2026-12-11 against the arXiv v3 PDF (text extracted with `pdftotext`).

| Claim ID | Claim | Locator | Verbatim passage | Support | Direction |
|---|---|---|---|---|---|
| C1 | Knowledge is acquired by small probability increases at each exposure, diluted by subsequent forgetting. | Abstract | "factual knowledge acquisition in LLM pretraining occurs by progressively increasing the probability of factual knowledge presented in the pretraining data at each step. However, this increase is diluted by subsequent forgetting." | supports | not_directional |
| C2 | Pretraining on more data gave no significant improvement in acquiring and keeping factual knowledge. | Abstract | "pretraining on more data shows no significant improvement in the model’s capability to acquire and maintain factual knowledge" | supports | null_effect |
| C3 | Effectivity is greater in the larger model than in the smaller one. | §1 | "the effectivity is greater in the 7B model than in the 1B model" | supports | positive |
| C4 | Forgetting follows a power law in training steps, and duplicated training data is forgotten faster. | Abstract | "there is a power-law relationship between training steps and forgetting of memorization and generalization of factual knowledge, and LLMs trained with duplicated training data exhibit faster forgetting" | supports | negative |
| C5 | Under duplicated injection the model shows a larger log-probability gain at all acquisition depths but forgets faster, ending at a similar level of improvement to paraphrased injection by the end of training. | §4.1 | "Third, when the model is updated with the duplication injection scenario, the model shows a larger improvement of log probability in all acquisition depths, but also the forgetting is faster, eventually resulting in a similar level of improvement at the end of the training (t = 2000) compared to the paraphrase injection scenario." | supports | mixed |
| C6 | Larger batch sizes make models more robust to forgetting. | Abstract | "training LLMs with larger batch sizes can enhance the models’ robustness to forgetting" | supports | positive |
| C7 | The authors hypothesise a learnability threshold: knowledge met at intervals longer than it is not acquired. | §4.4 | "there is a learnability threshold, a threshold of the interval where the model fails to acquire knowledge of which its encounter interval is longer than the threshold" | supports | not_directional |
| C8 | The authors caution that their theoretical threshold may not equal the estimated x-intercepts in Fig. 5, because the threshold is estimated from a controlled knowledge-injection experiment. | Footnote 7 (to the learnability threshold, §4.4) | "This theoretical threshold may not be equal to the estimated x-intercepts presented in Figure 5, as we estimate the threshold based on the controlled experiment of injecting factual knowledge." | supports | not_directional |
| C9 | Five cloze probes for each of three acquisition depths per injected knowledge give 1,800 probes in total. | §3 | "Following this intuition, we carefully design five probes for each of the three different acquisition depths for each injected knowledge, resulting in 1,800 probes in total. Each probe is structured as a cloze task" | supports | not_directional |

*Blind check (2026-12-11).* An independent judge, shown only each claim and its verbatim passage, re-checked every row in a second pass after the first pass's disagreements were fixed by lengthening passages or narrowing claims. It agreed on support for every row; two direction labels were changed to the judge's.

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
