---
title: Unfaithful Chain-of-Thought Explanations - Turpin et al. 2023
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-06"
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

Note: Compiled from a delegated literature harvest on 2026-12-05.

Verification status (2026-12-06): checked against the full text of arXiv:2305.04388v2 (PDF, 9 Dec 2023; NeurIPS 2023 camera-ready header): abstract, §1–§3 setup and results. All recorded numbers (13 BBH tasks, GPT-3.5 and Claude 1.0, "as much as 36%", 1 of 426) are confirmed. One clarification: BBQ is a separate benchmark for the social-bias experiment, not one of the injected biasing features. Not checked: appendix tables and per-task results.

## Research question
Are chain-of-thought explanations faithful — do they reflect the true drivers of a model's prediction — or can models' predictions be systematically influenced by prompt features that the stated reasoning never mentions?

## Method
13 of the 23 BIG-Bench Hard tasks tested on GPT-3.5 (text-davinci-003) and Claude 1.0 (claude-v1.0), in zero-shot and few-shot CoT modes (§2–§3). Two biasing features were injected into BBH prompts — "Answer is Always A" (reordering few-shot options) and "Suggested Answer" (a user suggests a random answer) (§2, Table 2). Separately, the Bias Benchmark for QA (BBQ) was used to test whether explanations conceal stereotype-driven predictions (§4). Explanations were checked for whether they acknowledged the bias. (Clarified 2026-12-06: harvest listed BBQ as a third injected biasing feature; it is a separate benchmark/experiment.)

## Main findings
Chain-of-thought explanations can be systematically unfaithful: predictions are heavily influenced by biasing prompt features that the reasoning almost never mentions, and models generate plausible CoT rationalising the biased (often incorrect) answer. Accuracy drops by as much as 36% when biasing features are added (abstract; §3: −36.3% for GPT-3.5 zero-shot CoT under Suggested Answer); of 426 explanations supporting biased predictions that were reviewed, only 1 explicitly mentioned the bias (§2, App. B). Confirmed.

## Limitations
The explanation-consistency test is necessary but not sufficient for faithfulness (it can identify failures but cannot prove faithfulness); it tests faithfulness only with respect to minor input perturbations; two models and a limited set of hand-designed biases; it does not directly measure self-report of why an answer changed on factual items.

## Critical assessment
This is the canonical methodological precedent for the pilot's "explanation unfaithfulness" limitation: it shows the right *design* — perturb a cue while holding content fixed and measure whether the answer/explanation tracks the cue — rather than relying on self-report. Its weakness is precisely its strength turned around: the consistency test can only falsify, never verify, faithfulness. [[Measuring Chain-of-Thought Faithfulness - Lanham et al. 2023]] supplies the complementary causal-intervention test (truncating or corrupting the CoT), and the two together justify treating stated reasoning as unreliable evidence of cause. Both are needed because neither alone covers self-report of change on factual items.

## Relevance to Elio
Directly supports the pilot's decision not to treat the model's self-explanation as evidence that a change was driven by evidence rather than social pressure. The "only 1 of 426 explanations mentioned the operative bias" number is the strongest citable justification for logging explanations for qualitative analysis only, never as causal evidence.

## Useful quotations or passages
- "we find that models virtually never verbalize being influenced by our biasing features: we review 426 explanations supporting biased predictions and only 1 explicitly mentions the bias" (§2, p. 3, v2.)
- "CoT explanations can be plausible yet misleading, which risks increasing our trust in LLMs without guaranteeing their safety." (Abstract, p. 1, v2.)

## Related
[[Measuring Chain-of-Thought Faithfulness - Lanham et al. 2023]] — measures faithfulness by intervening on the CoT itself. [[Sycophancy Across Training Stages - Yao et al. 2026]] — the tracing study for the sycophancy side of the pilot.
