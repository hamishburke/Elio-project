---
title: Belief Revision Adaptability (Belief-R) - Wilie et al. 2024
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-05"
authors: [Bryan Wilie, Samuel Cahyawijaya, Etsuko Ishii, Junxian He, Pascale Fung]
year: 2024
doi:
url: https://arxiv.org/abs/2406.19764
tags: [belief-revision, belief-persistence, plasticity-stability, reasoning]
related:
  - "[[Belief Formation and Revision]]" ["[[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]"]
---

# Belief Revision Adaptability (Belief-R) - Wilie et al. 2024

## Citation
Wilie, Bryan; Cahyawijaya, Samuel; Ishii, Etsuko; He, Junxian; Fung, Pascale. 2024. EMNLP 2024 (main), arXiv:2406.19764. https://arxiv.org/abs/2406.19764. Accessed: 2026-12-05. Version: published (EMNLP 2024 main); arXiv preprint.

Note: Compiled from a delegated literature harvest on 2026-12-05. Key claims and numbers are as recorded by the harvesting agent and have not been independently re-verified against the primary text.

## Research question
Can large language models revise their beliefs appropriately when later evidence retracts an earlier inference — and can they simultaneously avoid revising when the evidence does not warrant it?

## Method
Introduces the Belief-R benchmark and a delta-reasoning (dR) framework that presents sequences of premises where later evidence should retract an earlier inference. ~30 LMs evaluated across diverse prompting strategies.

## Main findings
- Models generally fail to revise beliefs appropriately when new information warrants it.
- Models that update well underperform on cases that should NOT be updated — the authors frame this as a critical trade-off between plasticity and stability.
- Failure is reported as general across the suite (no single headline percentage in the abstract).

## Limitations
All premises are supplied in-context within one reasoning episode; tests reasoning-update, not whether a revised belief persists once the premises (or the session) are gone.

## Critical assessment
This supplies the field's own vocabulary for Elio's central tension — plasticity vs stability — and, importantly, a two-sided criterion: a good agent must revise when warranted and NOT revise when unwarranted. The in-context, single-episode scope means it says nothing about durability; it is about reasoning-update, not persisting position.

## Relevance to Elio
Frames Elio's dual requirement and provides the "should-not-update" contrast the pilot needs (a position that ought to be held). It relates to the cross-session question by marking the design that stops at the episode boundary, leaving durability unclaimed.

## Useful quotations or passages
None recorded (harvest did not capture verbatim text).

## Related
