---
title: "Serial Position Effects - Guo and Vosoughi 2025"
type: literature
status: investigating
created: "2026-12-10"
updated: "2026-12-10"
authors: [Xiaobo Guo, Soroush Vosoughi]
year: 2025
doi: 10.18653/v1/2025.findings-acl.52
url: https://aclanthology.org/2025.findings-acl.52/
tags: [order-effects, primacy, recency, position-bias, path-dependence]
related:
  - "[[03 - Experiments/Intellectual Development/Experiment - Exposure Order and Interpretation]]"
  - "[[02 - Research/Learning and Development/Literature Synthesis - Exposure Order and Path Dependence]]"
---

# Serial Position Effects - Guo and Vosoughi 2025

## Citation

Guo, X., & Vosoughi, S. (2025). *Serial Position Effects of Large Language Models.* Findings of the Association for Computational Linguistics: ACL 2025, pp. 927–953. https://doi.org/10.18653/v1/2025.findings-acl.52. Preprint: arXiv:2406.15981 (2024-06-23).

Accessed: 2026-12-10. Version read: arXiv v1 HTML (2024), via a summarising fetch. Venue and pages confirmed from the ACL Anthology BibTeX. The published version was not compared with v1; figures may differ.

## Research question

Do LLMs show human-like serial position effects (primacy, recency) when the same content is presented in different orders, and can prompting reduce them?

## Method

- **Tasks (§3.1):** label-shuffled classification (Banking77, GoEmotions, MASSIVE, TACRED, RE-TACRED; 3,000 test samples each) and multi-article summarisation of shuffled CNN articles (5, 10 or 20 articles).
- **Models (§3):** GPT-3.5-Turbo (three snapshots), GPT-4-0125-preview, Llama 2 chat (7B/13B/70B), SOLAR variants, T5 and Flan-T5 (3B/11B).
- **Measure (§4):** a primacy, recency or middle effect is flagged when the first, last or middle third of positions receives more than 40% of predictions (classification) or of the BERTScore-based attention (summarisation); magnitude as Jensen–Shannon divergence or mean absolute deviation. The 40% threshold is empirical (§8.1).
- **Mitigations (§6):** six position-instruction prompts and chain-of-thought.

## Main findings

- Serial position effects are widespread but vary in intensity (abstract). Primacy is the most common: 73 of 104 model-task instances (§5, Fig. 3).
- Recency appears more in summarisation of few articles; with 20 articles it becomes too weak to detect (§5).
- GPT-4-0125-preview showed no effect on label shuffling but did on summarisation (§5).
- No significant difference between encoder-decoder and decoder-only models (abstract).
- Position-instruction prompts change the effect inconsistently, sometimes in the wrong direction; clustering shows the model matters more than the prompt (ARI 0.18–0.39 by model versus about 0 by prompt; §6.1, Table 2).
- Chain-of-thought reduced but did not eliminate the effect for most models (§6.2, Table 3).

## Limitations

- Empirical thresholds sometimes misclassify (§8.1); English only (§8.2); results may depend on prompt design (§8.3).
- Positions are list items in one prompt, not extended exposure to coherent bodies of thought.
- Model snapshots are now dated.

## Critical assessment

*Interpretation (mine).* Primacy is the modal in-context position effect across many models, which gives a prior for Elio's experiment: when two frameworks are presented within one context, the first may be over-weighted. But "position effect" here means differential use of items in a single prompt; it says nothing about whether the over-weighted item changes how later items are *interpreted*. The weak, model-specific mitigations are a warning that instructing an agent to "weigh both equally" is unlikely to remove an order effect.

## Relevance to Elio

- Gives a baseline expectation (primacy more common than recency, model-dependent) for the in-context arm of [[03 - Experiments/Intellectual Development/Experiment - Exposure Order and Interpretation]].
- Contrasts with [[Evidence Integration and Order Effects - Kawada and Kellis 2026]], which measures recency weighting for sequential evidence messages: the direction of order effects depends on task and format.
- Relates to [[02 - Research/Memory and Context/Lost in the Middle - Liu et al. 2024]].

## Useful quotations or passages

- "the primacy effect is the most common across all models and tasks, appearing in 73 out of 104 instances" (§5).
- "the observed SPE could potentially be influenced by the specific designs used" (§8.3).

## Related

- [[02 - Research/Learning and Development/Literature Synthesis - Exposure Order and Path Dependence]]
- [[Premise Order Effects in Reasoning - Chen et al. 2024]]
