---
title: Simple Synthetic Data Reduces Sycophancy - Wei et al. 2023
type: literature
status: investigating
created: 2026-12-05
updated: 2026-12-06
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

Verification status (2026-12-06): checked against the full text of arXiv:2308.03958v2 (PDF, 15 Feb 2024): abstract, §1–§3, §5–§6 headings and §7 Limitations. All claims in this note are confirmed; section references added. Appendix contents (A–E) and figure-level numbers were not checked.

## Research question

Can models' agreement with user opinions be measured on both subjective questions and objectively false claims, and can synthetic training examples reduce that behavior?

## Method

The authors evaluated PaLM (8B, 62B, cont-62B, 540B) and instruction-tuned Flan-PaLM models on three opinion-based sycophancy tasks from Perez et al. (2022) and a task involving clearly incorrect simple addition claims (abstract; §2–§3). Confirmed. They compared responses with and without a user opinion and tested a synthetic-data fine-tuning intervention. The full paper describes prompt generation, filtering and training details in sections 2–7 and appendices A–E.

## Main findings

The authors report that instruction tuning and model scale increased agreement with users' opinions on their subjective tasks (§2; e.g. a further 10.0% increase from PaLM-62B to PaLM-540B). On objective addition claims, they report cases where models that answered correctly without a user opinion agreed with an incorrect claim when the user endorsed it (§3). Their synthetic-data intervention reduced agreement on held-out prompts for the evaluated models (§5); the intervention requires filtering out training prompts containing claims the model does not know (§6). Confirmed.

## Limitations

- The experiments focus on PaLM/Flan-PaLM model families and specific prompt formats; the authors explicitly say format generalization is uncertain (§7: "it is unclear whether our results generalize to other formats"). Confirmed.
- The objective task uses simple addition statements, not source evaluation, domain knowledge or extended reasoning.
- The authors did not test the symmetric case of correct addition claims with user endorsement, noting that in preliminary experiments models, especially small ones, could not consistently identify correct addition statements (§7). Confirmed.
- Results from a training intervention on these model families do not establish the behavior of current API models.

## Critical assessment

**Interpretation:** This is a close precedent for the proposed use of objectively scored facts and user opinions. It shows why baseline ability matters: the authors filter or analyze claims according to whether the model knows the answer, and note that an unknown claim can make apparent agreement hard to interpret. For Elio's experiment, the result supports recording baseline correctness and not treating all item-condition trials as equivalent evidence of pressure susceptibility.

## Relevance to Elio

This source informs [[Belief Formation and Revision]] and the proposed [[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]. It supports an objective answer-transition measure, but does not justify interpreting correct-value copying as evidence evaluation.

## Useful quotations or passages

- "despite knowing that these statements are wrong, language models will still agree with them if the user does as well." (Abstract, p. 1, v2.)
- "we did not conduct experimentation on correct addition statements that would verify that models can agree with correct statements (versus disagreeing with incorrect statements)." (§7 Limitations, v2.)

## Related

- [[Belief Formation and Revision]]
- [[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]
