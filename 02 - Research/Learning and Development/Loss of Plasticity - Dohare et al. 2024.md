---
title: "Loss of Plasticity - Dohare et al. 2024"
type: literature
status: investigating
created: "2026-12-10"
updated: "2026-12-11"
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

Accessed: 2026-12-10. Version read: published Nature full text via Europe PMC (PMC11338828, keyword-targeted extraction of the main text, figure captions, Methods and Extended Data captions). The earlier arXiv preprint (2306.13812v3, "Maintaining Plasticity in Deep Continual Learning") was also skimmed; where they differ, the Nature numbers are used (e.g. "up to 88%" in Nature versus "89%" in the preprint abstract). Re-checked 2026-12-11 against the full Europe PMC XML text for the claim-verification table.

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
- Methods that keep weights small (L2, Shrink and Perturb) and continual backpropagation maintained plasticity on Continual ImageNet; with L2 the network kept improving over at least 5,000 tasks (Fig. 1c). On Online Permuted MNIST only continual backpropagation kept a high effective rank, low weight magnitude and few dead units (Extended Data Fig. 3).
- PPO fails catastrophically on the changing-friction Ant; a tuned Adam helps partly; the Fig. 3c caption says adding continual backpropagation or L2 regularisation is necessary to perform well indefinitely. In these reinforcement-learning runs continual backpropagation was applied together with L2 (Fig. 3c; main text).
- The authors conclude gradient descent alone is not enough for sustained learning; a random, non-gradient source of variability is needed (abstract).

## Claim verification

Checked on 2026-12-11 against the Nature full text (Europe PMC full-text XML for PMC11338828).

| Claim ID | Claim | Locator | Verbatim passage | Support | Direction |
|---|---|---|---|---|---|
| C1 | Standard deep-learning methods gradually lose plasticity in continual learning until they learn no better than a shallow network. | Abstract | "standard deep-learning methods gradually lose plasticity in continual-learning settings until they learn no better than a shallow network" | supports | negative |
| C2 | In a sequence of binary ImageNet classification tasks, networks trained with conventional backpropagation reached up to 88% on early tasks but by the 2,000th task had lost substantial plasticity at every step size. | Fig. 1 caption and main text (Continual ImageNet) | "In a sequence of binary classification tasks using ImageNet pictures (a), the conventional backpropagation algorithm loses plasticity at all step sizes (b), whereas the continual backpropagation, L2 regularization and Shrink and Perturb algorithms maintain plasticity, apparently indefinitely (c). All results are averaged over 30 runs; the solid lines represent the mean and the shaded regions correspond to ±1 standard error. Although these networks learned up to 88% correct on the test set of the early tasks (Fig. 1b, left panel), by the 2,000th task, they had lost substantial plasticity for all values of the step-size parameter (right panel)." | supports | negative |
| C3 | For a well-tuned network, performance first improves and then falls to near or below the linear baseline. | Main text, Continual ImageNet | "for a well-tuned network, performance first improves and then falls substantially, ending near or below the linear baseline" | supports | negative |
| C4 | On Online Permuted MNIST, performance loss comes with many more dead units: at step size 0.01, up to 25% of units die after 800 tasks. | Methods; Extended Data Fig. 3c | "In our experiments on the Online Permuted MNIST problem, the deterioration of online performance is accompanied by a large increase in the number of dead units (left panel of Extended Data Fig. 3c). For the step size of 0.01, up to 25% of units die after 800 tasks." | supports | negative |
| C5 | Loss of plasticity is correlated with growing weight magnitude, falling effective rank and more dead units. | Methods | "loss of plasticity is correlated with an increase in weight magnitude, a decrease in the effective rank of the representation and an increase in the fraction of dead units" | supports | not_directional |
| C6 | Augmenting backpropagation with L2 regularisation let the network keep improving its learning performance over at least 5,000 tasks. | Main text, Fig. 1c (Continual ImageNet) | "L2 regularization adds a penalty for large weights; augmenting backpropagation with this enabled the network to continue improving its learning performance over at least 5,000 tasks." | supports | positive |
| C7 | Among the algorithms compared, only continual backpropagation keeps a high effective rank, low weight magnitude and low percentage of dead units. | Extended Data Fig. 3 caption (Online Permuted MNIST) | "Centre left, over time, the percentage of dead units increases in all methods except for continual backpropagation; it has almost zero dead units throughout learning. Centre right, the average magnitude of the weights increases over time for all methods except for L2 regularization, Shrink and Perturb and continual backpropagation. These are also the three best-performing methods, which suggests that small weights are important for fast learning. Right, the effective rank of the representation of all methods drops over time. However, continual backpropagation maintains a higher effective rank than both backpropagation and Shrink and Perturb. Among all the algorithms, only continual backpropagation maintains a high effective rank, low weight magnitude and low percentage of dead units." | supports | positive |
| C8 | On an ant problem whose ground friction changes every 2 million time steps, standard PPO fails catastrophically; custom-tuned Adam reduces the failure, but continual backpropagation or L2 regularisation is needed to perform well indefinitely. | Fig. 3b,c caption | "b, Here we use a version of the ant problem in which the friction on contact with the ground is abruptly changed every 2 million time steps. c, The standard PPO learning algorithm fails catastrophically on the non-stationary ant problem. If the optimizer of PPO (Adam) is tuned in a custom way, then the failure is less severe, but adding continual backpropagation or L2 regularization is necessary to perform well indefinitely." | supports | mixed |
| C9 | In the reinforcement-learning experiments, continual backpropagation was applied together with L2 regularisation. | Main text, reinforcement learning | "In reinforcement learning, continual backpropagation was applied together with L2 regularization" | supports | not_directional |
| C10 | The authors conclude that sustained deep learning needs a random, non-gradient component. | Abstract | "sustained deep learning requires a random, non-gradient component to maintain variability and plasticity" | supports | not_directional |

*Blind check (2026-12-11).* An independent judge, shown only each claim and its verbatim passage, re-checked every row in a second pass after the first pass's disagreements were fixed by lengthening passages or narrowing claims. It agreed on support for every row; two direction labels were changed to the judge's.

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
