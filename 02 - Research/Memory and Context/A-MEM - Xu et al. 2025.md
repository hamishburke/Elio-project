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

**Verification (2026-12-06):** Checked against the full text of arXiv:2502.12110v11 (8 Oct 2025, PDF): method (§3.1-3.3, Eq. 7), datasets and baselines (§4.1), Table 1 (LoCoMo), Table 2 (DialSim), Table 3 (ablation), cost/latency figures (§4.3) and both quotations (Abstract). Two harvest errors corrected below (dataset attribution of the 3.45 F1; model list). Not checked: appendix tables A.3-A.5, the t-SNE figures, and whether the NeurIPS camera-ready differs from v11.

## Research question
Can an LLM agent *organise and evolve* its own memory - dynamically indexing, linking, and updating memories - instead of relying on fixed, predefined storage structures and retrieval operations?

## Method
A-MEM draws on the **Zettelkasten** note-taking method. Each new memory becomes a structured note carrying a contextual description, keywords, and tags (§3.1). The system then (a) analyses the existing memory repository to find semantically similar notes and establishes **links** where meaningful similarity exists, and (b) performs **memory evolution** - as new memories are integrated, they can trigger updates to the contextual representations and attributes of *existing* memories, letting the network refine its understanding over time (§3.3). Per Eq. 7, evolution decides "whether to update its context, keywords, and tags" for each neighbouring note, and "The evolved memory m_j* then replaces the original memory m_j in the memory set M" (§3.3) - i.e. the LLM-generated attributes are overwritten in place, with no stored prior version. Crucially, these operations are agent-driven rather than hard-coded. Evaluation uses two long-term dialogue datasets - LoCoMo (7,512 QA pairs, five question categories) and DialSim (multi-party dialogues from TV shows) (§4.1) - across six foundation models (GPT-4o-mini, GPT-4o, Qwen2.5-1.5B/3B, Llama 3.2 1B/3B; Table 1) (corrected 2026-12-06: harvest listed five models and omitted GPT-4o, and named only LoCoMo) and six metrics (F1, BLEU-1, plus ROUGE-L, ROUGE-2, METEOR, SBERT similarity), with ablations removing the Link Generation (LG) and Memory Evolution (ME) modules, plus t-SNE visualisations and cost/latency analysis.

## Main findings
On LoCoMo (Table 1), A-MEM ranks best on average for every foundation model; with GPT-4o-mini its per-category F1 is 27.02 (multi-hop), 45.85 (temporal), 12.14 (open domain), 44.65 (single hop), 50.03 (adversarial). For GPT-based models the paper concedes LoCoMo and MemGPT do better on some categories (open domain, adversarial) (§4.3). On **DialSim** (Table 2) A-MEM reaches F1 3.45 vs 2.55 (LoCoMo baseline) and 1.18 (MemGPT) - the stated "35% improvement" and "192% higher" (§4.3). (corrected 2026-12-06: the harvest presented F1 3.45 as A-MEM's headline score without naming the dataset; it is the DialSim figure, not a LoCoMo figure.) Ablations (Table 3, GPT-4o-mini) show both LG and ME contribute; the text says degradation is "particularly in Multi Hop reasoning and Open Domain tasks" (§4.4), though in Table 3 the largest relative drops without LG & ME are actually on single hop (44.65 to 13.28 F1) and adversarial (50.03 to 15.32). It reports ~1,200 tokens per memory operation (an 85-93% reduction versus baselines cited at ~16,900 tokens), under $0.0003 per operation, and ~5.4s processing with GPT-4o-mini (1.1s with local Llama 3.2 1B) (§4.3; confirmed). Table 1's per-question token length for A-MEM ranges 1,126-2,520 depending on model.

## Limitations
F1 values differ greatly by dataset (single digits on DialSim, tens on LoCoMo), so a figure must always be quoted with its dataset; cross-paper comparisons need the same dataset, category and metric. Note that Mem0's Table 1 reproduces A-MEM's own GPT-4o-mini LoCoMo F1 figures exactly (relabelled to different category columns), while Mem0's own re-run ("A-Mem*") obtained lower F1 (e.g. 20.76 vs 27.02) - see [[Mem0 - Chhikara et al. 2025]]. Evaluation is on two dialogue QA datasets only. Memory evolution raises a real risk of *drift* - repeated LLM rewrites of existing notes could degrade fidelity - which the paper does not quantify. Main-text numbers were checked against the v11 PDF on 2026-12-06 (see Citation); appendix results remain `unverified`.

## Critical assessment
*Interpretation.* A-MEM's distinguishing claim is that memory is not just written once but *revised* by the agent, which is closer to Elio's belief-revision concern than either MemGPT (paging) or Generative Agents (append-only reflection). The Zettelkasten framing is apt: atomic notes plus flexible links. But "evolution" is a double-edged property - an agent that rewrites its own history needs a provenance or confidence mechanism to avoid silently corrupting its record, and A-MEM offers none. The impressive token/cost figures also partly reflect retrieval selectivity rather than superior representation.

## Relevance to Elio
Most directly on-point for belief revision: A-MEM explicitly lets new experience modify old memories and forge new connections. Elio should borrow the link-generation/evolution idea but add the audit trail A-MEM lacks (what changed, why, and by which evidence).

## Useful quotations or passages
- "When a new memory is added, we generate a comprehensive note containing multiple structured attributes, including contextual descriptions, keywords, and tags." (Abstract; verified v11).
- "as new memories are integrated, they can trigger updates to the contextual representations and attributes of existing historical memories, allowing the memory network to continuously refine its understanding." (Abstract; verified v11).
- "The evolved memory m_j* then replaces the original memory m_j in the memory set M." (§3.3).

## Related
- [[MemGPT - Packer et al. 2023]]
- [[Generative Agents - Park et al. 2023]]
- [[Mem0 - Chhikara et al. 2025]]
