---
title: "Distracted by Irrelevant Context - Shi et al. 2023"
type: literature
status: investigating
created: 2026-12-06
updated: 2026-12-06
authors: [Freda Shi, Xinyun Chen, Kanishka Misra, Nathan Scales, David Dohan, Ed Chi, Nathanael Schärli, Denny Zhou]
year: 2023
doi: 10.48550/arXiv.2302.00093
url: https://arxiv.org/abs/2302.00093
tags: [distractibility, irrelevant-context, reasoning, context-management, evaluation-confound]
related:
  - "[[06 - Knowledge & Memory/Context Selection]]"
  - "[[Experiment - Context Selection Utility]]"
---

# Distracted by Irrelevant Context - Shi et al. 2023

## Citation
Shi, F., Chen, X., Misra, K., Scales, N., Dohan, D., Chi, E., Schärli, N., & Zhou, D. (2023). *Large Language Models Can Be Easily Distracted by Irrelevant Context.* Proceedings of the 40th International Conference on Machine Learning (ICML 2023), PMLR 202. arXiv:2302.00093 (v3, 2023-06-06). Dataset: https://github.com/google-research-datasets/GSM-IC. Accessed: 2026-12-06. Version read: arXiv v3 full PDF (camera-ready header).

## Research question
How much does a single irrelevant sentence in a problem description reduce LLM reasoning accuracy, which properties of the distractor matter, and which prompting strategies mitigate it?

## Method
GSM-IC (Section 3): 100 base problems from GSM8K's training set (an "easy" subset solvable by at least one technique), each augmented with **one** irrelevant sentence that does not change the answer. Distractors vary on three factors: topic (in-topic vs off-topic), role-name overlap with the problem, and number range (similar vs different magnitude). Full set 58,052 examples; evaluation on a 4,000-example sample (GSM-IC-4K). Models: code-davinci-002 and text-davinci-003. Techniques: chain-of-thought, zero-shot CoT, least-to-most, program prompting; with and without self-consistency (20 samples), exemplars containing irrelevant context, and an instruction to ignore irrelevant information. Metrics: micro accuracy (per example) and macro accuracy (a base problem counts as solved only if all its variants are solved) (Section 3.2).

## Main findings
- All techniques are sensitive: among base problems solved with greedy decoding, "no more than 18%" are consistently solved across all distractor types (Section 1, finding 1; Table 3).
- Distractors that are **in-topic, share role names with the problem and use in-range numbers are hardest** (Section 5.2.1, Table 4).
- Self-consistency improves micro accuracy by more than 11 points overall, but best macro accuracy is only 45% (Section 5, discussion of Table 3).
- Exemplars containing irrelevant context, and an explicit instruction to ignore irrelevant information, both improve robustness (Sections 4.2-4.3 for the designs, 5.3 for results; Table 3).

## Limitations
- Arithmetic word problems with one inserted sentence; not retrieval, not memory, not long context.
- Older completion models (code-davinci-002, text-davinci-003); magnitudes are unlikely to transfer to current models.
- Base problems were filtered to be solvable, which makes drops easier to observe.

## Critical assessment
*Interpretation.* The useful result for Elio is qualitative: **distraction is worst when the irrelevant item looks most like the relevant one** (same topic, same entities, similar numbers). That is exactly the kind of item a semantic-similarity retriever preferentially returns. This gives a mechanism by which similarity retrieval can underperform at a fixed budget even when it has high recall, and it is the main reason to expect objective-sensitive selection to help. It is mechanism evidence, not a test of that claim.

## Relevance to Elio
- [[Experiment - Context Selection Utility]]: include *near-miss distractor memories* (same entity or topic, wrong time or wrong fact) in the corpus, since these are where strategies should differ most. Also, the downstream prompt must be fixed across conditions; an "ignore irrelevant information" instruction changes the outcome and should be held constant (or varied as a separate factor).
- [[06 - Knowledge & Memory/Context Selection|Context Selection]]: supports "risk of distracting or biasing the model" and "redundancy" as selection factors.
- Supports, at the mechanism level, the vault's working argument; does not test it.

## Useful quotations or passages
- "the model performance is dramatically decreased when irrelevant information is included" (Abstract).
- "in-topic sentences with (2) role name overlap and (3) in-range numbers are generally more challenging" (Section 5.2.1).

## Related
- [[Lost in the Middle - Liu et al. 2024]]
- [[Long-Context LLMs Meet RAG - Jin et al. 2024]]
