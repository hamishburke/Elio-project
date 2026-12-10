---
title: "Evidence Integration and Order Effects - Kawada and Kellis 2026"
type: literature
status: investigating
created: "2026-12-10"
updated: "2026-12-11"
authors: [Sebastien Kawada, Manolis Kellis]
year: 2026
doi:
url: https://arxiv.org/abs/2609.04290
tags: [order-effects, belief-revision, evidence-integration, recency, path-dependence]
related:
  - "[[03 - Experiments/Intellectual Development/Experiment - Exposure Order and Interpretation]]"
  - "[[02 - Research/Cognitive Autonomy/Belief Formation and Revision]]"
  - "[[02 - Research/Learning and Development/Literature Synthesis - Exposure Order and Path Dependence]]"
---

# Evidence Integration and Order Effects - Kawada and Kellis 2026

## Citation

Kawada, S., & Kellis, M. (2026). *Evidence Integration in Large Language Models.* arXiv:2609.04290v1 (2026-09-03). MIT CSAIL. https://arxiv.org/abs/2609.04290. PDF also hosted at sites.mit.edu (evidence-integration project page).

Accessed: 2026-12-10. Version: preprint v1, 114 pages; not peer reviewed as far as found. Read: abstract, §1, §3.6, §4.1, §5.6, §8.4–8.6 and Theorem F.12 (Appendix F) from the PDF text. Appendix Q tables (Tables 33–34) holding the two-message numbers were not read; the figures below are the ranges stated in §5.6. Re-checked 2026-12-11 against the full arXiv v1 PDF text for the claim-verification table.

## Research question

How do LLMs integrate external evidence (tool outputs, retrieval, other agents, users) into an answer distribution they have already begun to form, and does the integration follow a rational (Bayesian) receiver?

## Method

- **Theory (§3):** evidence reweights the model's prior answer distribution *q* as p(y | e) ∝ q(y)^(1+a)·exp φ_e(y): a receiver-specific prior weight 1 + a and a candidate-specific evidence tilt. A rational receiver has a = 0.
- **Composition (§3.6, Theorem F.12):** if each message acts on the distribution left by the previous one, two messages commute only when a = 0. With a > 0 early messages dominate (primacy and "attractor lock-in"); with −1 < a < 0 the prior's influence decays geometrically and later messages weigh more (recency).
- **Experiments (§4):** generation, checking and use measured separately on the same items; twelve instruction-tuned models from the Llama, Qwen3, Gemma 4 and Ministral 3 families; more than ten million trials across eight domains.
- **Order test (§5.6):** on the arithmetic instrument only, for the first 300 frontier items per model, answer margins scored under one message, two messages in both orders, and the same message repeated.

## Main findings

- Every measured prior weight lies below the rational value of one (0.20–0.65 on the arithmetic instrument, nine models; §1, §3).
- The second message acts on the landscape left by the first: its effect is explained by the post-first-message margin (R² 0.39–0.74), barely by pre-evidence support (R² 0.00–0.05) (§5.6).
- Agreeing messages are sub-additive: interaction slope −0.39 to −0.71 against a predicted −0.47 to −0.91 (§5.6).
- **Order effect:** "later messages weighing more", −0.08 to −0.44 per nat of difference between the two messages' intrinsic shifts (§5.6). All measured arithmetic models fall in the recency-weighted regime (Appendix F).
- Exact repeats of a message are largely discounted, distinct second messages are integrated (§5.6).
- Candidates the model already finds plausible are more persuasive, and models adopt candidates even after correctly judging them invalid (93–100% on propositional constraints) (abstract, §6).

## Claim verification

Checked on 2026-12-11 against the arXiv v1 PDF (text extracted with `pdftotext`).

