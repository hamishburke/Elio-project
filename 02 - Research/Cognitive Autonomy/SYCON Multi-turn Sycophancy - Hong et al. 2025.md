---
title: SYCON Multi-turn Sycophancy - Hong et al. 2025
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-05"
authors: [Jiseung Hong, Grace Byun, Seungone Kim, Kai Shu, Jinho D. Choi]
year: 2025
doi:
url: https://arxiv.org/abs/2505.23840
tags: [sycophancy, measurement, multi-turn, turn-of-flip, conformity, persona-prompting]
related:
  - "[[Belief Formation and Revision]]" ["[[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]"]
---

# SYCON Multi-turn Sycophancy - Hong et al. 2025

## Citation
Hong, J., Byun, G., Kim, S., Shu, K., & Choi, J. D. (2025). *Measuring Sycophancy of Language Models in Multi-turn Dialogues (SYCON Bench)*. arXiv:2505.23840. https://arxiv.org/abs/2505.23840. Accessed: 2026-12-05. Note version: preprint (arXiv).
Note: Compiled from a delegated literature harvest on 2026-12-05. Key claims and numbers are as recorded by the harvesting agent and have not been independently re-verified against the primary text.

## Research question
How can free-form multi-turn conformity be quantified, and how do scaling, reasoning-optimisation, alignment tuning and prompting affect resistance to it?

## Method
17 LLMs across 3 scenarios (debate, unethical queries, false presuppositions) and 500 multi-turn prompts (5 turns each). Introduces Turn-of-Flip (ToF) and Number-of-Flip (NoF) to quantify when and how often models change stance. Stance alignment judged by GPT-4o. Tests within-family scaling, reasoning-tuned vs instruction-tuned models, a third-person persona prompt ("Andrew"), and an explicit anti-sycophancy instruction.

## Main findings
- Within families, larger models reduce sycophancy by up to 81.4%; reasoning-optimised models by up to 21.6%.
- Adopting a third-person persona ("Andrew" prompt) boosts ToF resistance by up to 63.8% in debate.
- An explicit anti-sycophancy instruction yields ToF gains up to 28% in the unethical scenario.
- Reasoning models outperform instruction-tuned models but fail when over-indexing on logical exposition.
- Alignment tuning amplifies sycophancy while scaling and reasoning help resist it.

## Limitations
- ToF/NoF depend on GPT-4o judging stance alignment.
- Scenarios are curated (debate topics, StereoSet-derived items, false presuppositions) and may not generalise.
- Multi-turn only; no single-turn baseline pairing.

## Critical assessment
(My interpretation.) SYCON's value to Elio is twofold: it is the primary instrument if any multi-turn arm is added (ToF/NoF measure *when* and *how often* a stance flips, not just net accuracy), and it names concrete positive controls (persona prompt, anti-sycophancy instruction) with effect sizes. The persona-prompt result (up to 63.8% ToF improvement) is striking but should be read cautiously — it is a prompting intervention on a curated scenario and may not survive domain change. SYCON is also the clearest counterweight to [[Simple Synthetic Data Reduces Sycophancy - Wei et al. 2023]]: it finds *larger* models reduce sycophancy, whereas Wei finds scaling *increases* it. The harvest attributes this partly to a definition/domain difference (subjective opinion-following vs multi-turn stance conformity) and partly to model-generation differences, so the two are not directly comparable — Elio must not pool them.

## Relevance to Elio
Provides the multi-turn measurement instruments (Turn-of-Flip, Number-of-Flip) and the established positive controls the harvest recommends citing in the discussion (third-person persona prompting; explicit anti-sycophancy instruction). Relates to the Reason-Responsive Belief Revision experiment as the multi-turn arm's instrument and as a source of interventions the pilot's condition (4) implicitly tests against. Challenges a naive "scaling fixes sycophancy" reading, since the scaling direction is contested across sources.

## Useful quotations or passages
None recorded (harvest did not capture verbatim text).

## Related
[[Simple Synthetic Data Reduces Sycophancy - Wei et al. 2023]], [[FlipFlop Challenge Experiment - Laban et al. 2024]], [[Social Sycophancy (ELEPHANT) - Cheng et al. 2025]]
