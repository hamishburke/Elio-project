---
title: "Curiosity-driven Exploration - Pathak et al. 2017"
type: literature
status: investigating
created: 2026-12-06
updated: 2026-12-06
authors: [Deepak Pathak, Pulkit Agrawal, Alexei A. Efros, Trevor Darrell]
year: 2017
doi: 10.48550/arXiv.1705.05363
url: https://arxiv.org/abs/1705.05363
tags: [intrinsic-motivation, curiosity, exploration, reinforcement-learning, self-supervised]
related: []
---

# Curiosity-driven Exploration - Pathak et al. 2017

## Citation
Pathak, D., Agrawal, P., Efros, A. A., & Darrell, T. (2017). *Curiosity-driven Exploration by Self-supervised Prediction*. In Proceedings of the 34th International Conference on Machine Learning (ICML 2017), PMLR 70. arXiv:1705.05363. https://arxiv.org/abs/1705.05363. Accessed: 2026-12-06. (Page range not verified; cite by proceedings/volume.)

## Research question
Can curiosity, formalised as an intrinsic reward, let an agent explore and learn useful skills when extrinsic rewards are extremely sparse or entirely absent?

## Method
An Intrinsic Curiosity Module (ICM). Curiosity is defined as the error in the agent's ability to predict the consequence of *its own* actions, computed in a visual feature space learned by a self-supervised inverse-dynamics model rather than in raw pixels. The forward-model prediction error supplies the intrinsic reward. Evaluated in VizDoom and Super Mario Bros under three settings: sparse extrinsic reward, no extrinsic reward at all, and generalisation to unseen levels.

## Main findings
- With sparse extrinsic reward, curiosity yields far fewer environment interactions to reach the goal.
- With no extrinsic reward, curiosity still drives efficient exploration ("RL without rewards").
- Knowledge gained earlier transfers: on unseen levels the agent explores new places much faster than from scratch.
- Measuring prediction error in an action-relevant learned feature space "ignores the aspects of the environment that cannot affect the agent," mitigating distraction by uncontrollable stimuli.

## Limitations
- Evaluated only on two game domains (VizDoom, Super Mario Bros); low-level visual control, not language or symbolic tasks.
- Prediction-error curiosity is vulnerable to stochastic or unlearnable novelty (the well-known "noisy TV" problem); inverse dynamics reduces but does not eliminate this.
- It is a mechanism for *exploration*, not an account of values, preferences or governance.
- Pre-deep-RL-agent era: single-agent, no memory, no persistent objectives.

## Critical assessment
*Interpretation.* This is the canonical concrete demonstration that an intrinsic reward can drive self-initiated behaviour - the motivation primitive Elio would need for self-directed objectives. The reusable design idea is that novelty should be measured in a learned, *action-relevant* feature space so the agent attends to what it can actually control. But curiosity optimises for surprise, which is orthogonal to (and can actively conflict with) an agent's intended values: an agent that maximises curiosity may seek out the very situations its governance rules forbid. Treat it as one half of the area - motivation - that must be constrained by the other half (value specification and corrigibility).

## Relevance to Elio
Supplies a trainable mechanism for self-initiated exploration and skill acquisition, i.e. the "self-initiated objectives" thread of the project. Its "ignore the uncontrollable" principle maps onto focusing a persistent agent on states it can act on. Does not itself address memory, identity or value alignment; combine with [[Constitutional AI - Bai et al. 2022]] and [[Corrigibility - Soares et al. 2015]].

## Useful quotations or passages
- "curiosity can serve as an intrinsic reward signal to enable the agent to explore its environment and learn skills that might be useful later in its life."
- "ignores the aspects of the environment that cannot affect the agent."

## Related
- [[Constitutional AI - Bai et al. 2022]]
- [[Corrigibility - Soares et al. 2015]]
