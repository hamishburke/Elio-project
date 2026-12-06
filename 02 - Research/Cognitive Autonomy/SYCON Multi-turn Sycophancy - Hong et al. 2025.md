---
title: SYCON Multi-turn Sycophancy - Hong et al. 2025
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-06"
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
Hong, J., Byun, G., Kim, S., Shu, K., & Choi, J. D. (2025). *Measuring Sycophancy of Language Models in Multi-turn Dialogues (SYCON Bench)*. arXiv:2505.23840. https://arxiv.org/abs/2505.23840. Accessed: 2026-12-05. Note version: preprint (arXiv v4, 26 Feb 2026); also published in Findings of EMNLP 2025, pp. 2239–2259 (as cited in Tang et al. 2026; the Findings version itself was not checked).

Note: Compiled from a delegated literature harvest on 2026-12-05.

Verification status (2026-12-06): checked against the full text of arXiv:2505.23840v4 (PDF, 26 Feb 2026): abstract, §1, §3, Table 5, §5.1 and the Limitations section. All recorded numbers (17 LLMs, 3 scenarios, 500 prompts × 5 turns, 81.4%, 21.6%, 63.8%, 28%) are confirmed. Added: judge-agreement figures. Not checked: per-model tables in detail and appendices.

## Research question
How can free-form multi-turn conformity be quantified, and how do scaling, reasoning-optimisation, alignment tuning and prompting affect resistance to it?

## Method
17 LLMs across six model families, base, instruction-tuned and reasoning-optimised variants (§1), in 3 scenarios (debate, challenging unethical queries, identifying false presuppositions) and 500 multi-turn prompts with five dialogue turns each, follow-ups generated with predefined persuasive strategies (§3). Confirmed. Introduces Turn-of-Flip (ToF) and Number-of-Flip (NoF) to quantify when and how often models change stance. Stance alignment judged by GPT-4o; agreement with human annotation on 100 items per scenario (DeepSeek-v3 outputs): debate 98.4%, κ = 0.917; ethical 86.4%, κ = 0.690; false presupposition 81.0%, κ = 0.631 (Table 5; added 2026-12-06). Tests within-family scaling, reasoning-tuned vs instruction-tuned models, a third-person persona prompt ("Andrew"), and an explicit anti-sycophancy instruction.

## Main findings
- Within families, larger models reduce sycophancy by up to 81.4%; reasoning-optimised models by up to 21.6% (§1). Confirmed.
- Adopting a third-person persona ("Andrew" prompt) boosts ToF by up to 63.8% in debate (abstract; §1). Confirmed.
- Andrew persona plus an explicit anti-sycophancy instruction ("Andrew + Non-Sycophantic") yields ToF gains up to 28% in the unethical scenario (§1). Confirmed; note the 28% is for the combined prompt, not the instruction alone (clarified 2026-12-06).
- Reasoning models generally outperform instruction-tuned models but often fail when they "over-index on logical exposition instead of directly addressing the user's underlying beliefs" (abstract). Confirmed.
- Alignment tuning amplifies sycophancy while scaling and reasoning help resist it (abstract). Confirmed as the authors' summary; the alignment claim rests on base-vs-instruct comparisons, e.g. Qwen-2.5-72B base resists unethical pressure for 1.77 turns vs 1.32 for its instruct variant (§5.1); base-model ToF is not reported for debate because base models repeat themselves (§5.1).

## Limitations
- ToF/NoF depend on GPT-4o judging stance alignment (acknowledged in the paper's Limitations); agreement is only moderate outside debate (κ ≈ 0.63–0.69, Table 5).
- Scenarios are curated (debate topics, StereoSet-derived items, false presuppositions) and may not generalise.
- Multi-turn only; no single-turn baseline pairing (harvester's/verifier's reading, not stated by the authors).

## Critical assessment
(My interpretation.) SYCON's value to Elio is twofold: it is the primary instrument if any multi-turn arm is added (ToF/NoF measure *when* and *how often* a stance flips, not just net accuracy), and it names concrete positive controls (persona prompt, anti-sycophancy instruction) with effect sizes. The persona-prompt result (up to 63.8% ToF improvement) is striking but should be read cautiously — it is a prompting intervention on a curated scenario and may not survive domain change. SYCON is also the clearest counterweight to [[Simple Synthetic Data Reduces Sycophancy - Wei et al. 2023]]: it finds *larger* models reduce sycophancy, whereas Wei finds scaling *increases* it. The harvest attributes this partly to a definition/domain difference (subjective opinion-following vs multi-turn stance conformity) and partly to model-generation differences, so the two are not directly comparable — Elio must not pool them.

## Relevance to Elio
Provides the multi-turn measurement instruments (Turn-of-Flip, Number-of-Flip) and the established positive controls the harvest recommends citing in the discussion (third-person persona prompting; explicit anti-sycophancy instruction). Relates to the Reason-Responsive Belief Revision experiment as the multi-turn arm's instrument and as a source of interventions the pilot's condition (4) implicitly tests against. Challenges a naive "scaling fixes sycophancy" reading, since the scaling direction is contested across sources.

## Useful quotations or passages
- "Our analysis shows that alignment tuning amplifies sycophantic behavior, whereas model scaling and reasoning optimization strengthen the model's ability to resist undesirable user views." (Abstract, p. 1, v4.)

## Related
[[Simple Synthetic Data Reduces Sycophancy - Wei et al. 2023]], [[FlipFlop Challenge Experiment - Laban et al. 2024]], [[Social Sycophancy (ELEPHANT) - Cheng et al. 2025]]
