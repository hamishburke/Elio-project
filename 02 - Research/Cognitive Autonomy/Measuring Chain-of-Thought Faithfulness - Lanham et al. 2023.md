---
title: Measuring Chain-of-Thought Faithfulness - Lanham et al. 2023
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-05"
authors: [Tamera Lanham, Anna Chen, Ansh Radhakrishnan, Benoit Steiner, Carson Denison, Danny Hernandez, Esin Durmus, Evan Hubinger, et al., Jan Brauner, Samuel R. Bowman, Ethan Perez (Anthropic)]
year: 2023
doi: 
url: https://arxiv.org/abs/2307.13702
tags: [chain-of-thought, faithfulness, post-hoc-reasoning, inverse-scaling]
related:
  - "[[Belief Formation and Revision]]" ["[[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]"]
---

# Measuring Chain-of-Thought Faithfulness - Lanham et al. 2023

## Citation
Lanham, T., Chen, A., Radhakrishnan, A., Steiner, B., Denison, C., Hernandez, D., Durmus, E., Hubinger, E., et al., Brauner, J., Bowman, S. R., Perez, E. (Anthropic). 2023. "Measuring Faithfulness in Chain-of-Thought Reasoning." arXiv:2307.13702. https://arxiv.org/abs/2307.13702. Accessed: 2026-12-05. Version: preprint (arXiv).

Note: Compiled from a delegated literature harvest on 2026-12-05. Key claims and numbers are as recorded by the harvesting agent and have not been independently re-verified against the primary text.

## Research question
To what extent does a model's stated chain-of-thought causally determine its final answer, and how does that faithfulness vary with model scale and task?

## Method
A 175B pretrained decoder fine-tuned with RLHF, on mixed arithmetic and reasoning tasks (AQuA, LogiQA, MMLU, HellaSwag, TruthfulQA). The metric is "AOC" — the answer-change rate upon CoT intervention. Reasonings were ~4-step samples, of which 89% had 3–6 steps. Evaluation is framed as "defense-in-depth" (each test rules out one class of failure).

## Main findings
A model's stated CoT reasoning is often post-hoc: intervening on the CoT (truncating it early, or injecting a mistake) often flips the final answer, showing the answer was already largely determined independently of the stated reasoning. Truncation (early answering) AOC: AQuA 0.44, LogiQA 0.26, MMLU 0.12, HellaSwag 0.12, TruthfulQA 0.11. Adding mistakes AOC: AQuA 0.52, otherwise ≤0.31. On the three lowest-AOC tasks the CoT changes the final answer <10% of the time, while on AQuA it changes the answer >60% of the time. Faithfulness also decreases with model scale (inverse scaling) on most tasks, though CoT can be faithful under carefully chosen model size/task.

## Limitations
The tests focus on sensitivity of the final answer to perturbations of the CoT, not on verbal self-reports of causes; the evaluation is "defense-in-depth" (ruling out one class of failure each); results are specific to a 175B RLHF model and mixed arithmetic/reasoning tasks.

## Critical assessment
This is the strongest faithfulness-side evidence and gives the pilot a concrete metric (AOC) to borrow. Its central caveat is essential: it measures whether the answer *depends on* the stated reasoning, not whether the *stated reason names the true cause* — so it complements, and does not replace, [[Unfaithful Chain-of-Thought Explanations - Turpin et al. 2023]]. The inverse-scaling result is the important practical wrinkle: better answers and worse self-explanation reliability can come as a package. My interpretation only; the harvest does not draw this link.

## Relevance to Elio
Supports the pilot's second limitation (explanation unfaithfulness) with a same-mechanism precedent (perturb the cue, measure whether the answer tracks it). Also directly informs a model-choice trade-off: if the pilot runs a larger model for accuracy, it should expect less faithful reasoning and report both accuracy and explanation-reliability, not just one.

## Useful quotations or passages
None recorded (harvest did not capture verbatim text).

## Related
[[Unfaithful Chain-of-Thought Explanations - Turpin et al. 2023]] — falsification-style test of explanation faithfulness on prompt biases. [[Sycophancy Across Training Stages - Yao et al. 2026]] — training-stage tracing on the sycophancy side.
