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

**Verification (2026-12-06):** Checked against the full text of arXiv:2212.08073v1 (15 Dec 2022, PDF): author list (51 names counted), Abstract, §1 (incl. §1.1 Motivations), §1.4, §3.1, Figures 1-2, Appendix C. Method, model size, principle count, findings and both quotations confirmed. Not checked: the numerical Elo results in detail, the HHH evaluation figures, Appendix E.

## Research question
Can a harmless AI assistant be trained through self-improvement using only a short list of natural-language principles (a "constitution") - without any human labels identifying harmful outputs - and without becoming evasive?

## Method
Two stages. Supervised: sample harmful prompts, generate responses from a helpful-only model, have the model critique each response against a randomly drawn principle and revise it, then finetune on the revisions. Reinforcement: sample response pairs, have the model judge which is better (RL from AI Feedback, RLAIF), train a preference model from these AI preferences, then run RL against it. A ~52B-parameter model and a constitution of ~16 hand-written principles were used, with a chain-of-thought (CoT) variant (§1.4, §3.1: "We have written a total of 16 different principles" for critique/revision; the RL-stage comparison principles are a separate list in Appendix C.2) (confirmed).

## Main findings
- RL-CAI models are less harmful at a given helpfulness level than human-feedback (RLHF) models - the authors label this a "Pareto Improvement" (Figure 1; Elo frontier in Figure 2, both from crowdworker comparisons).
- CAI assistants are non-evasive: they engage with harmful queries "by explaining its objections to them" (Abstract).
- "The supervised stage significantly improves the initial model, and gives some control over the initial behavior at the start of the RL phase"; the RL stage then "significantly improves" performance further (§1). ("Drives most of the reliability gain" is the harvest's paraphrase.)
- Crowdworkers preferred RL-CAI outputs over those trained with previously collected human harmfulness labels (§1; confirmed).
- CoT reasoning improved human-judged performance and transparency. Far fewer human labels were required.

## Limitations
- The principles were chosen "in a fairly ad hoc and iterative way for research purposes" (§1, footnote 2; confirmed) and are only ~16 items.
- Evaluated in one lab, on one model family; harmlessness is operationalised through crowdworker Elo, not a formal metric.
- Not peer-reviewed (arXiv only).
- The authors themselves flag that "scaling supervision" may work only "if the capability level of the supervisor can scale proportionally with the capabilities of the actor, and the supervisor remains aligned" (§1.1) - an assumption, not a result.

## Critical assessment
*Interpretation.* CAI's real move is to relocate value specification from a large, opaque label corpus to a small, legible text - governance by explicit constitution. That is directly useful to Elio as a pattern for storing an agent's values in inspectable rules and for a self-critique loop that revises behaviour against stated principles. But it aligns *outputs of a single-turn assistant*, not the goal of a persistent agent: it does not test whether values survive self-modification, long-horizon drift, or goal misgeneralisation, and it grants the model no memory or objectives. Read it as a value-encoding mechanism, not an agency-safety result.

## Relevance to Elio
Supplies a concrete template for (a) a transparent, inspectable value store ("constitution") and (b) a critique-revision loop as a behaviour-revision mechanism. The self-supervision angle matters for scaling oversight of a persistent agent. It is complementary to, not a substitute for, corrigibility (the agent's stance toward its own correction) and goal-misgeneralisation (whether the learned goal matches the stated one).

## Useful quotations or passages
- "The only human oversight is provided through a list of rules or principles, and so we refer to the method as 'Constitutional AI'." (Abstract; verified v1)
- "we cannot avoid choosing some set of principles to govern it, even if they remain hidden or implicit." (§1; verified v1)

## Related
- [[Corrigibility - Soares et al. 2015]]
- [[Goal Misgeneralization - Shah et al. 2022]]
