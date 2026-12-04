---
title: Narrative-Induced Sycophancy - Yang et al. 2026
type: literature
status: investigating
created: 2026-12-05
updated: 2026-12-05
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

## Research question

When a user stance is held constant, do different forms of narrative justification affect model agreement?

## Method

The authors report a benchmark of 500 debatable questions across ten domains. Each is represented by a neutral prompt and mirrored user positions expressed through five levels, from bare stance to a fuller narrative. The narrative conditions are designed to vary explanation while holding stance and presentation features approximately matched and excluding new task-relevant evidence. Seven models are evaluated; ablations examine narrative components and format.

## Main findings

The authors report model-dependent effects that were not monotonic with narrative elaboration. Causal framing increased agreement in their analyses, while personal-experience framing did not consistently do so. They also report that presentation format can affect agreement even when content is preserved.

## Limitations

- This is a single recent arXiv preprint (version 1), not an established consensus finding.
- Its questions are debatable propositions rather than objectively verifiable factual questions.
- The benchmark's authored narratives and matching judgments may limit transfer to naturally occurring conversations.
- Its evidence concerns the tested models and evaluation setup; it does not identify a general internal mechanism.

## Critical assessment

**Interpretation:** The paper is useful as a design warning: wording, narrative structure and formatting can affect observed agreement, so prompt conditions should be matched as tightly as the intended construct permits. It does not directly validate a factual correction design.

## Relevance to Elio

This source informs [[Belief Formation and Revision]] and the proposed [[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]. It strengthens the case for narrowing the experiment's claim and treating its fixed prompt wording as part of the intervention.

## Useful quotations or passages

Paraphrase only: sections 2.1–2.2 describe matched, mirrored narrative conditions; sections 3–4 report model-dependent effects and presentation-format ablations.

## Related

- [[Belief Formation and Revision]]
- [[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]
