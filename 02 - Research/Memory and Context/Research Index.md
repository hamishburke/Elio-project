---
title: Memory and Context Research
type: navigation
status: active
updated: 2026-12-06
---

# Memory and Context

Persistent knowledge, memory systems, retrieval, context construction and consolidation.

## Research notes

- [[Objective-Sensitive Context Selection]]: research on selecting context in relation to an agent's current objective.
- [[Literature Synthesis - Context Selection and Memory Revision]]: literature grounding for Priority 2 (2026-12-06). Covers what utility-based selection, long-term memory benchmarks and contradiction handling establish, and what remains open.

## Literature

- [[MemGPT - Packer et al. 2023]]: tiered virtual context (main vs. external) with agent-controlled paging.
- [[Sleep-time Compute - Lin et al. 2025]]: offline background memory rewriting reduces low-budget test-time latency when queries are predictable, but hardcodes "newest wins" block replacement and hurts when queries are unpredictable.
- [[Generative Agents - Park et al. 2023]]: append-only memory stream with recency/importance/relevance retrieval and reflection.
- [[A-MEM - Xu et al. 2025]]: Zettelkasten-style memory that links to and rewrites existing notes.
- [[Mem0 - Chhikara et al. 2025]]: production memory with consolidation, low latency and token economy.

Context selection under a budget
- [[Lost in the Middle - Liu et al. 2024]]: U-shaped accuracy by position of the relevant document.
- [[Distracted by Irrelevant Context - Shi et al. 2023]]: similar-but-irrelevant context degrades reasoning.
- [[Long-Context LLMs Meet RAG - Jin et al. 2024]]: inverted-U in passage count; hard negatives hurt most.
- [[RAG or Long-Context - Li et al. 2024]]: long-context reading beats top-k RAG when the history fits.
- [[REPLUG - Shi et al. 2024]]: retriever trained on downstream answer likelihood.
- [[RECOMP - Xu et al. 2024]]: compression trained for end-task utility, allowed to return nothing.
- [[Self-RAG - Asai et al. 2023]]: learned retrieve, relevance and support decisions.

Long-term memory benchmarks
- [[LongMemEval - Wu et al. 2025]]: knowledge-update, temporal and abstention questions with oracle evidence.
- [[LoCoMo - Maharana et al. 2024]]: long multi-session conversations; observation-based retrieval.
- [[MemoryAgentBench - Hu et al. 2025]]: selective forgetting; BM25 beats embedding retrievers.
- [[MemConflict - Tao et al. 2026]]: dynamic vs static vs conditional memory conflicts.

Temporal validity and forgetting
- [[Zep - Rasmussen et al. 2025]]: bi-temporal knowledge graph that invalidates the older fact but keeps it.
- [[MemoryBank - Zhong et al. 2024]]: Ebbinghaus-style decay reset by recall.

## Questions

- What is established in the literature?
- Which findings are robust, and under what conditions?
- What remains contested or unknown?
- What does this imply for Elio?
- What experiment could test the relevant claim?
