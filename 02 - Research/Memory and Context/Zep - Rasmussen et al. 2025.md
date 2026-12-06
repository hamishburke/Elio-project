---
title: "Zep - Rasmussen et al. 2025"
type: literature
status: investigating
created: 2026-12-06
updated: 2026-12-06
authors: [Preston Rasmussen, Pavlo Paliychuk, Travis Beauvais, Jack Ryan, Daniel Chalef]
year: 2025
doi: 10.48550/arXiv.2501.13956
url: https://arxiv.org/abs/2501.13956
tags: [temporal-knowledge-graph, bi-temporal, contradiction-handling, edge-invalidation, provenance, agent-memory, production-memory]
related:
  - "[[Temporal Knowledge]]"
  - "[[Provenance and Confidence]]"
  - "[[Memory Consolidation and Revision]]"
  - "[[Knowledge Graphs]]"
---

# Zep - Rasmussen et al. 2025

## Citation
Rasmussen, P., Paliychuk, P., Beauvais, T., Ryan, J., & Chalef, D. (2025). *Zep: A Temporal Knowledge Graph Architecture for Agent Memory.* arXiv:2501.13956 (v1, 2025-01-20). Accessed: 2026-12-06. Version read: arXiv v1 full PDF (12 pages). Not peer reviewed. All authors are employees of Zep AI, the vendor of the system evaluated. The open-source engine is called Graphiti.

## Research question
Can a temporally aware knowledge graph serve as agent memory that tracks how facts change over time, while matching or beating full-context and MemGPT baselines on accuracy and latency?

## Method
- **Graph** (Section 2): three tiers. An *episode* subgraph stores raw messages non-lossily; a *semantic entity* subgraph holds LLM-extracted entities and fact edges; a *community* subgraph holds clustered summaries (label propagation, extended incrementally).
- **Bi-temporal model** (Section 2.1, 2.2.3): timeline T (when events happened) and T' (when the system ingested them). Each fact edge stores four timestamps: `t'_created`, `t'_expired` (system time) and `t_valid`, `t_invalid` (world time). Relative dates ("two weeks ago") are resolved against each message's reference timestamp.
- **Edge invalidation** (Section 2.2.3): an LLM compares a new edge against semantically related existing edges; when it finds a *temporally overlapping contradiction*, it sets the old edge's `t_invalid` to the new edge's `t_valid`. The old edge is retained, not deleted. "Graphiti consistently prioritizes new information when determining edge invalidation."
- **Provenance** (Section 2.1): bidirectional indices link derived facts to source episodes, "for citation or quotation"; the paper says these links "are not directly examined in this paper's experiments".
- **Retrieval** (Section 3): cosine, BM25 and breadth-first graph search; rerankers including RRF, MMR, episode-mention frequency, node distance and cross-encoders; a constructor that emits facts *with their validity date ranges* into the prompt.
- **Evaluation** (Section 4): DMR (from MemGPT) and LongMemEval_S. Graph construction with gpt-4o-mini; answers from gpt-4o-mini and gpt-4o; BGE-m3 embeddings/reranker; GPT-4o judge with LongMemEval's prompts.

## Main findings
- DMR: Zep 94.8% (gpt-4-turbo) versus MemGPT's reported 93.4% and a full-conversation baseline of 94.4%; with gpt-4o-mini, Zep 98.2% versus full-conversation 98.0% (Table 1). The authors themselves say DMR is inadequate because each conversation (about 60 messages) fits in context (Section 4.2).
- LongMemEval_S: Zep 63.8% versus full-context 55.4% (gpt-4o-mini) and 71.2% versus 60.2% (gpt-4o), with about 1.6k context tokens instead of 115k and about 90% lower latency (Table 2).
- By category (Table 3): large gains on preference, temporal-reasoning and multi-session questions; **knowledge-update** changes from 76.9% to 74.4% with gpt-4o-mini (a drop) and from 78.2% to 83.3% with gpt-4o; single-session-assistant questions drop with both models (by 9.06% and 17.7%).

## Limitations
- Vendor-authored, not peer reviewed, single benchmark of substance; no ablation isolating the temporal-invalidation mechanism, so its contribution to the knowledge-update or temporal results is not shown.
- Contradiction detection is an LLM judgement with no reported accuracy; the policy "newest wins" has no notion of source reliability, so a later false statement would invalidate an earlier true one.
- Internal inconsistency: Section 4 says the 20 most relevant edges and nodes are retrieved; Section 4.2 says top 10 for DMR.
- Network latency was present for Zep but not for baselines, which biases latency *against* Zep, per the authors (Section 4.3).
- [[Mem0 - Chhikara et al. 2025]] reports contrary results for Zep on LoCoMo (high token use, delayed memory availability); that comparison is also vendor-authored.

## Critical assessment
*Interpretation.* Zep is a direct counter-example to the vault's claim that "no source has a principled mechanism for retiring or demoting a contradicted memory" (see [[Literature Synthesis - Persistent Agency Prior Art]]). It has an explicit mechanism: contradicted facts are *invalidated with a timestamp* rather than deleted, the history is preserved, and the prompt shows validity ranges. That is close to the vault's own [[Temporal Knowledge]] distinctions (observed, recorded, valid-from, valid-until). What it lacks, and what the vault cares about, is **epistemic** rather than temporal revision: there is no weighing of evidence or source reliability, only recency on the ingestion timeline. A more accurate statement of the gap would be: published systems retire contradicted memories by temporal supersession ("newest wins"), but none weighs the reasons for and against before demoting a memory, and none is evaluated on whether it resists false updates. [[MemConflict - Tao et al. 2026]] tests exactly that weakness.

## Relevance to Elio
- [[Temporal Knowledge]] and [[Provenance and Confidence]]: the bi-temporal edge model (world-valid time versus system-recorded time) plus source-episode links is a concrete, published design to compare against before Elio specifies its own.
- [[Memory Consolidation and Revision]]: invalidate-and-retain is prior art for step 6 ("update, qualify or retain competing claims"); Elio would add reliability-weighted rather than recency-only resolution.
- [[Experiment - Context Selection Utility]]: Zep-style "facts with validity ranges" is a candidate representation condition, and the knowledge-update category is where representation should matter.
- Challenges the prior-art synthesis's wording on contradiction; this note does not edit that synthesis.

## Useful quotations or passages
- "When the system identifies temporally overlapping contradictions, it invalidates the affected edges by setting their t_invalid to the t_valid of the invalidating edge." (Section 2.2.3)
- "Graphiti consistently prioritizes new information when determining edge invalidation." (Section 2.2.3)
- "these results must be contextualized: each conversation contains only 60 messages, easily fitting within current LLM context windows" (Section 4.2, on DMR)

## Related
- [[LongMemEval - Wu et al. 2025]]
- [[MemGPT - Packer et al. 2023]]
- [[MemoryAgentBench - Hu et al. 2025]]
