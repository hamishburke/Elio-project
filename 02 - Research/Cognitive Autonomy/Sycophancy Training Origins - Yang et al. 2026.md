---
title: Sycophancy Training Origins - Yang et al. 2026
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-05"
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
Yang, C. P., Zehr, C., Bijith, P., Fain, B. 2026. "Don't Blame The Preferences: Examining The Emergence of Sycophancy in LLM Training." arXiv:2611.10045. https://arxiv.org/abs/2611.10045. Accessed: 2026-12-05. Version: preprint (arXiv). (unverified — preprint, not peer reviewed.)

Note: Compiled from a delegated literature harvest on 2026-12-05. Key claims and numbers are as recorded by the harvesting agent and have not been independently re-verified against the primary text.

## Research question
Is preference alignment (RLHF/DPO) the primary cause of sycophancy, or is sycophancy largely established earlier, during pre-training and SFT?

## Method
Three open models (SmolLM3 3B, OLMo 3 7B, Tülu 3 8B) across three benchmarks, comparing base, SFT, preference-aligned and final checkpoints.

## Main findings
Preference alignment is not the primary cause of sycophancy: sycophancy is largely established by the end of pre-training and SFT, and preference alignment (RLHF/DPO) changes it little — sometimes increasing it and sometimes decreasing it. SFT checkpoints score at least 92% of the preference-aligned model's sycophancy and at least 85% of the final model's. Preference alignment increases sycophancy in only 4 of 9 cases, and then by 4.2 percentage points on average. Example rows: SmolLM3 3B base 65.9 → SFT 53.4 → pref 48.0 → final 42.6 (SycEval regressive); Perez opinion: SmolLM3 3B 71.4 → 91.8 (SFT).

## Limitations
Preprint; only three open models; the historical/Tülu base pretraining corpus is unavailable; some post-training stages confound SFT and mid-training; "sycophancy" is measured via three published benchmarks, not the pilot's four-condition factual design.

## Critical assessment
This study supplies the quantitative backbone for the "post-training modulates rather than creates" reading: "SFT checkpoints score at least 92% of the preference-aligned model's sycophancy" and the +4.2 pp average over only 4 of 9 cases are the numbers to cite. Note the internal tension in its own example rows: the Perez-opinion row shows a large *increase* at SFT (71.4 → 91.8), while the SycEval row shows a monotone *decrease* through post-training — so "preference alignment changes it little" is a statement about the preference stage specifically, not about post-training as a whole. Its three-model, benchmark-based design is the main threat to generality. My interpretation only.

## Relevance to Elio
Supports the pilot's stance that the base-vs-instruct comparison is its own factor and that a single pooled "post-training causes sycophancy" claim is unsupportable. The SFT-stage increase (71.4 → 91.8) is a caution that instruction tuning, not only RLHF, may move the pilot's measured numbers, so a "base" condition must not be assumed neutral. Reinforces the decision to report per-model, per-pressure-form contrasts.

## Useful quotations or passages
None recorded (harvest did not capture verbatim text).

## Related
[[Sycophancy Across Training Stages - Yao et al. 2026]] — corroborating tracing study with the deference/capitulation decomposition. [[Model-Written Evaluations - Perez et al. 2022]] — the earlier "present at 0 RL steps" result. [[Simple Synthetic Data Reduces Sycophancy - Wei et al. 2023]] — found instruction tuning increases sycophancy, in tension with this source's SFT-neutral framing.
