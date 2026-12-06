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

Running the first local open-weight experiments (`qwen3.8-27b`, `cydonia-24b` and pure pretrained `mistral-7b-base`, plus `BAAI/bge-m3` embeddings) alongside formal belief-revision literature ([[02 - Research/Cognitive Autonomy/Logic of Belief Revision - Hansson 2026|Hansson 2026]]) sharpened two architectural assumptions:
- **Single-slot provenance notes do not prevent persistent sycophancy; non-closing belief bases do.** In-session and even decoupled single-slot provenance records (`E_hot_slot`, `E_cold_slot`) erased prior grounded claims whenever a model capitulated in conversation, matching provenance-free overwrite (`B_overwrite`)—which itself passed v2's unconditional `H1` criterion on `cydonia-24b` purely via Session 2 differences. Preserving competing claims in a non-closing ledger (`E_cold_ledger`, analogous to Hansson's semi-revision $A ? p = (A +' p)!$) cut sycophantic carry-over from $70\text{--}80\%$ to $10\%$ ($0\%$ reversed) and static-conflict false overwrites from $100\%$ to $0\%$. See [[07 - Decisions/ADR-0006 - Proposal - Decompose Persistence Estimands and Use Non-Closing Provenance Ledgers|ADR-0006 (proposed)]].
- **Objective-conditioned selection without provenance amplifies sycophancy, and full-context reading without provenance fails static conflicts.** Conditioning dense/lexical retrieval on the active objective (`bge-m3(Q+O)`, `BM25(Q+O)`) pushed inclusion of unverified user claims to $94\text{--}100\%$ at $k=3$, and provenance-stripped full context scored $0\%$ ($100\%$ static-conflict trap). Combining objective-sensitive multi-hop selection with explicit provenance (`llm_select_QO_prov`) achieved $75\text{--}100\%$ accuracy at $k=3$ (~83% token reduction), while fixed-$k$ padding to $k=5$ degraded accuracy on `cydonia-24b` ($100\% \to 62.5\%$). See [[03 - Experiments/Memory and Context/Experiment - Context Selection Utility]].

