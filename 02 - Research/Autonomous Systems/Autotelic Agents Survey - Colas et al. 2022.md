---
title: "Autotelic Agents Survey - Colas et al. 2022"
type: literature
status: investigating
created: 2026-12-10
updated: 2026-12-11
authors: [Cédric Colas, Tristan Karch, Olivier Sigaud, Pierre-Yves Oudeyer]
year: 2022
doi: 10.48550/arXiv.2012.09830
url: https://arxiv.org/abs/2012.09830
tags: [intrinsic-motivation, autotelic-agents, goal-generation, goal-conditioned-rl, curriculum-learning, open-endedness]
related: []
---

# Autotelic Agents Survey - Colas et al. 2022

## Citation
Colas, C., Karch, T., Sigaud, O., & Oudeyer, P.-Y. (2022). *Autotelic Agents with Intrinsically Motivated Goal-Conditioned Reinforcement Learning: A Short Survey.* Journal of Artificial Intelligence Research, 74, 1159-1199. arXiv:2012.09830v7 (12 Jul 2022). https://arxiv.org/abs/2012.09830. Accessed: 2026-12-10. The journal DOI was not checked; the arXiv DOI is given above.

**Verification (2026-12-10):** Read from the full text of arXiv v7 (PDF carrying the JAIR 74 (2022) header): Abstract, §2.2, §3.1, §3.3 (Algorithm 1), §6 (goal prioritisation), §7.3-7.5, §8. Sections 4-5 (goal representation typology, learning goal embeddings and reward functions) and §7.1-7.2 were seen only at heading level. As a survey, its claims about individual methods are second-hand; none of the cited methods' results were checked.

## Research question
How can agents learn open-ended repertoires of skills when goals are not given externally but must be represented, generated, selected and mastered by the agent itself (§3.1)?

## Method
A survey and framework paper. It defines a goal as a pair: a compact goal embedding and a goal-achievement function measuring progress towards it (§2.2), building on a psychological definition of a goal as "a cognitive representation of a future object that the organism is committed to approach or avoid" (Elliot & Fryer 2008, quoted in §2.2). It then frames the *intrinsically motivated skills acquisition problem* as a reward-free MDP (§3.1) and proposes the RL-IMGEP framework (RL-based intrinsically motivated goal exploration processes), with a generic loop (Algorithm 1): observe context, sample a goal from a goal-sampling policy, roll out, store transitions, relabel in hindsight, compute internal rewards, update policy, goal representations, reward function and goal-sampling policy. Existing deep-RL methods are reviewed through this lens.

## Main findings
- **Definition of autotelic.** "we call autotelic any architecture where the agent selects its own goals" (§3.3, p. 1169). Agents become more advanced as they also learn goal embeddings, the support of the goal space and the goal-achievement function.
- **Four learning problems for self-generated goals (§3.3).** Represent goals as embeddings; represent the goal space; learn a goal-sampling distribution; learn a goal-conditioned reward function.
- **How goals are prioritised (§6.1).** Proximal proxies for long-term competence gain: *intermediate or uniform difficulty* (e.g. GoalGAN; goals that are neither too easy nor impossible); *novelty and diversity* (sampling sparse areas of goal space; linked to empowerment); *medium-term learning progress* (bandit selection of goals or goal modules with high absolute learning progress). The survey notes that intermediate-difficulty measures are fooled by environment stochasticity, and that learning progress tries to separate resolvable (epistemic) from unresolvable (aleatoric) failure: agents "should indeed focus on goals towards which they can make progress and avoid goals that are either too easy, currently too hard, or impossible" (§6.1, p. 1180).
- **Goal sequencing (§6.2).** Hierarchical RL and the options framework treat sub-goals as choices of a higher-level policy.
- **Creative goals are an open problem (§7.3).** All surveyed goal samplers draw "within the distribution of known effects"; language compositionality (the IMAGINE algorithm) is the one route surveyed beyond past experience.
- **Socio-cultural grounding (§7.5, §8).** The authors argue autotelic agents should be immersed in human social environments so they "could learn to represent goals that humans and society care about" (§8).

## Claim verification

Checked on 2026-12-11 against text extracted from the arXiv v7 PDF (JAIR 74 header). Page numbers are JAIR pages.

