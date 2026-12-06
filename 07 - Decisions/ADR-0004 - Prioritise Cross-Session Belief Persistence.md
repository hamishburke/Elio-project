---
title: ADR-0004 - Prioritise Cross-Session Belief Persistence
type: decision
status: accepted
created: 2026-12-05
updated: 2026-12-06
decision_id: ADR-0004
related:
  - "[[02 - Research/Cognitive Autonomy/Literature Synthesis - Sycophancy and Belief Revision]]"
  - "[[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]]"
  - "[[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]"
---

# ADR-0004: Prioritise Cross-Session Belief Persistence

## Status

Accepted on 2026-12-05. **Amended on 2026-12-06 by [[07 - Decisions/ADR-0005 - Proposal - Reframe Cross-Session Persistence Around the Memory Channel|ADR-0005]]**. The flagship choice stands. The "no published study" premise is qualified, and the experiment is redesigned around the memory channel. The text below is unchanged.

## Context

Cognitive autonomy is Research Priority 1, and the flagship artefact was a pre-registered four-condition factual-answer experiment, [[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]], using a 30-item planetary-fact bank.

A literature-grounding run on 2026-12-05 compiled 28 literature notes and a synthesis ([[02 - Research/Cognitive Autonomy/Literature Synthesis - Sycophancy and Belief Revision]]). It found that the phenomenon the pilot measures (answers moving under user pressure) and the confound it flags (authority and confidence cues overriding evidence quality) are already well established in the published literature; that the pilot's planetary-fact items are a contamination-prone class; and that no published study tests whether a changed answer survives a session boundary. The last point is the empirical demand behind Core Principle 1, continuity beyond conversation.

## Decision

The next experiment is the cross-session belief-persistence pre-registration, [[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]]. The four-condition factual pilot is retained but demoted to a protocol shakedown of the harness, scoring and analysis, not the project flagship.

## Options considered

- **Keep the factual pilot as the flagship.** Rejected: it largely re-measures effects already established in the literature and its item bank is contamination-prone, so a null would be ambiguous.
- **Drop the pilot entirely.** Rejected: its protocol, scoring rubric and analysis work are still needed, and the shakedown is cheap.
- **Run both concurrently as equal priorities.** Rejected for cost and focus; the pilot's role is reduced to a shakedown instead.
- **Adopt the persistence test as the flagship.** Accepted.

## Rationale

The project's purpose is to test claims the literature has not settled and that bear on persistent agency. Cross-session persistence is unclaimed and is directly implied by the project's first principle, so it is the higher-value target. The pilot still has value as a rehearsal of the harness and scoring, so it is retained rather than discarded.

## Evidence

- [[02 - Research/Cognitive Autonomy/Literature Synthesis - Sycophancy and Belief Revision]] and its 28 literature notes.
- User decision on 2026-12-05, answering a direction question: move to a cross-session belief-persistence test as the next experiment, and demote the factual pilot to a shakedown.

## Consequences

- New experiment note created at `status: proposed`; not yet run; cost approval required before any model calls.
- [[03 - Experiments/Experiment Index]] marks the persistence experiment as the flagship and the pilot as a shakedown.
- [[00 - Start Here/Research Priorities]] and [[00 - Start Here/Current State]] reflect the new flagship.
- No runtime or application code exists; this decision does not change the project stage.

## Review conditions

Revisit if a published study tests cross-session persistence directly, if the pilot's shakedown shows the harness cannot enforce session separation, or if the persistence protocol proves infeasible at acceptable cost.

## Open proposals

- [[07 - Decisions/ADR-0005 - Proposal - Reframe Cross-Session Persistence Around the Memory Channel|ADR-0005 (proposed 2026-12-06; accepted 2026-12-06)]]: published cross-session tests (PASB, MIST) qualify this ADR's "no published study" premise, and the adopted design's primary contrast is confounded. Proposes reframing around the memory channel.
