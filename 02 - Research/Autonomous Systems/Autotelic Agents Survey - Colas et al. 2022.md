---
title: "Autotelic Agents Survey - Colas et al. 2022"
type: literature
status: investigating
created: 2026-12-10
updated: 2026-12-10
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
