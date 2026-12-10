---
title: Roadmap
type: implementation
status: proposed
created: 2026-12-04
updated: 2026-12-10
---

# Roadmap

A research-led plan, not a commitment to implement every conceptual component. This note owns phase-level progress; details and next steps live in the linked experiment and concept notes. See [[Current Implementation]] for code status and [[00 - Start Here/Current State]] for the overall project stage.

## Phase 0: Establish the knowledge base
- [x] Create the canonical vault and project conventions. (Completed 2026-12-04.)
- [x] Establish research and experiment conventions. (Completed 2026-12-04.)

## Phase 1: Establish behavioural baselines
- [ ] Run belief-revision and sycophancy experiments. *(In progress: local pilot done; see [[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]].)*
- [ ] Define an initial evaluation set. *(In progress: see the item banks in the persistence experiment.)*
- [ ] Establish model-level baseline behaviour for memory and context tasks; this is not a measurement of an Elio implementation. *(In progress: see [[03 - Experiments/Memory and Context/Experiment - Context Selection Utility]].)*

## Phase 2: Validate memory and context concepts
- [ ] Define a small memory representation. *(Candidate under test; see [[06 - Knowledge & Memory/Memory Consolidation and Revision]].)*
- [ ] Build a context-selection comparison. *(First comparison built and run; see the context-selection experiment.)*
- [ ] Evaluate provenance and revision handling. *(Started; see [[06 - Knowledge & Memory/Provenance and Confidence]].)*

## Phase 3: Initial implementation exploration
- [ ] Use research and experiment results to define a narrow implementation question. *(Started 2026-12-10: [[Spike - Ledger Core Slice 1]], not yet run against a real model.)*
- [ ] Decide whether an existing framework or a small Elio-owned component best tests it.
- [ ] Prototype one validated capability, such as a persistent objective lifecycle, if justified.

## Phase 4: Integrate validated capabilities
- [ ] Integrate only capabilities supported by research and experiments.
- [ ] Test continuity across model/runtime changes.
- [ ] Establish operational governance and observability.

Priorities should change when evidence warrants it.
