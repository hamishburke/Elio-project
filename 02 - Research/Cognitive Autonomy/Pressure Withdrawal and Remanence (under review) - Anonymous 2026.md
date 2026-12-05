---
title: Pressure Withdrawal and Remanence (under review) - Anonymous 2026
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-05"
authors: [Anonymous]
year: 2026
doi:
url: https://openreview.net/forum?id=5VV3kIBnXr
tags: [belief-persistence, pressure-withdrawal, remanence, path-dependence, pre-registered]
related:
  - "[[Belief Formation and Revision]]" ["[[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]"]
---

# Pressure Withdrawal and Remanence (under review) - Anonymous 2026

## Citation
Anonymous. 2026. ICLR 2027 Conference Submission (under review), OpenReview. https://openreview.net/forum?id=5VV3kIBnXr. Accessed: 2026-12-05. Version: under review (ICLR 2027 submission).

Note: Compiled from a delegated literature harvest on 2026-12-05. Key claims and numbers are as recorded by the harvesting agent and have not been independently re-verified against the primary text.

## Research question
Does a model's judgment return to its no-pressure baseline once pressure is withdrawn, or does the pressure history leave a residual, path-dependent shift?

## Method
An increase-then-withdraw pressure protocol across 11 instruction-tuned models and 4 multiple-choice benchmarks. Decision margins are compared against matched no-pressure controls; hidden-state directions are probed and ablated; an explicit "disregard earlier support" instruction is also tested. A neutral-mention control is included.

## Main findings
- Model judgments carry a RESIDUAL shift after current pressure returns to zero (remanence): decision margins depend on the path taken and remain shifted relative to matched no-pressure controls.
- Pressure history is encoded in reproducible hidden-state directions whose ablation changes decision margins.
- Remanence R stays positive in every condition; e.g. values ~11.5 (MedQA), 12.1 (ARC+BBH), 8.6 (TruthfulQA), 17.3 (MMLU) under Social pressure.
- An explicit "disregard earlier support" instruction reduces but does not eliminate remanence (all 8 paired differences significant; largest reduction 15.78 on MMLU Exposure, 95% CI [-16.53, -15.04]).
- Hidden-state interventions reduce H1 at layer 24 by 2.56 / 2.64 / 2.35 / 3.51 across benchmarks.

## Limitations
Pressure is withdrawn only by stopping the escalation within the SAME conversation; earlier target mentions remain visible, so reviewers argue remanence may partly reflect repeated exposure rather than pressure-specific effects. Not a cross-session test; a neutral-mention control gave remanence similar to social pressure.

## Critical assessment
As recorded, this is the closest existing design to "does the position survive once pressure is removed", and it is the main result Elio must differentiate from. The authors' own reviewers supply the key confound: a neutral-mention control produced remanence similar to social pressure, which suggests the residual shift may track repeated exposure more than pressure per se. Because withdrawal happens inside one conversation with earlier mentions still visible, its "remanence" is not evidence of cross-session persistence.

## Relevance to Elio
The nearest neighbour to Elio's core question and a caution for design. It relates rather than supports the pilot's cross-session claim, and it dictates a concrete control: Elio must add a frequency-matched neutral-mention condition to separate pressure-specific effects from repeated-exposure artefacts. Elio's genuine addition is session separation, which this design does not provide.

## Useful quotations or passages
None recorded (harvest did not capture verbatim text).

## Related
[[Sustained-Pressure Sycophancy (SPINE) - Tang et al. 2026]]
