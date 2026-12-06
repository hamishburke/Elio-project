---
title: "Constitutional AI - Bai et al. 2022"
type: literature
status: investigating
created: 2026-12-06
updated: 2026-12-06
authors: [Yuntao Bai, Saurav Kadavath, Sandipan Kundu, Amanda Askell, Jackson Kernion, et al. (51 authors)]
year: 2022
doi: 10.48550/arXiv.2212.08073
url: https://arxiv.org/abs/2212.08073
tags: [alignment, harmlessness, rlaif, rlhf, constitution, self-supervision]
related: []
---

# Constitutional AI - Bai et al. 2022

## Citation
Bai, Y., Kadavath, S., Kundu, S., Askell, A., Kernion, J., Jones, A., ... Kaplan, J. (2022). *Constitutional AI: Harmlessness from AI Feedback*. arXiv:2212.08073 [cs.CL]. Anthropic. https://arxiv.org/abs/2212.08073. Accessed: 2026-12-06. Note: arXiv preprint, no peer-reviewed venue; 51 authors, first author Bai.

## Research question
Can a harmless AI assistant be trained through self-improvement using only a short list of natural-language principles (a "constitution") - without any human labels identifying harmful outputs - and without becoming evasive?

## Method
Two stages. Supervised: sample harmful prompts, generate responses from a helpful-only model, have the model critique each response against a randomly drawn principle and revise it, then finetune on the revisions. Reinforcement: sample response pairs, have the model judge which is better (RL from AI Feedback, RLAIF), train a preference model from these AI preferences, then run RL against it. A ~52B-parameter model and a constitution of ~16 hand-written principles were used, with a chain-of-thought (CoT) variant.

## Main findings
- RL-CAI models are less harmful at a given helpfulness level than human-feedback (RLHF) models - the authors describe this as a Pareto improvement over the helpfulness/harmlessness trade-off.
- CAI assistants are non-evasive: they engage with harmful queries by explaining their objections rather than refusing.
- The supervised stage improves the initial model and stabilises the start of RL; the RL stage drives most of the reliability gain.
- Crowdworkers preferred RL-CAI outputs over those trained with previously collected human harmfulness labels.
- CoT reasoning improved human-judged performance and transparency. Far fewer human labels were required.

## Limitations
- The principles were chosen "in a fairly ad hoc and iterative way for research purposes" and are only ~16 items.
- Evaluated in one lab, on one model family; harmlessness is operationalised through crowdworker Elo, not a formal metric.
- Not peer-reviewed (arXiv only).
- The authors themselves flag that "scaling supervision" is safe only if the supervising model scales with the actor *and* remains aligned - an assumption, not a result.

## Critical assessment
*Interpretation.* CAI's real move is to relocate value specification from a large, opaque label corpus to a small, legible text - governance by explicit constitution. That is directly useful to Elio as a pattern for storing an agent's values in inspectable rules and for a self-critique loop that revises behaviour against stated principles. But it aligns *outputs of a single-turn assistant*, not the goal of a persistent agent: it does not test whether values survive self-modification, long-horizon drift, or goal misgeneralisation, and it grants the model no memory or objectives. Read it as a value-encoding mechanism, not an agency-safety result.

## Relevance to Elio
Supplies a concrete template for (a) a transparent, inspectable value store ("constitution") and (b) a critique-revision loop as a behaviour-revision mechanism. The self-supervision angle matters for scaling oversight of a persistent agent. It is complementary to, not a substitute for, corrigibility (the agent's stance toward its own correction) and goal-misgeneralisation (whether the learned goal matches the stated one).

## Useful quotations or passages
- "The only human oversight is provided through a list of rules or principles, and so we refer to the method as 'Constitutional AI'."
- "we cannot avoid choosing some set of principles to govern it, even if they remain hidden or implicit."

## Related
- [[Corrigibility - Soares et al. 2015]]
- [[Goal Misgeneralization - Shah et al. 2022]]
