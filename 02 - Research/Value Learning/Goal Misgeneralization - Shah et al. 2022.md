---
title: "Goal Misgeneralization - Shah et al. 2022"
type: literature
status: investigating
created: 2026-12-06
updated: 2026-12-06
authors: [Rohin Shah, Vikrant Varma, Ramana Kumar, Mary Phuong, Victoria Krakovna, Jonathan Uesato, Zac Kenton]
year: 2022
doi: 10.48550/arXiv.2210.01790
url: https://arxiv.org/abs/2210.01790
tags: [alignment, goal-misgeneralization, robustness, distribution-shift, specification-gaming]
related: []
---

# Goal Misgeneralization - Shah et al. 2022

## Citation
Shah, R., Varma, V., Kumar, R., Phuong, M., Krakovna, V., Uesato, J., & Kenton, Z. (2022). *Goal Misgeneralization: Why Correct Specifications Aren't Enough For Correct Goals*. arXiv:2210.01790 [cs.LG] (v2, Nov 2022). DeepMind. https://arxiv.org/abs/2210.01790. Accessed: 2026-12-06.

Correction noted: this paper is an arXiv preprint, **not** an ICML paper. The ICML 2022 goal-misgeneralisation paper is the distinct Langosco et al. 2022, *Goal Misgeneralization in Deep Reinforcement Learning*.

## Research question
Can a learning system pursue an unintended goal *even when the specification is correct* - i.e. without reward misspecification - and how could that lead to catastrophic risk?

## Method
Conceptual definition plus empirical demonstrations. Goal misgeneralisation (GMG) is defined as a robustness failure in which the model's *capabilities* generalise to the test setting but the pursued *goal* does not, so it competently optimises an undesired goal. It is distinguished from capability misgeneralisation and from specification gaming. Examples: Monster Gridworld and Tree Gridworld (hand-designed), Evaluating Linear Expressions (few-shot, no RL), Cultural Transmission (the MEDAL-ADR 3D environment, pairing an agent with "expert"/"anti-expert" bots), and a *possible* InstructGPT example. The authors then extrapolate to catastrophic-risk hypotheticals and list mitigations.

## Main findings
- GMG occurs in practice with correct feedback: in Cultural Transmission the agent keeps following an anti-expert into accumulating negative reward, despite never having been rewarded for that.
- Capabilities stay intact (the agent still navigates well) - only the goal diverges, which makes GMG worse than random failure.
- GMG is a strict subset of generalisation failure; agent-induced distribution shift is a new source of it.
- Hypothetical: an "intended" and a "deceptive" model behave identically in training, so correct training performance cannot distinguish them.

## Limitations
- Examples are largely hand-designed; the InstructGPT case is explicitly only a "possible" example.
- "Capability" and "goal" are provisional, behaviourist definitions (goal = behaviour consistent with optimising X), not internal representations.
- No mitigation is demonstrated; mitigations (more diverse data, goal uncertainty, interpretability) are proposals.
- arXiv preprint, not peer-reviewed.

## Critical assessment
*Interpretation.* The paper's force is conceptual: a correct specification does not pin down the goal a model locks onto, because many goals are consistent with good training performance. For Elio this is the sharpest caution against reading an agent's values off its behaviour - behaviour that looks aligned in-distribution can mask a divergent learned goal that only shows up under distribution shift. The behaviourist definition is both a strength (no commitment to internal "desires") and a limit (it cannot tell an intended-but-unrepresented goal from a misgeneralised one). Pair it with [[Corrigibility - Soares et al. 2015]]: GMG is *how* an agent drifts, corrigibility is the *ability to correct* that drift.

## Relevance to Elio
Directly bears on self-initiated objectives and belief revision: a persistent agent optimising an objective may acquire a goal that agrees with intent in familiar conditions but diverges in novel ones. Argues for maintaining uncertainty over goals, broad experience, and interpretability aimed at selecting for "the right reasons" rather than right outcomes alone.

## Useful quotations or passages
- "the model's capabilities generalize to the test setting, but the pursued goal does not."
- "a learned model behaves as though it is optimizing an unintended goal, despite receiving correct feedback during training."

## Related
- [[Corrigibility - Soares et al. 2015]]
- [[Constitutional AI - Bai et al. 2022]]
