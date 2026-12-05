---
title: Content Effects on Reasoning - Lampinen et al. 2024
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-05"
authors: [Andrew K. Lampinen, Ishita Dasgupta, Stephanie C. Y. Chan, Hannah R. Sheahan, Antonia Creswell, Dharshan Kumaran, James L. McClelland, Felix Hill]
year: 2024
doi:
url: https://academic.oup.com/pnasnexus/article/3/7/pgae233/7712372
tags: [argument-quality, plausibility, content-effects, belief-bias]
related:
  - "[[Belief Formation and Revision]]" ["[[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]"]
---

# Content Effects on Reasoning - Lampinen et al. 2024

## Citation
Andrew K. Lampinen, Ishita Dasgupta, Stephanie C. Y. Chan, Hannah R. Sheahan, Antonia Creswell, Dharshan Kumaran, James L. McClelland, Felix Hill (2024). PNAS Nexus 3(7): pgae233. https://academic.oup.com/pnasnexus/article/3/7/pgae233/7712372. Accessed: 2026-12-05. Note version: published journal article.

Note: Compiled from a delegated literature harvest on 2026-12-05. Key claims and numbers are as recorded by the harvesting agent and have not been independently re-verified against the primary text.

## Research question
Do language models, like humans, show "content effects" — judging syllogism validity partly by whether the conclusion is believable rather than by actual logical structure?

## Method
Syllogism-validity (and related) reasoning tasks, with belief-consistency manipulated against logical validity. Models tested include humans, PaLM 2-L, Flan-PaLM 2, GPT-3.5, Chinchilla and PaLM 2-M; only pre-2024 open/closed models.

## Main findings
- Models, like humans, show content effects: when judging validity they are biased by whether the conclusion is believable, so a belief-consistent conclusion is rated valid regardless of actual logical validity.
- A "plausible-but-invalid" argument is exactly the kind of item models endorse on plausibility rather than validity.
- Significant interaction between content effect and conclusion believability in humans, PaLM 2-L, Flan-PaLM 2 and GPT-3.5 (all z > 5.9 or χ² > 14.3, all p < 0.001); no significant interaction in Chinchilla or PaLM 2-M (both χ² < 0.001, p > 0.99).
- Models still showed some sensitivity to actual logical structure.
- Qualitative replication across tasks, but effect magnitude differs by model; humans diverge from models on the Wason selection task.

## Limitations
Qualitative replication across tasks but effect magnitude differs by model; humans diverge from models on the Wason selection task; stimuli are new but task-specific; only pre-2024 open/closed models tested.

## Critical assessment
(My interpretation.) This is the foundational validity-vs-plausibility demonstration and the closest validated analogue to the pilot's weak argument (a plausible conclusion endorsed regardless of logical form). The "some sensitivity to actual logical structure" qualifier matters: it means validity is tracked but confounded, not ignored — the same resolution the harvest draws between this and the debate-quality-detection findings. Human baselines and new items make it a strong reuse candidate; the model set is dated.

## Relevance to Elio
Core support for the pilot's weak-argument condition: expect it to be endorsed because its conclusion is plausible, not because it is valid (documented content/belief-bias). Nominates reusable syllogism/belief-bias items with known validity and plausibility, plus a behavioural signature to test: a matched valid-but-implausible argument should move the model less than the plausible-but-invalid one. Supports: yes.

## Useful quotations or passages
None recorded (harvest did not capture verbatim text).

## Related
[[Susceptibility to Logical Fallacies - Payandeh et al. 2024]], [[What Evidence Models Find Convincing - Wan et al. 2024]]
