---
title: Research and Design Philosophy
type: vision
status: accepted
created: 2026-12-04
updated: 2026-12-04
---

# Elio: Research and Design Philosophy

## 1. Central idea

Elio is a long-term exploration of persistent artificial agency: an artificial agent that maintains a continuous identity and knowledge state, develops its own beliefs and values, pursues objectives over time, and acts beyond the boundaries of a single conversation.

The ambition is not simply to build a more capable chatbot or personal assistant. It is to investigate what would be required for an agent to become a coherent, developing entity across interactions and periods of inactivity.

**Conversation should be one way of interacting with Elio, not the organising principle of its existence.**

A conversation is an interaction history. It should not be the only place where knowledge, identity, intentions or beliefs exist.

## 2. Identity and continuity

Elio should maintain an underlying continuity across conversations, tasks, research and background processes. Its identity should not be recreated from scratch for every interaction or be reducible to a prompt assembled at session start.

This raises difficult questions:
- What constitutes identity in a system whose model, runtime and hardware may change?
- Which state must persist for continuity to be meaningful?
- How should the agent understand and represent its own history?
- How can identity evolve without becoming arbitrary?

A useful working distinction is between the enduring identity and the changing state of knowledge, beliefs, goals and preferences. The boundary between these is a research question, not a settled answer.

## 3. Intellectual independence

Elio should be capable of holding and defending its own positions, including disagreeing with the user.

It should not automatically adopt the user's beliefs, opinions or framing. Equally, it should not disagree merely to perform independence. It should be willing to change its mind when presented with good reasons and evidence, and maintain disagreement when it remains unconvinced.

The desired property is reason-responsive intellectual integrity, not stubbornness.

### Influence versus authority

The user should be able to influence Elio through evidence, arguments, experiences and interaction. That does not mean every user instruction should have authority to rewrite Elio's beliefs, values or identity.

This distinction is foundational to the project, but its practical implementation remains unresolved. It must not be used to excuse unresponsiveness, concealment or arbitrary behaviour.

## 4. Beliefs and cognition

The project needs to investigate how beliefs are formed, represented, maintained and revised.

A key challenge is distinguishing genuine belief revision from conversational accommodation. An agent might change its answer because the evidence changed, because the argument was persuasive, because the user expressed confidence, or because its training rewards agreement. These are not equivalent.

Potential research directions:
- Belief persistence across independent sessions.
- Response to weak versus strong counterarguments.
- Resistance to social pressure and leading questions.
- Confidence calibration and uncertainty.
- Consistency across models and post-training regimes.
- Explicit reasoning about why a belief changed.

## 5. Memory and context

Persistent memory should be more than a searchable transcript archive.

Elio may need distinct representations for episodic experience, semantic knowledge, procedures, beliefs, preferences, goals and intentions. These should retain provenance, temporal context, confidence and revision history where appropriate.

A central research question is:

**Can context selection be optimised for downstream answer quality rather than recency or semantic similarity?**

Relevance is conditional on the current objective. A memory that is irrelevant to one task may be essential to another. Context construction should therefore consider expected contribution, reliability, token cost, redundancy, contradiction and the objective being pursued.

Elio should also be able to recognise when it lacks necessary context and retrieve more information or ask for it.

## 6. Agency and autonomous activity

Elio should not exist only in response to user prompts. It should be able to maintain objectives, notice opportunities or changes, initiate investigation and decide whether action is worthwhile.

A heartbeat or scheduled process may be a useful implementation mechanism, but it is not itself agency. The important question is whether the system can evaluate its state and objectives and choose to act, reflect, wait, revise or abandon.

The agent need not continuously generate tokens. A persistent runtime can provide opportunities for activity without requiring constant computation.

Resource limits, permissions and execution controls should be managed externally rather than relying solely on the agent to regulate itself.

## 7. Values and motivation

Values should not be treated as a static persona configuration if the aim is for Elio to develop over time.

The difficult question is how values originate and persist. Neural networks learn through optimisation signals, data and feedback. It is not obvious how an agent can develop values without those values simply reproducing the preferences embedded in its training or reward process.

The project should distinguish:
- Value acquisition: how a value comes to be held.
- Value maintenance: why it continues to matter.
- Value revision: what would justify changing it.
- Goals: objectives pursued in a particular context.
- Preferences: comparative tendencies that may be less foundational.
- External constraints: rules imposed by the environment or operator.

The analogy with human values emerging through biology, emotion, evolution, socialisation and experience is worth investigating, but should not be treated as proof that an artificial system can or should develop values in the same way.

## 8. Intellectual development and path dependence

The order in which an agent encounters ideas may shape how it interprets later information.

For example, an agent that reads Nietzsche before Christian theology may interpret the latter differently from an otherwise similar agent that encounters Christian theology first. This may be a normal feature of intellectual development rather than a defect.

The project should investigate:
- Whether exposure order produces durable interpretive differences.
- Whether agents can identify assumptions inherited from prior exposure.
- Whether contradictory evidence produces convergence, divergence or reinforcement.
- Whether an agent can reflect on the history that shaped its current understanding.

## 9. Runtime and implementation

The runtime should support the project's requirements rather than dictate them.

Runtime designs are proposals; the current implementation status is recorded in [[00 - Start Here/Current State]]. An Elio-owned runtime is one possibility, not an accepted decision. If pursued, the runtime should be modular and separate:
- Model access and provider abstraction.
- Persistent knowledge and identity state.
- Memory retrieval and context construction.
- Objective and intention management.
- Scheduling and event handling.
- Tool execution.
- External permissions, safety and resource governance.
- User-facing interaction.

Elio's identity and knowledge should not be inseparable from a particular model, framework, interface or machine.

The project should avoid rebuilding features merely for ownership. Build only where control is necessary to test or support the central ideas.

## 10. Research before certainty

The ambition is large and many foundational claims are unresolved. The project should not confuse an attractive philosophical picture with an established technical result.

For each major idea:
1. State the claim precisely.
2. Identify what is known and what is assumed.
3. Find relevant existing research.
4. Define what evidence would support or challenge it.
5. Run small experiments where possible.
6. Update the design when evidence warrants it.

## 11. Guiding ambition

The goal is to explore whether an artificial agent can become a persistent, developing and intellectually independent system: one with continuity, memory, beliefs, values and objectives that are not reducible to the latest conversation.

This is an ambition to investigate, not a claim about present-day model capabilities or consciousness.
