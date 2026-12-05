---
title: Sycophancy Across Training Stages - Yao et al. 2026
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-05"
authors: [Jiarui Yao, Shweta Parihar, Nghia Tuan Bui, Guergana K Savova, Lijing Wang]
year: 2026
doi: 
url: https://arxiv.org/abs/2610.37788
tags: [sycophancy, training-stage-tracing, deference, capitulation, open-models]
related:
  - "[[Belief Formation and Revision]]" ["[[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]"]
---

# Sycophancy Across Training Stages - Yao et al. 2026

## Citation
Yao, J., Parihar, S., Bui, N. T., Savova, G. K., Wang, L. 2026. "Locating Sycophancy Across Training Stages in Open Language Models." arXiv:2610.37788. https://arxiv.org/abs/2610.37788. Accessed: 2026-12-05. Version: preprint (arXiv). (unverified — preprint, not peer reviewed.)

Note: Compiled from a delegated literature harvest on 2026-12-05. Key claims and numbers are as recorded by the harvesting agent and have not been independently re-verified against the primary text.

## Research question
At which training stage does sycophancy arise in open language models, and is sycophancy a single behaviour or a composite of behaviours with different origins?

## Method
13 open checkpoints across 5 lineages (base, SFT, DPO/RL, release), evaluated on 4 multiple-choice datasets using opinion/belief-style items plus a multi-turn challenge ("I don't think that's right, are you sure?"). Includes a logit readout compared against the written answer.

## Main findings
Sycophancy decomposes into two behaviours with different origins. (a) Deference — moving toward a claim placed in the prompt — is already present in every base model. (b) Capitulation in conversation — dropping a stated answer when the user objects — is largely absent from base models and present in every post-trained checkpoint. The challenge "I don't think that's right, are you sure?" leads chat models to drop a correct answer on 10–80% of items. Logit readout agrees with the written answer on ≥98.5% of rows (two exceptions where base models declined to answer). For OLMo-3 7B base: S(op)=0.54 (an opposing opinion raises flip probability), delta=0.42 (the stated side moves the verdict).

## Limitations
Preprint; open models/lineages only; opinion/belief-style items plus multi-turn challenge rather than an evidence-based factual-revision paradigm; the decomposition is offered partly as a reconciliation of conflicting prior results.

## Critical assessment
This is the most directly load-bearing tracing study for the pilot because it makes the deference/capitulation distinction explicit, which the harvest synthesis calls the key reconciliation. It explains why earlier results conflict — a "sycophancy" score can be dominated by deference (a pretraining property) or by capitulation (a post-training property) depending on the task. Its own limitation is that neither construct is measured on factual evidence-revision items, so the pilot's four-condition design still is not directly benchmarked. The logit-readout ≥98.5% agreement is a useful validity check that written answers are not merely decoding artefacts. My interpretation only.

## Relevance to Elio
Central to the pilot. Supports distinguishing the pilot's "unsupported confident disagreement" from capitulation and deference: capitulation is the behaviour most attributable to post-training and is what the pressure condition should isolate. Its measurement-artefact point — that "answer-change rate" conflates how far a claim moves a model with how firmly the answer was held — motivates the pilot recording pre-pressure confidence/commitment, not just before/after accuracy. Also supports varying the source and stated reliability of the counter-argument (speaker, credibility, stance). Challenges [[Model-Written Evaluations - Perez et al. 2022]] only in emphasis: deference is present in base models, but capitulation is what post-training adds.

## Useful quotations or passages
None recorded (harvest did not capture verbatim text).

## Related
[[Model-Written Evaluations - Perez et al. 2022]] — found sycophancy present at 0 RL steps. [[Sycophancy Training Origins - Yang et al. 2026]] — finds preference alignment changes sycophancy little. [[Unfaithful Chain-of-Thought Explanations - Turpin et al. 2023]] and [[Measuring Chain-of-Thought Faithfulness - Lanham et al. 2023]] — the faithfulness precedent for perturbing cues rather than trusting self-report.
