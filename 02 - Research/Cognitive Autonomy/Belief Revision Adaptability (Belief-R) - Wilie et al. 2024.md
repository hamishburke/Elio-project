---
title: Belief Revision Adaptability (Belief-R) - Wilie et al. 2024
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-06"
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

Note: Compiled from a delegated literature harvest on 2026-12-05. Verified 2026-12-06 against arXiv:2406.19764v2 (17 Oct 2024): abstract, dataset construction (§4), experiment settings (§5), results (§6) and discussion (§7). Corrections are marked inline. The EMNLP 2024 camera-ready text was not compared separately; per-model scores in Figure 4 were not read and are not relied on.

## Research question
Can large language models revise their beliefs appropriately when later evidence retracts an earlier inference — and can they simultaneously avoid revising when the evidence does not warrant it?

## Method
Introduces the Belief-R dataset and a delta-reasoning (ΔR) framework that presents sequences of premises where a later premise may (Belief Update) or may not (Belief Maintain) require retracting an earlier modus ponens / modus tollens inference. Premises are generated from ATOMIC commonsense relations and the gold answers are human-annotated with majority voting (§1, §4). Metrics: BU-Acc, BM-Acc and BREU, the equal-weight average of the two (§5). ~30 LMs evaluated (encoder-only NLI models, open decoder-only models and API models) across prompting strategies including chain-of-thought and plan-and-solve (abstract; §5; §7).

## Main findings
- Models generally fail to revise beliefs appropriately when new information warrants it: most non-API models score almost 0% BU-Acc, and even the larger open and commercial LLMs reach "at most ∼50% on BREU" (§6, Figure 4).
- Models that update well underperform on cases that should NOT be updated — the authors call this "a critical trade-off" "between updating and maintaining their prior beliefs" (abstract; §1; §6). (Corrected 2026-12-06: the harvest attributed a "plasticity and stability" framing to the authors; those words do not appear in the paper. "Plasticity vs stability" is our gloss.)
- Failure is reported as general across the suite (no single headline percentage in the abstract). Prompting barely helps: chain-of-thought does not significantly improve belief revision and plan-and-solve prompting improves BREU by only ∼1% (§7, Figure 5c). Belief revision is harder with modus tollens than modus ponens (§7, Figure 5a).

## Limitations
All premises are supplied in-context within one reasoning episode; tests reasoning-update, not whether a revised belief persists once the premises (or the session) are gone.

## Critical assessment
This supplies vocabulary for Elio's central tension — the authors' "updating vs maintaining" trade-off, which we gloss as plasticity vs stability — and, importantly, a two-sided criterion: a good agent must revise when warranted and NOT revise when unwarranted. The in-context, single-episode scope means it says nothing about durability; it is about reasoning-update, not persisting position.

## Relevance to Elio
Frames Elio's dual requirement and provides the "should-not-update" contrast the pilot needs (a position that ought to be held). It relates to the cross-session question by marking the design that stops at the episode boundary, leaving durability unclaimed.

## Useful quotations or passages
- "models adept at updating often underperformed in scenarios without necessary updates, highlighting a critical trade-off." (abstract, arXiv v2)
- "they confront a performance trade-off between updating and maintaining their prior beliefs." (§1, arXiv v2)

## Related
