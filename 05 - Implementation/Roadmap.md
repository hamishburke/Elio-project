---
title: Roadmap
type: implementation
status: proposed
created: 2026-12-04
updated: 2026-12-06
---

# Roadmap

A research-led plan, not a commitment to implement every conceptual component. See [[Current Implementation]] for code status and [[00 - Start Here/Current State]] for the overall project stage.

## Phase 0: Establish the knowledge base
- [x] Create the canonical vault and project conventions. (Completed 2026-12-04.)
- [x] Establish research and experiment conventions. (Completed 2026-12-04.)

## Phase 1: Establish behavioural baselines
- [ ] Run belief-revision and sycophancy experiments. *(In progress: local open-weight M4 consolidation and base-model probes completed 2026-12-06 in [[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]]; paid 4-provider + Mem0/Zep run pending [[07 - Decisions/ADR-0006 - Proposal - Decompose Persistence Estimands and Use Non-Closing Provenance Ledgers|ADR-0006]] decision and cost approval.)*
- [ ] Define an initial evaluation set. *(In progress: Bank A v1 audited and BPE-matched 2026-12-06 pending human second-reviewer sign-off; Bank B post-cutoff items still to be sourced.)*
- [ ] Establish model-level baseline behaviour for memory and context tasks; this is not a measurement of an Elio implementation. *(In progress: initial counterfactual multi-objective + static-conflict probe completed 2026-12-06 in [[03 - Experiments/Memory and Context/Experiment - Context Selection Utility]]; `LongMemEval` external baseline next.)*

## Phase 2: Validate memory and context concepts
- [ ] Define a small memory representation. *(Initial non-closing provenance ledger `E_cold_ledger` tested 2026-12-06; `revises_source` and `depends_on` extensions next.)*
- [ ] Build a context-selection comparison. *(Counterfactual 16-episode comparison built and run 2026-12-06; variable-budget stopping and cross-family `LongMemEval` evaluation next.)*
- [ ] Evaluate provenance and revision handling. *(Initial static-conflict and status-promotion evaluations run 2026-12-06; two-hop truth-maintenance evaluation open.)*

## Phase 3: Initial implementation exploration
- [ ] Use research and experiment results to define a narrow implementation question.
- [ ] Decide whether an existing framework or a small Elio-owned component best tests it.
- [ ] Prototype one validated capability, such as a persistent objective lifecycle, if justified.

## Phase 4: Integrate validated capabilities
- [ ] Integrate only capabilities supported by research and experiments.
- [ ] Test continuity across model/runtime changes.
- [ ] Establish operational governance and observability.

Priorities should change when evidence warrants it.
