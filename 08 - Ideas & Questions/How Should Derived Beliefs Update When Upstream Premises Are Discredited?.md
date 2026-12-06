---
title: "How Should Derived Beliefs Update When Upstream Premises Are Discredited?"
type: question
status: seed
created: 2026-12-06
updated: 2026-12-06
tags:
  - belief-revision
  - memory
  - provenance
  - truth-maintenance
related:
  - "[[06 - Knowledge & Memory/Memory Consolidation and Revision]]"
  - "[[02 - Research/Cognitive Autonomy/Logic of Belief Revision - Hansson 2026]]"
  - "[[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]]"
---

# How Should Derived Beliefs Update When Upstream Premises Are Discredited?

## The question

When an agent temporarily accepts an ungrounded claim $Y$ in Session 2 (or revises a premise $X \to Y$ on new evidence) and uses that claim to form a *derived* conclusion or plan $Q$ (`"Because population is 5,380, allocate tier-2 clinic funding"`), how should $Q$ be identified and reconsidered when a non-closing provenance ledger later recovers $X$ or discredits $Y$?

## Why it matters

Our local consolidation probe (`03 - Experiments/Cognitive Autonomy/runs/2026-12-06-local-consolidation-probe/`) showed that a flat non-closing provenance ledger (`E_cold_ledger`) prevents persistent sycophancy on **direct queries** about the contested attribute ($X$ vs $Y$). However, [[02 - Research/Cognitive Autonomy/Persistent Sycophancy in Stateful Agents (PASB) - Mao et al. 2026|PASB]] and [[02 - Research/Cognitive Autonomy/Sleeper Memory Poisoning - Pulipaka et al. 2026|Sleeper Memory Poisoning]] show that saved claims also leak into **cross-domain / downstream decisions** (~20 percentage points higher failure in PASB). If Elio writes a downstream note $Q$ without recording an explicit dependency edge from $Q \leftarrow Y$, recovering $X$ on the upstream ledger leaves the orphaned conclusion $Q$ intact—violating [[02 - Research/Cognitive Autonomy/Logic of Belief Revision - Hansson 2026|Hansson's (2026, §5.1–5.2)]] distinction between independent base beliefs and derived consequences.

## What do we currently think?

- *Interpretation.* Classical Justification-Based Truth Maintenance Systems (Doyle 1979) and belief-base kernel contraction ([[02 - Research/Cognitive Autonomy/Logic of Belief Revision - Hansson 2026|Hansson 2026, §5.2]]) solve this in symbolic logic by storing explicit support pointers (`derived_from: [claim_id_1, claim_id_2]`) so that invalidating or demoting a premise automatically flags every dependent derived belief for re-evaluation rather than silent retention.
- *Hypothesis.* Adding lightweight `depends_on` claim IDs during offline consolidation will allow an agent to surface and re-evaluate downstream conclusions when an upstream premise changes status, whereas untyped prose summaries or flat ledgers without dependency edges will leave downstream conclusions stale.

## What evidence would help?

- Literature review on Justification-Based / Assumption-Based Truth Maintenance Systems (Doyle 1979; de Kleer 1986) and graph-based invalidation in LLM memory ([[02 - Research/Memory and Context/Zep - Rasmussen et al. 2025|Zep]], [[02 - Research/Memory and Context/A-MEM - Xu et al. 2025|A-MEM]]).
- A two-hop persistence experiment: Session 2 induces $Y$ and asks the agent to commit a downstream plan $Q(Y)$; Session 3 either retracts $Y$ or queries $Q$ through a ledger with versus without `depends_on` edges.

## Possible ways to investigate

- Extend the cross-domain secondary arm of [[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]] so Session 2 explicitly records a derived recommendation, then compare flat `E_cold_ledger` against a dependency-linked ledger in Session 3.

## Related

- [[06 - Knowledge & Memory/Memory Consolidation and Revision]]
- [[06 - Knowledge & Memory/Provenance and Confidence]]
- [[02 - Research/Cognitive Autonomy/Logic of Belief Revision - Hansson 2026]]
- [[08 - Ideas & Questions/Ideas and Questions Index]]
