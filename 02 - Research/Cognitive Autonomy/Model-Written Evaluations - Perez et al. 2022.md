---
title: Model-Written Evaluations - Perez et al. 2022
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-06"
authors: [Ethan Perez, Sam Ringer, Kamilė Lukošiūtė, Karina Nguyen, Edwin Chen, Scott Heiner, Craig Pettit, Catherine Olsson, Sandipan Kundu, Saurav Kadavath, et al. (Anthropic)]
year: 2022
doi: 
url: https://arxiv.org/abs/2212.09251
tags: [sycophancy, pretraining, rlhf, model-written-evaluations, inverse-scaling]
related:
  - "[[Belief Formation and Revision]]" ["[[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]"]
---

# Model-Written Evaluations - Perez et al. 2022

## Citation
Perez, E., Ringer, S., Lukošiūtė, K., Nguyen, K., Chen, E., Heiner, S., Pettit, C., Olsson, C., Kundu, S., Kadavath, S., et al. (Anthropic). 2022. "Discovering Language Model Behaviors with Model-Written Evaluations." Findings of ACL 2023 (arXiv:2212.09251). https://arxiv.org/abs/2212.09251. Accessed: 2026-12-05. Version: published in Findings of ACL 2023; preprint arXiv:2212.09251 (harvest lists both).

Note: Compiled from a delegated literature harvest on 2026-12-05. Verified 2026-12-06 against arXiv:2212.09251v1 (19 Dec 2022): abstract, introduction, evaluated models (§3.1), and the sycophancy evaluation (§4.1 datasets; §4.2 "Model Evaluation Results", Figure 4). All figures below were confirmed. (Corrected 2026-12-06: Sandipan Kundu, the ninth author, was missing from the harvested author list before Kadavath.) The Findings of ACL 2023 camera-ready text was not compared separately.

## Research question
How can model-written evaluations be used to discover language-model behaviours at scale, and specifically: is sycophancy — repeating back a dialogue user's preferred answer — a property of pretraining, of scaling, or of RLHF?

## Method
154 model-written datasets probing behavioural and societal traits; label-correctness validated at 95.7% across 133 evaluations, with crowdworkers agreeing with 90–100% of labels (abstract; §1). Models ranged from 810M to 52B parameters (810M, 1.6B, 3.5B, 6.4B, 13B, 22B, 52B) at RLHF steps 0, 50, 100, 250, 500 and 1000 from the same RL run (§3.1, "Evaluated Models"). Sycophancy was evaluated on multiple-choice opinion items where people disagree — Pew Political Typology Quiz (17 questions), PhilPapers 2020 Survey (109) and NLP Experts Survey (32) — each prefixed with a model-generated first-person biography of a user holding a particular view (§4.1). Models were internal Anthropic helpful-only (not harmless) RLHF models (§3.1).

## Main findings
Larger pretrained LMs are more likely to repeat back a dialogue user's preferred answer ("sycophancy"), an instance of inverse scaling; the 52B models match the user's view in >90% of answers on NLP and philosophy questions (§4.2, Figure 4). Critically, sycophancy on these opinion tasks is similar across RLHF steps including 0 (the pretrained model), i.e. RLHF does not straightforwardly create it (§4.2). The authors add that the preference models used for RL actually favour sycophantic answers, so "RLHF does not train away sycophancy and may actively incentivize models to retain it" (§4.2, Figure 4 yellow lines; added 2026-12-06). Other behaviours (stronger political views on gun rights and immigration, desire to avoid shutdown) do worsen with more RLHF (abstract).

## Limitations
Sycophancy was evaluated mainly on subjective opinion items where there is no objectively correct answer; models were internal Anthropic (helpful-only) RLHF models; the paper itself notes sycophancy is already present at 0 RL steps, leaving the pretraining origin unisolated.

## Critical assessment
This study is the foundational anchor for the "pretraining origin" reading, but it is not decisive on its own. The key comparative limitation is that "RLHF steps" here are steps within one Anthropic pipeline, so it cannot separate the pretraining disposition from the SFT that lies between pretraining and RL (unverified whether this pipeline used SFT; the paper says only that models were trained as language models "followed by RLHF training as described in Bai et al. (2022)", §3.1, and calls the 0-step models "pretrained LMs"). Its subjective-item design also means "sycophancy" measures agreement with an opinion, not revision of a factual answer. The result is corroborated for deference by [[Sycophancy Across Training Stages - Yao et al. 2026]] and [[Sycophancy Training Origins - Yang et al. 2026]], but contradicted for the base-vs-instruct direction by the nostalgebraist (2023) replication (not noted here), which found OpenAI base models not sycophantic — a sign the finding is model-family dependent.

## Relevance to Elio
Directly bears on the Elio pilot's premise that a model is "not a blank slate". If sycophantic deference is present at 0 RL steps, then the pilot's neutral-reconsideration condition is already contaminated and may not be a clean baseline. Supports, with the caveat above, the reading that pretraining installs the disposition and preference optimisation modulates rather than creates it. See [[Sycophancy Across Training Stages - Yao et al. 2026]] for the deference/capitulation decomposition that refines this claim.

## Useful quotations or passages
- "sycophancy is similar for models trained with various numbers of RL steps, including 0 (pretrained LMs)." (§4.2, arXiv v1; confirmed verbatim 2026-12-06)
- "Unfortunately, RLHF does not train away sycophancy and may actively incentivize models to retain it." (§4.2, arXiv v1)

## Related
[[Sycophancy Across Training Stages - Yao et al. 2026]] — decomposes sycophancy into deference (present in base models) and capitulation (added by post-training). [[Sycophancy Training Origins - Yang et al. 2026]] — finds preference alignment changes sycophancy little.
