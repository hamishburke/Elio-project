---
title: Memory Architecture
type: architecture
status: proposed
created: 2026-12-04
updated: 2026-12-06
---

# Memory Architecture

## Purpose

Provide durable knowledge and experience across interaction modes.

## Candidate memory categories

- Episodic: particular events and interactions.
- Semantic: general knowledge and facts.
- Procedural: how to perform tasks.
- Belief: propositions the agent currently accepts with evidence and confidence.
- Preference/value: relatively persistent evaluations and priorities.
- Goal/intention: desired outcomes and commitments.

These categories are a starting taxonomy, not a settled schema.

## Cross-cutting metadata

Provenance, timestamp, temporal validity, confidence, source, access scope, revision history and links to related memories.

## Empirical design constraints (2026-12-06)

Architecture remains proposed; no Elio runtime code exists (see [[05 - Implementation/Current Implementation]]). However, formal grounding ([[02 - Research/Cognitive Autonomy/Logic of Belief Revision - Hansson 2026|Hansson 2026]]) and the local M4 consolidation probe ([[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]]) constrain how belief memory should be structured:

- **Non-closing belief bases over single-slot overwrites:** Single-slot records (`value` + `status`) erase prior grounded claims upon in-session capitulation even when decoupled from the live chat (`E_cold_slot`). Belief records should append competing claims with explicit source citations (`E_cold_ledger`) rather than destructively replace values.
- **Provenance class over self-reported confidence:** Single-shot verbalised `0–100` confidence scores are uninformative under social pressure ([[06 - Knowledge & Memory/Provenance and Confidence]]).
- **Explicit supersession and dependency edges needed:** Flat ledgers need `revises_source` / `valid_as_of` fields when two cited sources conflict, and `depends_on` edges to flag derived conclusions when premises change ([[08 - Ideas & Questions/How Should Derived Beliefs Update When Upstream Premises Are Discredited?]]).

## Open questions

- What should be stored explicitly?
- How does consolidation bound ledger growth over long histories without losing provenance?
- When should memories decay or be archived?
- How are multi-hop derived beliefs updated when upstream claims are discredited?

## Related

- [[06 - Knowledge & Memory/Memory Consolidation and Revision]]
- [[06 - Knowledge & Memory/Provenance and Confidence]]
- [[Context Engine]]
