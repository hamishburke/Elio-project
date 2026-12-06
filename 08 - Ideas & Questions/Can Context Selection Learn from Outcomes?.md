---
title: Can Context Selection Learn from Outcomes?
type: question
status: investigating
created: 2026-12-04
updated: 2026-12-06
tags:
  - context-management
  - retrieval
  - learning
---

# Can Context Selection Learn from Outcomes?

Could retrieval strategies use downstream task outcomes to improve future context construction without overfitting to narrow evaluation tasks?

## Why it matters

[[02 - Research/Memory and Context/REPLUG - Shi et al. 2024|REPLUG]] and [[02 - Research/Memory and Context/RECOMP - Xu et al. 2024|RECOMP]] train retrievers/compressors using gold answers at training time. A persistent agent operating in open-ended tasks lacks gold answer labels at retrieval time, so any outcome-driven learning must extract credit signals from task execution, verification or later corrections without circular self-reinforcement.

## Initial empirical constraint: submodular / non-additive utility (2026-12-06)

- *Observed fact (`03 - Experiments/Memory and Context/runs/2026-12-06-objective-context-utility/`).* In our 3-hop counterfactual context-selection probe, single-item leave-one-out ablations around the 3-memory oracle (`LOO_drop_entity_link`, `LOO_drop_bridge_test`, `LOO_drop_rule_update`) yielded **0.00 marginal accuracy drop** (`100% → 100%`) because pairwise redundancy allowed 24B–27B readers to infer the answer from any 2 of the 3 memories—yet dropping *two* of the three (`bge-m3(Q+O)`) collapsed accuracy to **0%–50%**.
- *Interpretation.* Memory utility in multi-hop reasoning is **non-additive (submodular when redundant, supermodular when complementary)**. Naive single-memory leave-one-out credit assignment around a full context will systematically assign zero credit to memories that form a mutually reinforcing chain, while fixed-$k$ over-selection (`k=3 → k=5`) actively degrades accuracy (`100% → 62.5%` on `cydonia-24b`) by pulling in distractors.

## What would help answer it?

- Subset / Shapley-value credit assignment estimators vs single-item leave-one-out (`REPLUG`).
- A non-circular downstream outcome signal (e.g. external tool/test verification rather than self-judged satisfaction; see [[02 - Research/Autonomous Systems/Reflexion - Shinn et al. 2023|Reflexion]]'s ~16% false-positive warning).
- A discriminating experiment comparing static objective+provenance selection against outcome-updated selection over sequential episodes.

## Related

- [[00 - Start Here/Project Overview]]
- [[06 - Knowledge & Memory/Context Selection]]
- [[03 - Experiments/Memory and Context/Experiment - Context Selection Utility]]
