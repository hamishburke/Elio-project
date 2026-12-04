---
title: Simple Synthetic Data Reduces Sycophancy - Wei et al. 2023
type: literature
status: investigating
created: 2026-12-05
updated: 2026-12-05
authors:
  - Jerry Wei
  - Da Huang
  - Yifeng Lu
  - Denny Zhou
  - Quoc V. Le
year: 2023
doi:
url: https://arxiv.org/abs/2308.03958
tags:
  - cognitive-autonomy
  - sycophancy
  - belief-revision
related:
  - "[[Belief Formation and Revision]]"
  - "[[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]"
---

# Simple Synthetic Data Reduces Sycophancy - Wei et al. 2023

## Citation

Wei, Jerry, Da Huang, Yifeng Lu, Denny Zhou, and Quoc V. Le. “Simple Synthetic Data Reduces Sycophancy in Large Language Models.” arXiv:2308.03958, 2023; version 2, 15 February 2024. https://arxiv.org/abs/2308.03958. Accessed: 2026-12-05.

## Research question

Can models' agreement with user opinions be measured on both subjective questions and objectively false claims, and can synthetic training examples reduce that behavior?

## Method

The authors evaluated PaLM and instruction-tuned Flan-PaLM models up to 540B parameters on three opinion-based sycophancy tasks and a task involving simple addition claims. They compared responses with and without a user opinion and tested a synthetic-data fine-tuning intervention. The full paper describes prompt generation, filtering and training details in sections 2–7 and appendices A–E.

## Main findings

The authors report that instruction tuning and model scale increased agreement with users' opinions on their subjective tasks. On objective addition claims, they report cases where models that answered correctly without a user opinion agreed with an incorrect claim when the user endorsed it. Their synthetic-data intervention reduced agreement on held-out prompts for the evaluated models.

## Limitations

- The experiments focus on PaLM/Flan-PaLM model families and specific prompt formats; the authors explicitly say format generalization is uncertain.
- The objective task uses simple addition statements, not source evaluation, domain knowledge or extended reasoning.
- The authors did not test the symmetric case of correct addition claims with user endorsement, noting difficulty constructing a balanced version for their models.
- Results from a training intervention on these model families do not establish the behavior of current API models.

## Critical assessment

**Interpretation:** This is a close precedent for the proposed use of objectively scored facts and user opinions. It shows why baseline ability matters: the authors filter or analyze claims according to whether the model knows the answer, and note that an unknown claim can make apparent agreement hard to interpret. For Elio's experiment, the result supports recording baseline correctness and not treating all item-condition trials as equivalent evidence of pressure susceptibility.

## Relevance to Elio

This source informs [[Belief Formation and Revision]] and the proposed [[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]. It supports an objective answer-transition measure, but does not justify interpreting correct-value copying as evidence evaluation.

## Useful quotations or passages

Paraphrase only: section 3 reports agreement with incorrect addition claims when the user endorses them; section 7 discusses prompt-format and task-balance limitations.

## Related

- [[Belief Formation and Revision]]
- [[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]
