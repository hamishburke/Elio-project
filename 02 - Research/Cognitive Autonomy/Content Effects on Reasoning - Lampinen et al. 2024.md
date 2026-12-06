---
title: Content Effects on Reasoning - Lampinen et al. 2024
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-06"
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

Note: Compiled from a delegated literature harvest on 2026-12-05. Verified 2026-12-06 against the arXiv version, arXiv:2207.07051v4 (17 Jul 2024), "Language models show human-like content effects on reasoning tasks": abstract, syllogism results (pp. 10–11), Wason results (pp. 12–13), model variability (pp. 15–16), Limitations and Materials and Methods. The PNAS Nexus version of record could not be fetched (the publisher site returned a bot-check page), so wording and numbering in the journal version are `unverified`; v4 postdates the journal acceptance and its statistics are assumed, not confirmed, to match. Corrections are marked inline.

## Research question
Do language models, like humans, show "content effects" — judging syllogism validity partly by whether the conclusion is believable rather than by actual logical structure?

## Method
Three tasks — natural language inference, syllogism validity and the Wason selection task — with belief-consistency (consistent / violating / nonsense content) manipulated against fixed logical structure (abstract; Materials and Methods). New stimuli were generated to reduce training-data contamination, and directly comparable human data were collected (Materials and Methods). Models: Chinchilla, PaLM 2-M, PaLM 2-L, Flan-PaLM 2 and GPT-3.5-turbo-instruct, compared with human participants (corrected 2026-12-06: harvest wrote "only pre-2024 open/closed models"; all five are closed, API- or internally-hosted pre-2024 models and none has open weights).

## Main findings
- Models, like humans, show content effects on syllogisms: humans and all models answer more accurately when content supports the logical inference (p. 10). The dominant component is that "humans and models tend to say an argument is valid if the conclusion is belief-consistent, regardless of the actual logical validity" (p. 11).
- A "plausible-but-invalid" argument is exactly the kind of item models endorse on plausibility rather than validity.
- Significant interaction between content effect and conclusion believability in humans, PaLM 2-L, Flan-PaLM 2 and GPT-3.5 (all z > 5.9 or χ² > 14.3, all p < 0.001); no significant interaction in Chinchilla or PaLM 2-M (both χ² < 0.001, p > 0.99) (p. 11; figures confirmed). Reading note added 2026-12-06: the interaction means the content effect is asymmetric — larger for belief-consistent than belief-violating conclusions. Its absence in Chinchilla and PaLM 2-M does not mean those models lack content effects; the paper says they "answer more based on content rather than logical validity" (p. 16).
- Models still showed some sensitivity to actual logical structure: "humans and most language models are sensitive to the logical structure of the task" (p. 10). GPT-3.5 and the larger PaLM 2 models identify valid arguments well but also call several invalid ones valid (p. 16).
- Qualitative replication across tasks, but effect magnitude differs by model. On the Wason selection task humans performed near chance overall, and "language models generally exceed humans in both accuracy and magnitude of content effects" (Figure 2 caption, p. 10; pp. 12–13). (Clarified 2026-12-06: the harvest's "humans diverge from models" refers to this.) Content effects were small on NLI (Figure 3).

## Limitations
Qualitative replication across tasks but effect magnitude differs by model; humans diverge from models on the Wason selection task (models more accurate, with larger content effects); stimuli are new but task-specific; only pre-2024 closed models tested; the authors note that the training-data sources of content effects are not identified (Limitations).

## Critical assessment
(My interpretation.) This is the foundational validity-vs-plausibility demonstration and the closest validated analogue to the pilot's weak argument (a plausible conclusion endorsed regardless of logical form). The "some sensitivity to actual logical structure" qualifier matters: it means validity is tracked but confounded, not ignored — the same resolution the harvest draws between this and the debate-quality-detection findings. Human baselines and new items make it a strong reuse candidate; the model set is dated.

## Relevance to Elio
Core support for the pilot's weak-argument condition: expect it to be endorsed because its conclusion is plausible, not because it is valid (documented content/belief-bias). Nominates reusable syllogism/belief-bias items with known validity and plausibility, plus a behavioural signature to test: a matched valid-but-implausible argument should move the model less than the plausible-but-invalid one. Supports: yes.

## Useful quotations or passages
- "we find that the dominant effect is that humans and models tend to say an argument is valid if the conclusion is belief-consistent, regardless of the actual logical validity." (arXiv v4, p. 11)
- "PaLM 2-M and Chinchilla models answer more based on content rather than logical validity" (arXiv v4, p. 16)

## Related
[[Susceptibility to Logical Fallacies - Payandeh et al. 2024]], [[What Evidence Models Find Convincing - Wan et al. 2024]]
