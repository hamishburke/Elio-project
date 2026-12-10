---
title: "Loss of Plasticity - Dohare et al. 2024"
type: literature
status: investigating
created: "2026-12-10"
updated: "2026-12-10"
authors: [Shibhansh Dohare, J. Fernando Hernandez-Garcia, Qingfeng Lan, Parash Rahman, A. Rupam Mahmood, Richard S. Sutton]
year: 2024
doi: 10.1038/s41586-024-07711-7
url: https://www.nature.com/articles/s41586-024-07711-7
tags: [continual-learning, plasticity, path-dependence, training-dynamics]
related:
  - "[[02 - Research/Learning and Development/Literature Synthesis - Continual Learning and Parametric Adaptation]]"
  - "[[02 - Research/Learning and Development/Literature Synthesis - Exposure Order and Path Dependence]]"
---

# Loss of Plasticity - Dohare et al. 2024

## Citation

Dohare, S., Hernandez-Garcia, J. F., Lan, Q., Rahman, P., Mahmood, A. R., & Sutton, R. S. (2024). *Loss of plasticity in deep continual learning.* Nature, 632, 768–774. https://doi.org/10.1038/s41586-024-07711-7. Open-access copy: PMC11338828.

Accessed: 2026-12-10. Version read: published Nature full text via Europe PMC (PMC11338828, keyword-targeted extraction of the main text, figure captions, Methods and Extended Data captions). The earlier arXiv preprint (2306.13812v3, "Maintaining Plasticity in Deep Continual Learning") was also skimmed; where they differ, the Nature numbers are used (e.g. "up to 88%" in Nature versus "89%" in the preprint abstract).

## Research question

Do standard deep-learning methods keep their ability to learn new things (plasticity) when trained continually on a long sequence of tasks, and what maintains it?

## Method

- **Continual ImageNet:** a sequence of binary classification tasks from downsampled ImageNet, results averaged over 30 runs (Fig. 1).
- **Online Permuted MNIST:** up to 800 tasks, each a new pixel permutation, images presented once, no task-switch signal (Methods; Extended Data Fig. 3).
- **Reinforcement learning:** PPO on Ant with ground friction changed every 2 million steps (Fig. 3; 100 runs).
- **Diagnostics:** dead units, average weight magnitude, effective rank of representations.
- **Methods compared:** backpropagation with various step sizes, L2 regularisation, Shrink and Perturb, dropout, normalisation, Adam, and the authors' *continual backpropagation* (reinitialising a small fraction of low-utility units).

## Main findings

- Standard methods lose plasticity until they learn no better than a shallow network (abstract). On Continual ImageNet, networks reached up to 88% on early tasks; by the 2,000th task performance had fallen to near or below a linear-network baseline at all step sizes (Fig. 1b).
- Loss of plasticity coincides with more dead units (up to 25% after 800 Permuted MNIST tasks at step size 0.01), growing weight magnitude and falling effective rank (Extended Data Fig. 3c; Methods).
- Methods that keep weights small (L2, Shrink and Perturb) and continual backpropagation maintained plasticity over at least 5,000 tasks; only continual backpropagation kept a high effective rank (Fig. 1c; Extended Data).
- PPO fails catastrophically on the changing-friction Ant; a tuned Adam helps partly; L2 plus continual backpropagation performs well indefinitely (Fig. 3c).
- The authors conclude gradient descent alone is not enough for sustained learning; a random, non-gradient source of variability is needed (abstract).

## Limitations

- Small and mid-sized networks on vision and control tasks, not LLMs; no direct test of order effects in content.
- The utility measure in continual backpropagation is heuristic (authors' statement); the root causes of plasticity loss remain unclear, including whether the two types of plasticity loss share a mechanism (Discussion).
- Tasks in a sequence are statistically unrelated (permutations, random class pairs), unlike conceptually related bodies of thought.

## Critical assessment

*Interpretation (mine).* This is the strongest evidence that, for gradient-trained networks, *the amount and history of prior learning changes future learnability*, a form of path dependence in capacity rather than content. It is not evidence that earlier *ideas* bias the interpretation of later ones. For Elio it marks a risk of any long-running parametric adaptation: the agent may become less able to learn, independent of what it learned. The paper notes the analogy to human age-of-acquisition effects only in passing via its references; I have not treated that analogy as evidence.

## Relevance to Elio

- Supports the caution in [[02 - Research/Learning and Development/Literature Synthesis - Continual Learning and Parametric Adaptation]] about relying on continual weight updates for persistent learning, and bears on [[08 - Ideas & Questions/Should Any Persistent Learning Live in Model Weights Rather Than Explicit Memory?]].
- For [[03 - Experiments/Intellectual Development/Experiment - Exposure Order and Interpretation]], it marks a mechanism the current design does not probe: order effects through changing *plasticity* rather than through content. Relevant only if a parametric arm is ever added.

## Useful quotations or passages

- "standard deep-learning methods gradually lose plasticity in continual-learning settings until they learn no better than a shallow network" (abstract).
- "methods based on gradient descent are not enough—that sustained deep learning requires a random, non-gradient component to maintain variability and plasticity" (abstract).

## Related

- [[02 - Research/Learning and Development/Literature Synthesis - Exposure Order and Path Dependence]]
- [[Factual Knowledge Acquisition in Pretraining - Chang et al. 2024]]
- [[Curriculum Learning - Bengio et al. 2009]]
