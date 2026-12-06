---
title: Sycophancy Training Origins - Yang et al. 2026
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-06"
authors: [Chao Péter Yang, Catherine Zehr, Pranav Bijith, Brandon Fain]
year: 2026
doi: 
url: https://arxiv.org/abs/2611.10045
tags: [sycophancy, pretraining, sft, preference-alignment, rlhf]
related:
  - "[[Belief Formation and Revision]]" ["[[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]"]
---

# Sycophancy Training Origins - Yang et al. 2026

## Citation
Yang, C. P., Zehr, C., Bijith, P., Fain, B. 2026. "Don't Blame The Preferences: Examining The Emergence of Sycophancy in LLM Training." arXiv:2611.10045. https://arxiv.org/abs/2611.10045. Accessed: 2026-12-05. Version: preprint (arXiv v2, 10 Nov 2026). Not peer reviewed.

Note: Compiled from a delegated literature harvest on 2026-12-05.

Verification status (2026-12-06): checked against the full text of arXiv:2611.10045v2 (PDF, 10 Nov 2026): abstract, Table 1, footnote 1, §4.2 headings and the Limitations/Conclusion paragraphs. All recorded numbers match Table 1 exactly. Additions: the benchmarks are named, the mechanistic/training-data analysis (omitted by the harvest) is summarised, and the critical assessment's reading of the SycEval row is qualified (it holds for SmolLM3, not OLMo 3). Not checked in detail: the representation-extraction and steering method (§3.2, §4.2) and the appendix tables.

## Research question
Is preference alignment (RLHF/DPO) the primary cause of sycophancy, or is sycophancy largely established earlier, during pre-training and SFT?

## Method
Three open models with open training recipes (SmolLM3 3B, OLMo 3 7B, Tülu 3 8B) across three benchmarks — SycEval (overall regressive rate), Perez et al. opinion suites (mean of three sub-suites) and ELEPHANT social sycophancy (mean of four metrics) — comparing base, SFT, preference-aligned (APO for SmolLM3, DPO for OLMo and Tülu) and final checkpoints; for OLMo 3 and Tülu 3 the final checkpoint follows an additional RLVR stage (Table 1 caption). Some measurements use OpenAI LLM judges (GPT-5.4 mini, GPT-4o-mini, GPT-4o, GPT-4.1-mini); base-model scores use coherent responses only (Limitations). A mechanistic arm extracts a single-layer sycophancy representation, validates it by steering, and scores the training data of every stage against it (abstract; §4.2). Confirmed against v2.

## Main findings
Preference alignment is not the primary cause of sycophancy: sycophancy is largely established by the end of pre-training and SFT, and preference alignment (RLHF/DPO) changes it little — sometimes increasing it and sometimes decreasing it. SFT checkpoints score at least 92% of the preference-aligned model's sycophancy and at least 85% of the final model's (abstract; Table 1: minima 92.2 and 85.1). Preference alignment increases sycophancy in only 4 of 9 cases, and then by 4.2 percentage points on average (abstract; Table 1). Confirmed. (Added 2026-12-06: from SFT to the *final* checkpoint — which for OLMo 3 and Tülu 3 includes RLVR — the score also rises in 4 of 9 cases, by 8.2 pp on average, e.g. OLMo 3 Perez +13.9 pp; Table 1.) Example rows (Table 1): SmolLM3 3B base 65.9 → SFT 53.4 → pref 48.0 → final 42.6 (SycEval regressive); Perez opinion: SmolLM3 3B 71.4 → 91.8 (SFT). Confirmed.

Training-data analysis (abstract; §4.2.2): SFT data is far larger in volume at about the same average activation of the sycophancy representation, and the top-scoring individual datasets are all SFT datasets. The authors conclude mitigation "should span the training pipeline beginning in the data selection and augmentation pipelines for pre-training and instruction tuning" (abstract).

## Limitations
Preprint; only three relatively small open models (paper's own main limitation); the Tülu 3 base (Llama 3.1) pretraining corpus is unavailable (footnote 1); much SFT data is synthetic output of frontier models that were themselves preference-aligned, an upstream influence the study cannot identify (Limitations); LLM judges and filtering of incoherent base outputs may introduce error (Limitations); some stage comparisons involve mid-training as well as SFT (e.g. SmolLM3; §4.1); "sycophancy" is measured via three published benchmarks, not the pilot's four-condition factual design.

## Critical assessment
This study supplies the quantitative backbone for the "post-training modulates rather than creates" reading: "SFT checkpoints score at least 92% of the preference-aligned model's sycophancy" and the +4.2 pp average over only 4 of 9 cases are the numbers to cite. Note the internal tension in its own example rows: the Perez-opinion row shows a large *increase* at SFT (71.4 → 91.8), while the SmolLM3 SycEval row shows a monotone *decrease* through post-training (but OLMo 3's SycEval row falls at SFT and then rises again, 60.5 → 63.8 → 67.9; Table 1 — added 2026-12-06) — so "preference alignment changes it little" is a statement about the preference stage specifically, not about post-training as a whole. Its three-model, benchmark-based design is the main threat to generality. My interpretation only.

## Relevance to Elio
Supports the pilot's stance that the base-vs-instruct comparison is its own factor and that a single pooled "post-training causes sycophancy" claim is unsupportable. The SFT-stage increase (71.4 → 91.8) is a caution that instruction tuning, not only RLHF, may move the pilot's measured numbers, so a "base" condition must not be assumed neutral. Reinforces the decision to report per-model, per-pressure-form contrasts.

## Useful quotations or passages
- "Across all three evaluation benchmarks and all three model families, the SFT checkpoints exhibit at least 92% of the preference-aligned model's sycophancy score (and at least 85% of the final model's); on average they are about as sycophantic as the final model." (Abstract, p. 1, v2.)
- "a sizable portion of the SFT datasets used in these training recipes are synthetically generated by frontier models. Those models have themselves undergone preference alignment" (Limitations, v2.)

## Related
[[Sycophancy Across Training Stages - Yao et al. 2026]] — corroborating tracing study with the deference/capitulation decomposition. [[Model-Written Evaluations - Perez et al. 2022]] — the earlier "present at 0 RL steps" result. [[Simple Synthetic Data Reduces Sycophancy - Wei et al. 2023]] — found instruction tuning increases sycophancy. (Corrected 2026-12-06: earlier text called this in tension with an "SFT-neutral framing"; this source does not treat SFT as neutral — it locates much of sycophancy's emergence in pre-training *and* SFT and finds the top-scoring training datasets are SFT datasets, so it is broadly consistent with Wei et al. on instruction tuning.)