| Claim ID | Claim | Locator | Verbatim passage | Support | Direction |
|---|---|---|---|---|---|
| C1 | The survey defines an autotelic agent as any architecture in which the agent selects its own goals. | §3.3, p. 1169 | "In this survey, we call autotelic any architecture where the agent selects its own goals" | supports | not_directional |
| C2 | Beyond the goal-conditioned policy, RL-IMGEP agents need to learn goal embeddings, the support of the goal distribution (goal space), a goal distribution from which goals are sampled, and a goal-conditioned reward function. | §3.3, p. 1169 | "rl-imgep are intrinsically motivated versions of goal-conditioned rl algorithms. They need to be equipped with mechanisms to represent and generate their own goals in order to solve the intrinsically motivated skills acquisition problem, see Figure 2. Concretely, this means that, in addition to the goal-conditioned policy, they need to learn: 1) to represent goals g by compact embeddings zg ; 2) to represent the support of the goal distribution, also called goal space ZG = {zg }g∈G ; 3) a goal distribution from which targeted goals are sampled D(zg ); 4) a goal-conditioned reward function RG ." | supports | not_directional |
| C3 | Intermediate-difficulty goal selection is sensitive to stochasticity in the environment. | §6.1, p. 1179 | "Note that measures of intermediate difficulty are sensitive to the presence of stochasticity in the environment." | supports | negative |
| C4 | Methods that bias goal sampling towards high absolute learning progress try to separate failure the agent could resolve with practice (epistemic) from failure it could not (aleatoric); the authors state agents should focus on goals where they can progress and avoid goals that are too easy, currently too hard or impossible. | §6.1, pp. 1179-1180 | "In such approaches, agents estimate their lp in different regions of the goal space and bias goal ... sampling towards areas of high absolute learning progress using bandit algorithms ... Such estimations attempts to disambiguate the incompetency or uncertainty the agent could resolve with more practice (epistemic) from the one it could not (aleatoric). Agents should indeed focus on goals towards which they can make progress and avoid goals that are either too easy, currently too hard, or impossible." | supports | not_directional |
| C5 | All surveyed goal samplers draw goals within the distribution of known effects. | §7.3, p. 1182 | "Goal sampling methods surveyed in Section 6 are all bound to sample goals within the distribution of known effects." | supports | not_directional |
| C6 | The survey identifies one approach, the IMAGINE algorithm, as opening a path towards creative goals beyond past experience, using linguistic goal representations and the compositionality of language. | §7.3, p. 1182 | "In this survey, one approach opened a path in this direction. The imagine algorithm uses linguistic goal representation learned via social supervision and leverages the compositionality of language to imagine creative goals beyond its past experience" | supports | not_directional |
| C7 | The authors argue autotelic agents should be immersed in socio-cultural environments, where in contact with humans they could learn to represent goals that humans and society care about. | §8, p. 1184 | "Autotelic agents should nonetheless be immersed in complex socio-cultural environment, just like humans are. In contact with humans, they could learn to represent goals that humans and society care about." | supports | not_directional |
| C8 | In the generic RL-IMGEP loop, agents first observe the context, then sample a goal from their goal-sampling policy, and only then does the interaction start. | §3.3, Algorithm 1 description | "Starting from randomly initialized modules and memory, rl-imgep agents enter a standard rl interaction loop. They first observe the context (initial state), then sample a goal from their goal sampling policy. Then starts the proper interaction." | supports | not_directional |

*Blind check (2026-12-11).* An independent judge, shown only each claim and its verbatim passage, re-checked every row after the first pass's disagreements were fixed by lengthening passages or narrowing claims; rows still disputed were narrowed again and re-judged. It agreed with every row.

## Limitations
Stated: open challenges include goal diversity, goal representation, creative goals, skill composition and socio-cultural learning (§7). Identified: the framework is about *skill acquisition*, so the value of a goal is its contribution to competence or learning, not its usefulness to anyone; goals are episodic (sampled at the start of each episode, Algorithm 1), so persistence of a goal across long periods and the question of when to abandon a pursued goal mid-episode are not treated; evaluation of open-ended agents is acknowledged to be hard (§3.2). The challenge numbering in §7 skips #5 (§7.5 is headed "Challenge #6"), an editorial slip in v7.

## Critical assessment
*Interpretation.* The survey is the best map of how *objective origination* has been formalised, and its learning-progress criterion is the most principled answer in the literature to "which self-set goal is worth pursuing now": the one where effort is currently converting into improvement. Its transfer to Elio is limited because Elio's objectives are mostly epistemic and practical (investigate a question, maintain a commitment), not motor skills, and because goal selection here is per episode with no notion of a commitment that outlives a reset. The paper's closing metaphor of the agent as "a curious scientist" that "could decide of its own agenda" (§8) is aspirational; nothing surveyed demonstrates it.

## Relevance to Elio
- Gives Elio a candidate criterion for proposing activity: prefer objectives with measurable *learning progress*, and deprioritise those that are trivially done, currently too hard, or impossible. That bears on "avoid repetitive or low-value activity" in [[03 - Experiments/Agency/Experiment - Self-Initiated Activity|Experiment - Self-Initiated Activity]] (hypothesis, untested for language agents).
- Complements [[Curiosity-driven Exploration - Pathak et al. 2017]] (knowledge-based intrinsic motivation) with competence-based motivation and explicit goal selection.
- Relates to [[01 - Vision & Philosophy/Values and Motivations|Values and Motivations]]: intrinsic motivation as an engineered drive, which the survey grounds socially rather than in fixed external reward.

## Useful quotations or passages
- "Just like children, agents must be autotelic, i.e. they should learn to represent, generate, pursue and master their own goals." (§3.1, p. 1167).
- "In this survey, we call autotelic any architecture where the agent selects its own goals" (§3.3, p. 1169).
- "Goal sampling methods surveyed in Section 6 are all bound to sample goals within the distribution of known effects." (§7.3, p. 1182).

## Related
- [[OMNI - Zhang et al. 2023]]
- [[Voyager - Wang et al. 2023]]
- [[Curiosity-driven Exploration - Pathak et al. 2017]]
- [[Literature Synthesis - Self-Initiated Activity and Intention Persistence]]
