---
title: Context Selection
type: concept
status: investigating
created: 2026-12-04
updated: 2026-12-06
tags:
  - context-management
  - retrieval
  - provenance
---

# Context Selection

Context is a limited resource constructed for a particular objective. This is the canonical note for Elio's concept of objective-sensitive context selection. On 2026-12-06 it absorbed the former research note *Objective-Sensitive Context Selection* ([[07 - Decisions/ADR-0007 - One Canonical Place per Topic|ADR-0007]]). The pipeline that would implement it is proposed in [[04 - Architecture/Context Engine]].

## Central question

Can context selection be optimised for downstream answer quality rather than recency or semantic similarity?

## Working principle

A memory's relevance is conditional on the current objective. A detail from a previous conversation may be irrelevant to one task and essential to another. Retrieval should therefore begin with the objective and estimate how much a candidate contributes to the task, while accounting for reliability, cost, redundancy and potential distortion.

## Candidate utility model

A conceptual scoring function might combine:

- Expected contribution to the current objective.
- Source reliability and provenance.
- Temporal validity.
- Token cost.
- Redundancy with context already selected.
- Contradiction with other information, or uncertainty.
- Importance to long-term understanding.
- Risk of distracting or biasing the model.

Do not implement a numerical formula until its terms can be operationalised and evaluated.

## Evaluation challenge

Semantic similarity and recency are easy to measure; expected contribution is harder. The system needs task-level evaluation, controlled comparisons and care not to judge retrieval quality solely by the same model that performed retrieval. Each use should record what helped, what misled and what was missing.

## Literature grounding (2026-12-06)

See [[02 - Research/Memory and Context/Literature Synthesis - Context Selection and Memory Revision]].

- Selecting context by expected downstream contribution already has supervised prior art ([[REPLUG - Shi et al. 2024]], [[RECOMP - Xu et al. 2024]], [[Self-RAG - Asai et al. 2023]]). The unsupervised, objective-conditioned version remains open.
- The candidate factors are supported by evidence on position effects ([[Lost in the Middle - Liu et al. 2024]]), distraction by similar content ([[Distracted by Irrelevant Context - Shi et al. 2023]]) and temporal validity ([[Zep - Rasmussen et al. 2025]]).
- The working principle is challenged: when the history fits in the window, full-context reading often wins ([[RAG or Long-Context - Li et al. 2024]]). The first probe (below) offers early, limited evidence on that counter-argument when unverified static conflicts are present.

## Pilot observation: the objective-similarity trap (2026-12-06)

- *Observed fact (`03 - Experiments/Memory and Context/runs/2026-12-06-objective-context-utility/`).* Across 16 paired counterfactual episodes (8 project worlds $\times$ 2 active objectives sharing identical surface queries $Q$, embedded with `BAAI/bge-m3` F16 and indexed with BM25 over 24-memory histories):
  1. **Query-only retrievers miss indirect instrumental chains:** `recency`, `BM25(Q)`, `bge-m3(Q)` and Generative-Agents triad achieved **$0.0\%$** recall of the complete 3-hop chain at $k \in \{3, 5, 8\}$, because routine entity chatter (`"Project Halcyon-7 shipping crates..."`) shares surface entity tokens with $Q$, whereas governing physical rules are indexed under intermediate subsystems (`"Kestrel-R3"`).
  2. **Provenance-blind objective similarity increased trap retrieval:** Appending the active objective to the retriever query (`bge-m3(Q + O)` and `BM25(Q + O)`) *increased* inclusion of unverified static-conflict assertions from **$75.0\%$ to $100.0\%$** at $k = 3$ (`bge-m3`) and **$93.8\%$** (`BM25`), while `bge-m3(Q + O)` still retrieved the complete 3-hop sourced chain on only **$0.0\%$** ($k=3$) to **$6.2\%$** ($k=5, 8$) of episodes.
- *Interpretation (hypothesis).* In this synthetic corpus, the false user assertions combine the top-level entity name with the goal phrase (`"Project X low-wattage mode is MODE-L9"`), whereas the sourced evidence is written under component or mechanism names. That was a construction choice. Whether real assertions and evidence differ in this way is untested. If they do, **conditioning similarity retrieval on the objective without provenance filtering and multi-hop expansion would concentrate unverified claims into the context budget**. Objective-sensitive selection and provenance representation cannot be designed as independent subsystems.

## Next step

Extend [[03 - Experiments/Memory and Context/Experiment - Context Selection Utility]] to variable-size (`k <= K_max`) selection with cross-family judging on [[LongMemEval - Wu et al. 2025|LongMemEval]] plus static conflicts.

## Related

- [[Provenance and Confidence]]
- [[Memory Consolidation and Revision]]
- [[02 - Research/Memory and Context/Literature Synthesis - Context Selection and Memory Revision]]
- [[03 - Experiments/Memory and Context/Experiment - Context Selection Utility]]
- [[04 - Architecture/Context Engine]]
