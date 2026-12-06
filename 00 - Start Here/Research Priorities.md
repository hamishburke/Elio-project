---
title: Research Priorities
type: planning
status: active
created: 2026-12-04
updated: 2026-12-06
---

# Research Priorities

These are starting priorities, not a rigid roadmap. Reorder them as evidence develops.

## 1. Cognitive autonomy and belief revision

**Why:** Intellectual independence is central to the project. Without it, persistent memory may simply make an agreeable assistant more consistent.

Questions:
- How do current models respond to disagreement, leading questions and social pressure?
- Can they distinguish strong evidence from confident but weak argument?
- Do they maintain positions consistently across sessions?
- What changes when comparing base, instruct and differently post-trained models?

First useful experiment: test whether a position that changes under evidence or pressure persists across a session boundary ([[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]]). Since 2026-12-06 the experiment varies the memory channel and asks whether evidence-driven changes persist differently from pressure-driven ones ([[07 - Decisions/ADR-0005 - Proposal - Reframe Cross-Session Persistence Around the Memory Channel|ADR-0005]]). This links it to Priority 2. A local open-weight consolidation and base-model probe ran on 2026-12-06, motivating [[07 - Decisions/ADR-0006 - Proposal - Decompose Persistence Estimands and Use Non-Closing Provenance Ledgers|ADR-0006 (proposed)]] before the paid four-provider run. The earlier four-condition factual-answer design is retained as a protocol shakedown. See [[07 - Decisions/ADR-0004 - Prioritise Cross-Session Belief Persistence|ADR-0004]] and the [[02 - Research/Cognitive Autonomy/Literature Synthesis - Sycophancy and Belief Revision|literature synthesis]].

## 2. Persistent memory and context construction

**Why:** A continuous agent needs more than transcript retrieval.

Questions:
- What should be stored as episodic experience, semantic knowledge, procedure, belief, preference or intention?
- How should provenance, confidence, time and contradiction be represented?
- Can context selection be optimised for downstream task quality rather than recency or semantic similarity?
- When should the agent retrieve more information or ask for clarification?

First useful experiment: compare retrieval strategies under a fixed context-token budget and evaluate downstream answer quality ([[03 - Experiments/Memory and Context/Experiment - Context Selection Utility]]). Grounded in [[02 - Research/Memory and Context/Literature Synthesis - Context Selection and Memory Revision]] (2026-12-06), with an initial counterfactual multi-objective and static-conflict probe completed on 2026-12-06.

## 3. Agency and self-initiated activity

**Why:** An agent that only acts when prompted is not yet pursuing an ongoing existence or set of objectives.

Questions:
- How can objectives originate and persist?
- What events should trigger evaluation or action?
- How should an agent decide to act, investigate, reflect, wait or abandon?
- What is the distinction between a heartbeat, event-driven activity and continuous runtime availability?

## 4. Values and motivation

**Why:** The project cannot treat values as a decorative persona layer if it wants them to be meaningful.

Questions:
- How do values originate and become stable?
- How do values differ from preferences, goals and constraints?
- What is the role of reward, emotion-like signals, social learning and reflection?
- How can values be revised without making them arbitrary?

## 5. Runtime and architecture

**Why:** The system needs an implementation that can support continuity without coupling identity to one framework or model.

Questions:
- Which responsibilities belong to the runtime?
- Which state belongs to Elio's persistent knowledge?
- How should model providers, tools, memory, context, scheduling and governance be separated?
- What is the smallest runtime worth building?

## Working rule

Do not research all five areas equally at once. Choose one primary question, define what evidence would change the current view, and produce a concrete output: a literature note, experiment, decision or implementation spike.
