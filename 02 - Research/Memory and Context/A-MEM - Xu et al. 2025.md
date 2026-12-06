---
title: "A-MEM - Xu et al. 2025"
type: literature
status: investigating
created: 2026-12-06
updated: 2026-12-06
authors: [Wujiang Xu, Zujie Liang, Kai Mei, Hang Gao, Juntao Tan, Yongfeng Zhang]
year: 2025
doi: 10.48550/arXiv.2502.12110
url: https://arxiv.org/abs/2502.12110
tags: [agentic-memory, zettelkasten, memory-evolution, knowledge-graph, linking, long-term-memory]
related: []
---

# A-MEM - Xu et al. 2025

## Citation
Xu, W., Liang, Z., Mei, K., Gao, H., Tan, J., & Zhang, Y. (2025). *A-MEM: Agentic Memory for LLM Agents.* In Advances in Neural Information Processing Systems (NeurIPS 2025). Preprint: arXiv:2502.12110. Code: https://github.com/WujiangXu/A-mem. Accessed: 2026-12-06.

## Research question
Can an LLM agent *organise and evolve* its own memory - dynamically indexing, linking, and updating memories - instead of relying on fixed, predefined storage structures and retrieval operations?

## Method
A-MEM draws on the **Zettelkasten** note-taking method. Each new memory becomes a structured note carrying a contextual description, keywords, and tags. The system then (a) analyses the existing memory repository to find semantically similar notes and establishes **links** where meaningful similarity exists, and (b) performs **memory evolution** - as new memories are integrated, they can trigger updates to the contextual representations and attributes of *existing* memories, letting the network refine its understanding over time. Crucially, these operations are agent-driven rather than hard-coded. Evaluation uses a long-term conversational dataset (LoCoMo) across six foundation models (GPT-4o-mini, Qwen-1.5B/3B, Llama 3.2 1B/3B) and six metrics, with ablations removing the Link Generation (LG) and Memory Evolution (ME) modules, plus t-SNE visualisations and cost/latency analysis.

## Main findings
A-MEM reportedly outperforms baselines across metrics, achieving an F1 of 3.45 (a stated 35% improvement over LoCoMo's 2.55 and 192% over MemGPT's 1.18). Ablations show both LG and ME contribute, with degradation strongest on multi-hop and open-domain tasks. It reports ~1,200 tokens per memory operation (an 85-93% reduction versus baselines cited at ~16,900 tokens), under $0.0003 per operation, and ~5.4s processing with GPT-4o-mini (1.1s with local Llama 3.2 1B).

## Limitations
The reported F1 values are unusual in magnitude and metric-specific, so cross-paper comparisons are unsafe (`unverified`). Evaluation centres on one conversational dataset. Memory evolution raises a real risk of *drift* - repeated LLM rewrites of existing notes could degrade fidelity - which the paper does not quantify. I read the arXiv HTML and NeurIPS abstract, not the full PDF; some numbers are `unverified` against the source tables.

## Critical assessment
*Interpretation.* A-MEM's distinguishing claim is that memory is not just written once but *revised* by the agent, which is closer to Elio's belief-revision concern than either MemGPT (paging) or Generative Agents (append-only reflection). The Zettelkasten framing is apt: atomic notes plus flexible links. But "evolution" is a double-edged property - an agent that rewrites its own history needs a provenance or confidence mechanism to avoid silently corrupting its record, and A-MEM offers none. The impressive token/cost figures also partly reflect retrieval selectivity rather than superior representation.

## Relevance to Elio
Most directly on-point for belief revision: A-MEM explicitly lets new experience modify old memories and forge new connections. Elio should borrow the link-generation/evolution idea but add the audit trail A-MEM lacks (what changed, why, and by which evidence).

## Useful quotations or passages
- "When a new memory is added, we generate a comprehensive note containing multiple structured attributes, including contextual descriptions, keywords, and tags." (Abstract).
- "as new memories are integrated, they can trigger updates to the contextual representations and attributes of existing historical memories, allowing the memory network to continuously refine its understanding." (Abstract).

## Related
- [[MemGPT - Packer et al. 2023]]
- [[Generative Agents - Park et al. 2023]]
- [[Mem0 - Chhikara et al. 2025]]
