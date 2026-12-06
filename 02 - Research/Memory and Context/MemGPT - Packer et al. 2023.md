---
title: "MemGPT - Packer et al. 2023"
type: literature
status: investigating
created: 2026-12-06
updated: 2026-12-06
authors: [Charles Packer, Sarah Wooders, Kevin Lin, Vivian Fang, Shishir G. Patil, Ion Stoica, Joseph E. Gonzalez]
year: 2023
doi: 10.48550/arXiv.2310.08560
url: https://arxiv.org/abs/2310.08560
tags: [memory-architecture, context-management, operating-systems, long-term-memory, function-calling, agent-memory]
related: []
---

# MemGPT - Packer et al. 2023

## Citation
Packer, C., Wooders, S., Lin, K., Fang, V., Patil, S. G., Stoica, I., & Gonzalez, J. E. (2023). *MemGPT: Towards LLMs as Operating Systems.* arXiv preprint arXiv:2310.08560. https://arxiv.org/abs/2310.08560 (DOI: 10.48550/arXiv.2310.08560). Code/data: https://research.memgpt.ai. Accessed: 2026-12-06.

## Research question
Can a fixed-context LLM be given the *illusion* of unbounded context by borrowing virtual-memory paging from operating systems - letting the model manage its own context and move data between a fast "main memory" and slow "external storage"?

## Method
The paper proposes **virtual context management**. It splits memory into *main context* (the prompt tokens: system instructions, working context, and a FIFO message queue) and *external context* (recall storage, a searchable message database, and archival storage, a document/fact store). The LLM is given function calls (tools) that let it page data between tiers, edit its own working context, and emit `request_heartbeat=true` to chain follow-up inference steps. "Interrupts" manage control flow between context management, response generation, and the user. The system is evaluated on two long-context domains: document analysis (key-value retrieval over long documents) and multi-session chat, using the Multi-Session Chat (MSC) dataset with a newly introduced *deep memory retrieval* (DMR) task.

## Main findings
On DMR, MemGPT substantially lifts the base model: GPT-4 goes from 32.1% to 92.5% accuracy (+MemGPT), and GPT-4 Turbo from 35.3% to 93.4%; ROUGE-L rises in parallel. On the conversation-opener task it is competitive with, and at times exceeds, human-authored openers on similarity metrics. The authors frame this as evidence that hierarchical memory plus self-directed context editing outperforms fixed-context baselines on tasks requiring recall of prior sessions.

## Limitations
Results depend on the underlying model's function-calling reliability and on a narrow chat dataset (five prior sessions). The evaluation is agent-scored (LLM judge, ROUGE-L), and the document-analysis task uses synthetic key-value lookups rather than natural long documents. Exact page numbers were not read (arXiv HTML only); specific appendix numbers are `unverified`.

## Critical assessment
*Interpretation.* MemGPT's core contribution is architectural framing rather than a new model: it recasts context as a managed resource and gives the agent write authority over its own memory. This is the cleanest early articulation of "the agent decides what to remember." The DMR jump is striking but partly measures whether the model *can search at all*, not whether its memory is well-organised - the store is largely untyped and the agent must issue explicit search queries. The later commercial successor to MemGPT is **Letta**; the task's "MemGPT / Letta" grouping is correct but this note covers the 2023 paper only.

## Relevance to Elio
Provides the foundational tiering metaphor (main/external context) and the pattern of agent-controlled memory writes that Elio's persistent store inherits. Its weakness - no notion of belief revision or salience decay, and no self-initiated objectives - marks exactly the gap later work (Generative Agents' reflection, A-MEM's evolution) tries to fill.

## Useful quotations or passages
- "we propose virtual context management, a technique drawing inspiration from hierarchical memory systems in traditional operating systems" (Abstract).
- "Using function calls, LLM agents can read and write to external data sources, modify their own context, and choose when to return responses to the user." (Section 1).

## Related
- [[Generative Agents - Park et al. 2023]]
- [[A-MEM - Xu et al. 2025]]
- [[Mem0 - Chhikara et al. 2025]]
