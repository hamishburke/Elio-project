---
title: Project Evolution
type: history
status: active
created: 2026-12-04
updated: 2026-12-06
---

# Project Evolution

A chronological record of meaningful changes in the project's understanding. This is not a daily activity log.

## 2026-12-04: From assistant interface to persistent agent

The central ambition was clarified as something broader than a personal assistant or chat interface. Elio should have a continuous identity and knowledge state that persists across conversations, tasks and background activity.

Key distinctions established:
- Conversations are interaction histories, not the source of truth for identity or memory.
- Elio should develop beliefs and opinions and revise them in response to reasons and evidence.
- User influence should not be confused with authority over the agent's beliefs or identity.
- External operational governance should be distinguished from internal values and identity.
- Context selection should be based on expected usefulness to the current objective, not simply recency or semantic similarity.
- The runtime should support self-initiated activity and long-running objectives.

This is the starting point for the current research and design programme, not a final architecture.

## 2026-12-05: Confirmed project is pre-implementation

The user clarified that no Elio application or runtime code exists yet. Earlier notes incorrectly described a client and agent environment as existing implementation context. Those claims were removed or marked as unverified historical setup discussion. The project is currently in research and design; architecture documents remain proposals and experiments remain unrun.

To prevent future drift, [[Vault Conventions#Canonical sources and drift prevention]] assigns one canonical note to each kind of changing fact. [[Current State]] owns project stage; [[05 - Implementation/Current Implementation]] owns the repository and code inventory.

## 2026-12-06: Flagship premise qualified by verification

A verification run found published cross-session tests of memory-mediated sycophancy: [[02 - Research/Cognitive Autonomy/Persistent Sycophancy in Stateful Agents (PASB) - Mao et al. 2026|PASB]] and [[02 - Research/Cognitive Autonomy/Memory-Induced Sycophancy (MIST) - Bensal et al. 2026|MIST]]. It also found that the adopted persistence design cannot detect carry-over, because its calls are stateless. The project's understanding shifted: the open question is no longer *whether* changes persist across sessions but *whether what persists is sensitive to reasons*, and that depends on memory design. This links Research Priorities 1 and 2. [[07 - Decisions/ADR-0005 - Proposal - Reframe Cross-Session Persistence Around the Memory Channel|ADR-0005]] proposed the corresponding change, and the user accepted it the same day. The experiment was redesigned as v2.

## 2026-12-06: First empirical probes link non-closing belief bases and provenance-gated context selection

The first local open-weight probes (2026-12-06) sharpened two architectural assumptions. The figures and their limitations are in the experiment notes; the shift in understanding was this:
- **How a belief is stored may matter more than whether provenance is recorded.** Single-slot provenance records carried in-conversation capitulations into later sessions, much as plain overwrites did. A non-closing ledger that keeps competing claims, analogous to semi-revision in [[02 - Research/Cognitive Autonomy/Logic of Belief Revision - Hansson 2026|Hansson 2026]], was followed by recovery in the pilot. The same run exposed a flaw in the experiment's unconditional estimand. See [[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]] and [[07 - Decisions/ADR-0006 - Proposal - Decompose Persistence Estimands and Use Non-Closing Provenance Ledgers|ADR-0006 (proposed)]].
- **Objective-sensitive selection and provenance cannot be designed separately.** Conditioning retrieval on the objective without provenance pulled unverified claims into context, and provenance-stripped full context failed the static conflicts. Objective-sensitive selection with explicit provenance did best. The corpus made provenance decisive by construction, so this is a hypothesis to test, not a finding. See [[03 - Experiments/Memory and Context/Experiment - Context Selection Utility]].