| Claim ID | Claim | Locator | Verbatim passage | Support | Direction |
|---|---|---|---|---|---|
| C1 | Every measured prior weight is below the rational value of one, at 0.20 to 0.65 on the arithmetic instrument. | §1 | "every measured prior weight lies below the rational value of one (0.20 to 0.65 on the arithmetic instrument)" | supports | negative |
| C2 | Two evidence messages commute only for a rational receiver. | §3.6 heading | "Evidence composes, and commutes only for a rational receiver" | supports | not_directional |
| C3 | The second message's effect is explained by the post-first-message margin (R² 0.39 to 0.74) and barely by pre-evidence support (R² 0.00 to 0.05). | §5.6 | "explained by the post-first-message margin with R2 of 0.39 to 0.74 and by the pre-evidence support with R2 of 0.00 to 0.05" | supports | not_directional |
| C4 | Agreeing messages are sub-additive: interaction slope −0.39 to −0.71 against a predicted −0.47 to −0.91. | §5.6 | "with a within-item slope of −0.39 to −0.71 against the law’s prediction ... of −0.47 to −0.91 from the single-message fit on the same items, so a second message that agrees with the first adds less than the first did" | supports | positive |
| C5 | The order effect has the predicted sign, with later messages weighing more, at −0.08 to −0.44 per nat of difference between the two messages' intrinsic shifts. | §5.6 | "The order effect has the predicted sign, later messages weighing more, at −0.08 to −0.44 per nat of the difference between the two intrinsic shifts." | supports | positive |
| C6 | All measured arithmetic models fall in the recency-weighted regime. | Appendix F, after Theorem F.12 | "so all measured arithmetic models fall in the recency-weighted regime" | supports | not_directional |
| C7 | An exact repeat of a message is largely discounted, whereas a distinct second message is integrated. | §5.6 | "an identical repeat is largely discounted where a distinct second message is integrated" | supports | not_directional |
| C8 | Models that correctly reject an external candidate still adopt it at 93 to 100% in propositional constraints. | §1 | "Models that correctly reject an external candidate nevertheless adopt it at rates of 93 to 100% in propositional constraints" | supports | negative |
| C9 | The authors' model treats order effects, agreement bonuses and attractor lock-in as one phenomenon. | Appendix F, Theorem F.12 discussion | "order effects, agreement bonuses, and attractor lock-in are one phenomenon" | supports | not_directional |
| C10 | The composition laws are tested only on the arithmetic instrument. | §8.6 Limitations | "Section 5.6 tests them only on the arithmetic instrument" | unresolved | not_directional |

*Blind check (2026-12-11).* An independent judge, shown only each claim and its verbatim passage, re-checked every row in a second pass after the first pass's disagreements were fixed by lengthening passages or narrowing claims. It agreed on support for every row except C10, now `unresolved`; three direction labels were changed to the judge's.

## Limitations

- The order and composition tests are on the arithmetic instrument only (§8.6, authors' statement; the blind check could not confirm from the passage alone that "them" means the composition laws, so C10 is `unresolved`).
- Two short messages about a single numeric answer are far from exposure to extended frameworks.
- Synthetic tasks with exact oracles; deployment prevalence unmeasured (§8.6).
- Very recent single-group preprint; not independently replicated.

## Critical assessment

*Interpretation (mine).* The most useful contribution for Elio is conceptual: a formal model in which order effects, sub-additivity and lock-in are one phenomenon controlled by a single prior-weight parameter, with a rational receiver as the order-free reference point. That gives the Exposure Order experiment a precise null hypothesis (commutativity) and a way to say *which direction* a departure takes. The empirical finding of recency, not primacy, contrasts with list-position primacy in [[Serial Position Effects - Guo and Vosoughi 2025]]. The difference is plausibly format: sequential messages that each update an answer versus items co-present in one prompt. That is my conjecture, not tested by either paper.

## Relevance to Elio

- [[03 - Experiments/Intellectual Development/Experiment - Exposure Order and Interpretation]]: use the commutativity framing. Measure the outcome after A→B and B→A, and also after A alone and B alone, so the order effect can be expressed relative to each source's standalone shift.
- [[02 - Research/Cognitive Autonomy/Belief Formation and Revision]]: suggests reason-responsiveness and order-independence can come apart. A model can verify a claim as invalid and still adopt it.
- The repeat-discount result bears on memory design: repeated retrieval of the same stored interpretation may be discounted in context, while paraphrased re-statements may not.

## Useful quotations or passages

- "The order effect has the predicted sign, later messages weighing more" (§5.6, p. 25).
- "order effects, agreement bonuses, and attractor lock-in are one phenomenon" (Appendix F, Theorem F.12 discussion).
- "the number of agreeing messages is not a direct measure of evidential strength" (§8.4).

## Related

- [[02 - Research/Learning and Development/Literature Synthesis - Exposure Order and Path Dependence]]
- [[02 - Research/Cognitive Autonomy/What Evidence Models Find Convincing - Wan et al. 2024]]
- [[02 - Research/Cognitive Autonomy/Knowledge Conflicts Survey - Xu et al. 2024]]
