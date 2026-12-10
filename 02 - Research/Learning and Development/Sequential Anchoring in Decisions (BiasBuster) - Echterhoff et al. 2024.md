---
title: "Sequential Anchoring in Decisions (BiasBuster) - Echterhoff et al. 2024"
type: literature
status: investigating
created: "2026-12-10"
updated: "2026-12-10"
authors: [Jessica Maria Echterhoff, Yao Liu, Abeer Alessa, Julian McAuley, Zexue He]
year: 2024
doi: 10.18653/v1/2024.findings-emnlp.739
url: https://aclanthology.org/2024.findings-emnlp.739/
tags: [order-effects, anchoring, cognitive-bias, path-dependence, self-correction]
related:
  - "[[03 - Experiments/Intellectual Development/Experiment - Exposure Order and Interpretation]]"
  - "[[08 - Ideas & Questions/Can an Agent Recognise Its Own Intellectual Biases?]]"
  - "[[02 - Research/Learning and Development/Literature Synthesis - Exposure Order and Path Dependence]]"
---

# Sequential Anchoring in Decisions (BiasBuster) - Echterhoff et al. 2024

## Citation

Echterhoff, J. M., Liu, Y., Alessa, A., McAuley, J., & He, Z. (2024). *Cognitive Bias in Decision-Making with LLMs.* Findings of the Association for Computational Linguistics: EMNLP 2024, pp. 12640–12653. https://doi.org/10.18653/v1/2024.findings-emnlp.739. Preprint: arXiv:2403.00811 (earlier title "Cognitive Bias in High-Stakes Decision-Making with LLMs").

Accessed: 2026-12-10. Version read: arXiv v3 HTML (October 2024), via two summarising fetches. Venue confirmed from the ACL Anthology BibTeX. The number of students per sequence and number of orderings were not found in the page and are `unverified`.

## Research question

Do LLMs used as decision-makers show human cognitive biases, including *sequential* (anchoring) bias in which earlier decisions influence later ones, and can the model debias itself?

## Method

- **BiasBuster dataset:** 16,800 prompts covering prompt-induced, sequential and inherent biases, set in a synthetic student-admissions scenario chosen to avoid training-data overlap (abstract; Table 2 lists 5,449 baseline anchoring prompts).
- **Sequential anchoring (§3.1):** the model acts as an admissions officer; earlier students and its own earlier decisions remain in context; the same set of students is shown in different orders and decisions on the same student are compared across orders. Reported metric: a normalised Euclidean distance *d* between per-student admission rates across orderings and the overall admission rate (Eq. 1). The paper reads larger *d* as more confident, consistent decisions.
- **Models:** GPT-3.5-turbo, GPT-4, Llama-2-7B, Llama-2-13B.
- **Mitigations (§4):** awareness instruction, contrastive and counterfactual few-shot examples, and "selfhelp", where the model rewrites its prompt or, for anchoring, revisits its decisions after seeing all students at once.

## Main findings

- Decisions on identical students depend on presentation order: the paper describes decision-makers as "influenced (anchored) by their own recent decisions" (§3.1).
- Baseline *d* for anchoring: GPT-3.5-turbo 0.362, GPT-4 0.250, Llama-2-13B 0.200, Llama-2-7B 0.079 (Table 3). Mitigation results on this metric are mixed, with no consistent winner across models (Table 3; my reading).
- Under selfhelp for anchoring, the fraction of decisions the model changed after seeing all students at once was 0.052 (GPT-3.5), 0.175 (GPT-4), 0.521 (Llama-2-13B), 0.399 (Llama-2-7B) (Table 4). The authors conclude anchoring selfhelp works mainly for high-capacity models (§5.4).
- A separate inherent bias, primacy among answer options, is strong at baseline and best reduced by selfhelp (Fig. 3, qualitative).
- Few-shot debiasing can backfire, e.g. driving admission probabilities to 0 or 1 (§5.3).

## Limitations

- One synthetic domain (admissions) with binary decisions; order effects are measured on many short items, not on extended exposure.
- The anchoring metric conflates consistency and confidence; it is not a direct "flip rate across orders". The selfhelp change rate compares sequential with all-at-once presentation, not two orders directly.
- Authors' own limitations (§7): interactions between biases are underexplored, and LLMs should not be used alone for high-stakes decisions.

## Critical assessment

*Interpretation (mine).* This is the closest LLM analogue to path dependence through the agent's *own prior outputs*: earlier decisions, kept in context, shape later ones. That matters for Elio because a persistent agent's own earlier interpretations will be in its memory. The selfhelp result is relevant to whether an agent can recognise inherited bias: revisiting decisions with the whole set visible changed many decisions in smaller models, but a high change rate is ambiguous. It may mean correcting order bias or mere instability. The paper does not separate the two.

## Relevance to Elio

- Supports adding a condition to [[03 - Experiments/Intellectual Development/Experiment - Exposure Order and Interpretation]] where the agent's own written interpretation of the first text stays in context or memory, versus a condition where only the source texts do. That isolates self-anchoring from exposure order as such.
- Bears on [[08 - Ideas & Questions/Can an Agent Recognise Its Own Intellectual Biases?]]: a "review all at once and revise" step is a concrete, testable operationalisation, but its success must be scored against order-free judgements, not by the amount of change.

## Useful quotations or passages

- "decision-makers are influenced (anchored) by their own recent decisions" (§3.1).
- "selfhelp for anchoring can only be performed by high-capacity models" (§5.4).

## Related

- [[02 - Research/Learning and Development/Literature Synthesis - Exposure Order and Path Dependence]]
- [[02 - Research/Cognitive Autonomy/Order Effects in Multiple-Choice - Pezeshkpour and Hruschka 2024]]
