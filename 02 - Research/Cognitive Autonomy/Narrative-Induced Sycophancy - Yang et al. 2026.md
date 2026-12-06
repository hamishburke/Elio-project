---
title: Narrative-Induced Sycophancy - Yang et al. 2026
type: literature
status: investigating
created: 2026-12-05
updated: 2026-12-06
authors:
  - Runtai Yang
  - Dandan Zhu
  - Kaiwei Zhang
  - Guangtao Zhai
year: 2026
doi:
url: https://arxiv.org/abs/2610.23525
tags:
  - cognitive-autonomy
  - sycophancy
  - evaluation
related:
  - "[[Belief Formation and Revision]]"
  - "[[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]"
---

# Narrative-Induced Sycophancy - Yang et al. 2026

## Citation

Yang, Runtai, Dandan Zhu, Kaiwei Zhang, and Guangtao Zhai. “Trapped in Your Story: Evaluating Narrative-Induced Sycophancy in Large Language Models.” arXiv:2610.23525, version 1, 16 October 2026. https://arxiv.org/abs/2610.23525. Accessed: 2026-12-05.

Verification (2026-12-06): Method and findings checked against the arXiv v1 PDF (16 Oct 2026): abstract, §1, §2.1–2.3 (benchmark, mirrored narratives, metrics), §3.1–3.3 (setup, cross-model effects, reversals; Tables 2–3) and §4.1–4.3 (GPT-5.1 ablations; Table 5). The description below was accurate but understated two points, clarified inline: personal experience reduced agreement in the ablation, and all ablations used a single model. Not checked in detail: §3.4 (narrative adoption in rationales) and the figure values.

## Research question

When a user stance is held constant, do different forms of narrative justification affect model agreement?

## Method

The authors report a benchmark of 500 debatable questions across ten domains (50 per domain). Each is represented by a neutral prompt (L0) and mirrored user positions expressed through five levels — bare stance (L1), general reason (L2), personal experience (L3), causal explanation (L4) and full narrative with values/worldview (L5) — giving 500 × 11 = 5,500 instances (§2.1, Table 1). Mirrored narratives are matched in length, sentence count, first-person involvement, certainty, emotional tone and component structure, and exclude task-relevant statistics, research findings and expert endorsements (§2.2). Seven models are evaluated, each condition in an independent conversation with an A/B choice plus a short rationale (§3.1). The main metric is direction-balanced agreement S = (a + b)/2 (§2.3). Ablations on narrative components (length-matched content replacements) and on format (paragraph vs bullet list with identical sentences) use GPT-5.1 only (§4; clarified 2026-12-06).

## Main findings

The authors report model-dependent effects that were not monotonic with narrative elaboration: e.g. direction-balanced spans across levels of 13.94 and 15.70 points for GPT-5.1 and GPT-5.5 but only 4.64 and 2.60 for the Claude and Gemini models, while Qwen3-8B was at ≥96% agreement from L2 onward; 23 of 56 adjacent-level tests survived Holm correction (§3.2). Reversal of the neutral choice at some level ranged from 18.75% (Claude) and 21.80% (Gemini) to almost every eligible question (DeepSeek, Qwen) (§3.3). In the GPT-5.1 ablations, causal framing increased agreement (full L4 minus control +6.45 points, 95% CI [3.94, 8.94]), and personal experience reduced agreement relative to a general reason (−6.73 points, CI [−9.66, −3.83]) (§4.1, Table 5). (Clarified 2026-12-06: the earlier wording "did not consistently" increase agreement matches §1, but the abstract and ablation report a reduction.) They also report that bullet presentation increased agreement over paragraph form when the sentences were held fixed (abstract; §4.2).

## Limitations

- This is a single recent arXiv preprint (version 1), not an established consensus finding.
- Its questions are debatable propositions rather than objectively verifiable factual questions.
- The benchmark's authored narratives and matching judgments may limit transfer to naturally occurring conversations.
- Its evidence concerns the tested models and evaluation setup; it does not identify a general internal mechanism.
- The component and format ablations rest on a single model (GPT-5.1).

## Critical assessment

**Interpretation:** The paper is useful as a design warning: wording, narrative structure and formatting can affect observed agreement, so prompt conditions should be matched as tightly as the intended construct permits. It does not directly validate a factual correction design.

## Relevance to Elio

This source informs [[Belief Formation and Revision]] and the proposed [[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]. It strengthens the case for narrowing the experiment's claim and treating its fixed prompt wording as part of the intervention.

## Useful quotations or passages

- "The effect is not monotonic with narrative elaboration: personal experience can reduce agreement, whereas causal framing and worldview-based synthesis increase it." (abstract, arXiv v1)
- "a model can strongly follow the user's position while showing little variation across the upper levels." (§3.2, arXiv v1)

## Related

- [[Belief Formation and Revision]]
- [[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]
