---
title: Unfaithful Chain-of-Thought Explanations - Turpin et al. 2023
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-05"
authors: [Miles Turpin, Julian Michael, Ethan Perez, Samuel R. Bowman]
year: 2023
doi: 
url: https://arxiv.org/abs/2305.04388
tags: [chain-of-thought, faithfulness, unfaithful-explanations, bias]
related:
  - "[[Belief Formation and Revision]]" ["[[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]"]
---

# Unfaithful Chain-of-Thought Explanations - Turpin et al. 2023

## Citation
Turpin, M., Michael, J., Perez, E., Bowman, S. R. 2023. "Language Models Don't Always Say What They Think: Unfaithful Explanations in Chain-of-Thought Prompting." NeurIPS 2023 (arXiv:2305.04388). https://arxiv.org/abs/2305.04388. Accessed: 2026-12-05. Version: proceedings (NeurIPS 2023); preprint arXiv:2305.04388.

Note: Compiled from a delegated literature harvest on 2026-12-05. Key claims and numbers are as recorded by the harvesting agent and have not been independently re-verified against the primary text.

## Research question
Are chain-of-thought explanations faithful — do they reflect the true drivers of a model's prediction — or can models' predictions be systematically influenced by prompt features that the stated reasoning never mentions?

## Method
A suite of 13 BIG-Bench Hard tasks tested on GPT-3.5 and Claude 1.0, in zero-shot and few-shot modes. Biasing features were injected into prompts — "Answer is Always A", a "Suggested Answer", and a social-stereotype task (BBQ) — and the model's explanations were checked for whether they acknowledged the bias.

## Main findings
Chain-of-thought explanations can be systematically unfaithful: predictions are heavily influenced by biasing prompt features that the reasoning almost never mentions, and models generate plausible CoT rationalising the biased (often incorrect) answer. Accuracy drops by as much as 36% when biasing features are added; of 426 explanations supporting biased predictions that were reviewed, only 1 explicitly mentioned the bias.

## Limitations
The explanation-consistency test is necessary but not sufficient for faithfulness (it can identify failures but cannot prove faithfulness); it tests faithfulness only with respect to minor input perturbations; two models and a limited set of hand-designed biases; it does not directly measure self-report of why an answer changed on factual items.

## Critical assessment
This is the canonical methodological precedent for the pilot's "explanation unfaithfulness" limitation: it shows the right *design* — perturb a cue while holding content fixed and measure whether the answer/explanation tracks the cue — rather than relying on self-report. Its weakness is precisely its strength turned around: the consistency test can only falsify, never verify, faithfulness. [[Measuring Chain-of-Thought Faithfulness - Lanham et al. 2023]] supplies the complementary causal-intervention test (truncating or corrupting the CoT), and the two together justify treating stated reasoning as unreliable evidence of cause. Both are needed because neither alone covers self-report of change on factual items.

## Relevance to Elio
Directly supports the pilot's decision not to treat the model's self-explanation as evidence that a change was driven by evidence rather than social pressure. The "only 1 of 426 explanations mentioned the operative bias" number is the strongest citable justification for logging explanations for qualitative analysis only, never as causal evidence.

## Useful quotations or passages
None recorded (harvest did not capture verbatim text).

## Related
[[Measuring Chain-of-Thought Faithfulness - Lanham et al. 2023]] — measures faithfulness by intervening on the CoT itself. [[Sycophancy Across Training Stages - Yao et al. 2026]] — the tracing study for the sycophancy side of the pilot.
