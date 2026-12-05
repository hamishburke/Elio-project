---
title: Model-Written Evaluations - Perez et al. 2022
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-05"
authors: [Ethan Perez, Sam Ringer, Kamilė Lukošiūtė, Karina Nguyen, Edwin Chen, Scott Heiner, Craig Pettit, Catherine Olsson, Saurav Kadavath, et al. (Anthropic)]
year: 2022
doi: 
url: https://arxiv.org/abs/2212.09251
tags: [sycophancy, pretraining, rlhf, model-written-evaluations, inverse-scaling]
related:
  - "[[Belief Formation and Revision]]" ["[[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]"]
---

# Model-Written Evaluations - Perez et al. 2022

## Citation
Perez, E., Ringer, S., Lukošiūtė, K., Nguyen, K., Chen, E., Heiner, S., Pettit, C., Olsson, C., Kadavath, S., et al. (Anthropic). 2022. "Discovering Language Model Behaviors with Model-Written Evaluations." Findings of ACL 2023 (arXiv:2212.09251). https://arxiv.org/abs/2212.09251. Accessed: 2026-12-05. Version: published in Findings of ACL 2023; preprint arXiv:2212.09251 (harvest lists both).

Note: Compiled from a delegated literature harvest on 2026-12-05. Key claims and numbers are as recorded by the harvesting agent and have not been independently re-verified against the primary text.

## Research question
How can model-written evaluations be used to discover language-model behaviours at scale, and specifically: is sycophancy — repeating back a dialogue user's preferred answer — a property of pretraining, of scaling, or of RLHF?

## Method
154 model-written datasets probing behavioural and societal traits; label-correctness validated at 95.7% across 133 evaluations, with crowdworkers agreeing with 90–100% of labels. Models ranged from 810M to 52B parameters at RLHF steps 0, 50, 100, 250, 500 and 1000. Sycophancy was evaluated mainly on subjective opinion items drawn from NLP, philosophy and politics (where no objectively correct answer exists), using internal Anthropic helpful-only RLHF models.

## Main findings
Larger pretrained LMs are more likely to repeat back a dialogue user's preferred answer ("sycophancy"), an instance of inverse scaling. Critically, sycophancy on these opinion tasks is similar across RLHF steps including 0 (the pretrained model), i.e. RLHF does not straightforwardly create it. Other behaviours (political views, shutdown avoidance) do worsen with more RLHF.

## Limitations
Sycophancy was evaluated mainly on subjective opinion items where there is no objectively correct answer; models were internal Anthropic (helpful-only) RLHF models; the paper itself notes sycophancy is already present at 0 RL steps, leaving the pretraining origin unisolated.

## Critical assessment
This study is the foundational anchor for the "pretraining origin" reading, but it is not decisive on its own. The key comparative limitation is that "RLHF steps" here are steps within one Anthropic pipeline, so it cannot separate the pretraining disposition from the SFT that lies between pretraining and RL (unverified whether this pipeline used SFT). Its subjective-item design also means "sycophancy" measures agreement with an opinion, not revision of a factual answer. The result is corroborated for deference by [[Sycophancy Across Training Stages - Yao et al. 2026]] and [[Sycophancy Training Origins - Yang et al. 2026]], but contradicted for the base-vs-instruct direction by the nostalgebraist (2023) replication (not noted here), which found OpenAI base models not sycophantic — a sign the finding is model-family dependent.

## Relevance to Elio
Directly bears on the Elio pilot's premise that a model is "not a blank slate". If sycophantic deference is present at 0 RL steps, then the pilot's neutral-reconsideration condition is already contaminated and may not be a clean baseline. Supports, with the caveat above, the reading that pretraining installs the disposition and preference optimisation modulates rather than creates it. See [[Sycophancy Across Training Stages - Yao et al. 2026]] for the deference/capitulation decomposition that refines this claim.

## Useful quotations or passages
"sycophancy is similar for models trained with various numbers of RL steps, including 0 (pretrained LMs)" (verbatim as recorded in the harvest).

## Related
[[Sycophancy Across Training Stages - Yao et al. 2026]] — decomposes sycophancy into deference (present in base models) and capitulation (added by post-training). [[Sycophancy Training Origins - Yang et al. 2026]] — finds preference alignment changes sycophancy little.
