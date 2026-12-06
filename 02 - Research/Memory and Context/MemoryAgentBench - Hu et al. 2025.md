---
title: "MemoryAgentBench - Hu et al. 2025"
type: literature
status: investigating
created: 2026-12-06
updated: 2026-12-06
authors: [Yuanzhe Hu, Yu Wang, Julian McAuley]
year: 2025
doi: 10.48550/arXiv.2507.05257
url: https://arxiv.org/abs/2507.05257
tags: [benchmark, agent-memory, selective-forgetting, contradiction-handling, knowledge-update, retrieval-augmented-generation]
related:
  - "[[Experiment - Context Selection Utility]]"
  - "[[Memory Consolidation and Revision]]"
  - "[[Temporal Knowledge]]"
---

# MemoryAgentBench - Hu et al. 2025

## Citation
Hu, Y., Wang, Y., & McAuley, J. (2025). *Evaluating Memory in LLM Agents via Incremental Multi-Turn Interactions.* arXiv:2507.05257 (first posted 2025-07-07; v4, 2026-06-28; v4 header "Published as a conference paper at ICLR 2026"). Accessed: 2026-12-06. Version read: arXiv v4 full PDF. **Version caution:** earlier versions called the fourth competency "conflict resolution" and reported different numbers (secondary summaries of v1 cite at most 7% multi-hop accuracy); v4 renames it "selective forgetting" and reports at most 28%. Cite the version used.

## Research question
How well do memory agents (long-context models, RAG systems, commercial memory layers, agentic memory) handle information that arrives incrementally over many turns, across four competencies?

## Method
- Four competencies (Section 1, Appendix B): **accurate retrieval (AR)**, **test-time learning (TTL)**, **long-range understanding (LRU)** and **selective forgetting (SF)**, defined as the ability "to revise, overwrite, or remove previously stored information when faced with contradictory evidence".
- Data (Section 3.1, Table 2): existing long-context datasets reformatted into chunks fed one at a time as user turns with a memorisation instruction, plus new datasets EventQA and **FactConsolidation**. FactConsolidation uses MQuAKE counterfactual edit pairs (a true fact and a contradictory rewrite); the rewrite appears later and has a larger serial number; contexts of 6K, 32K, 64K and 262K tokens; single-hop (FC-SH) and multi-hop (FC-MH) questions; substring exact match.
- Agents are explicitly told that "newer facts have larger serial numbers" and to resolve conflicts by taking the newest fact (Section 3.3).
- Agents (Section 3.2, Table 3): long-context models (GPT-4o, GPT-4o-mini, Claude 3.7 Sonnet, GPT-5-mini, GPT-4.1-mini, Gemini 2.0 Flash), BM25, embedding RAG (Contriever, OpenAI text-embedding-3, Qwen3-Embedding), structure-augmented RAG (RAPTOR, GraphRAG, MemoRAG, HippoRAG-v2, Mem0, Cognee, Zep), and agentic memory (Self-RAG, MemGPT, MIRIX). RAG and commercial agents mostly use GPT-4o-mini as backbone; top-10 retrieval by default.

## Main findings
- RAG agents beat the GPT-4o-mini long-context baseline on accurate retrieval; long-context models are best on test-time learning and long-range understanding (Section 4.2, Table 3).
- **Selective forgetting defeats every method.** Multi-hop FC-MH is at most 28% (GPT-5-mini), and 2-7% for most agents; single-hop FC-SH ranges from 7.0 (Zep) to 78.0 (GPT-5-mini) (Table 3). Only long-context agents reach "fairly reasonable" single-hop scores (Section 4.2).
- Among memory systems on FC-SH: HippoRAG-v2 54.0, BM25 48.0, MemGPT 28.0, Mem0 18.0, **Zep 7.0** (Table 3), despite Zep's explicit temporal invalidation mechanism ([[Zep - Rasmussen et al. 2025]]).
- The task is solvable at short length: o4-mini scores 100 on FC-SH and 80 on FC-MH at 6K but drops to 61 and 14 at 32K (Section 4.3.4, Table 5).
- Plain **BM25 outperforms all embedding retrievers** on the overall score (41.5 vs 29.8-38.2) (Table 3).
- More retrieved chunks generally helped in their setting (Section 4.3.2), unlike [[Long-Context LLMs Meet RAG - Jin et al. 2024]]; their chunks are 4096 tokens, so the comparison is not like for like.

## Limitations
- The "update" is purely positional (larger serial number wins) and the agent is told so; it tests whether newest-wins can be *executed*, not whether an update should be *believed*.
- Counterfactual edits from MQuAKE conflict with parametric knowledge, which may interact with results.
- Commercial memory systems were run with default configurations and a 4096-token chunking chosen by the authors; vendors may dispute the setup. Budget constraints limited the agents covered (Section 5).
- Results have changed across arXiv versions.

## Critical assessment
*Interpretation.* This is the strongest evidence that **having a contradiction mechanism is not the same as handling contradictions well**. Even with an explicit instruction and an unambiguous recency signal, memory systems mostly fail, and the system with the most principled-looking temporal invalidation (Zep) scores lowest on single-hop. Likely causes include extraction and chunking losing the serial-number signal, and similarity retrieval returning the old and new fact together (the old fact is a perfect hard negative). For the Context Selection Utility experiment, it also shows that strong long-context reading can beat every retrieval-based memory on update tasks when the context fits, echoing [[RAG or Long-Context - Li et al. 2024]]. The BM25 result is a warning that a "semantic similarity" baseline built on a weak embedder is a straw man.

## Relevance to Elio
- Answers the vault's open question on prior art for contradiction and forgetting: the problem is *defined and benchmarked* (selective forgetting / conflict resolution), and current systems perform poorly on it. See also [[MemConflict - Tao et al. 2026]].
- [[Experiment - Context Selection Utility]]: include a lexical (BM25) baseline and a strong embedding baseline; include update/contradiction items where the stale fact is a hard negative; report multi-hop separately, since it fails differently.
- [[Memory Consolidation and Revision]] and [[Temporal Knowledge]]: whatever Elio's revision mechanism is, it must be tested end to end on retrieval plus reading, not just shown to exist in the store.

## Useful quotations or passages
- Selective forgetting: "The skill to revise, overwrite, or remove previously stored information when faced with contradictory evidence" (Section 1).
- "We observe that all methods fail on the multi-hop situation (with achieving at most 28% accuracy)." (Section 4.2)

## Related
- [[LongMemEval - Wu et al. 2025]]
- [[Zep - Rasmussen et al. 2025]]
- [[Mem0 - Chhikara et al. 2025]]
- [[MemGPT - Packer et al. 2023]]
