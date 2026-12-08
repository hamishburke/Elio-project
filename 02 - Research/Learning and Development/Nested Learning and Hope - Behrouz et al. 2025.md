---
title: "Nested Learning and Hope - Behrouz et al. 2025"
type: literature
status: investigating
created: 2026-12-08
updated: 2026-12-08
authors: [Ali Behrouz, Meisam Razaviyayn, Peilin Zhong, Vahab Mirrokni]
year: 2025
doi: 10.48550/arXiv.2512.24695
url: https://arxiv.org/abs/2512.24695
tags:
  - continual-learning
  - test-time-training
  - memory
  - multi-timescale
  - meta-learning
related:
  - "[[Titans - Behrouz et al. 2024]]"
  - "[[Language Models Need Sleep - Behrouz et al. 2026]]"
  - "[[Literature Synthesis - Continual Learning and Parametric Adaptation]]"
---

# Nested Learning and Hope - Behrouz et al. 2025

## Citation

Behrouz, A., Razaviyayn, M., Zhong, P., & Mirrokni, V. (2025). *Nested Learning: The Illusion of Deep Learning Architectures.* NeurIPS 2025; arXiv:2512.24695v1 [cs.LG] (31 Dec 2025). Companion blog post: Behrouz & Mirrokni, *Introducing Nested Learning: A new ML paradigm for continual learning*, Google Research Blog, 7 Nov 2025 (https://research.google/blog/introducing-nested-learning-a-new-ml-paradigm-for-continual-learning/). Affiliation: Google Research; Columbia University. Accessed: 2026-12-08. Version: NeurIPS 2025 / arXiv v1. Verification (2026-12-08): Read the Google Research blog post and the HTML text of arXiv:2512.24695v1 (§1–§9).

## Research question

Can neural architectures and gradient-based optimisers be unified as nested, multi-frequency associative-memory optimisation problems—and does replacing static Transformer MLPs with a multi-timescale *Continuum Memory System* (`CMS`) and self-modifying memory (`Hope`) reduce catastrophic forgetting across sequential tasks and long contexts?

## Method

- **Nested Learning (`NL`) framework (§3–§6):** Formalises both sequence layers (attention, linear RNNs) and optimisers (SGD with momentum, Adam, Muon) as associative memories $\mathcal{M}^* = \arg\min_{\mathcal{M}} \tilde{\mathcal{L}}(\mathcal{M}(\mathcal{K}); \mathcal{V})$ operating on distinct "context flows" (tokens vs gradients) at ordered update frequencies $f_\ell$. Standard Transformers sit at two extremes: attention updates at frequency $\infty$ (discarded after context ends) and MLPs at frequency $0$ (frozen after pretraining, likened to anterograde amnesia, §1).
- **Continuum Memory System (`CMS`, §7.1, §7.3):** Chains MLP blocks $\texttt{MLP}^{(f_1)}, \dots, \texttt{MLP}^{(f_k)}$ where block $\ell$ updates only every $C^{(\ell)}$ steps using accumulated chunk gradients, enabling parallel computation inside chunks. Can be warm-started ("ad-hoc level stacking", §7.3) from pretrained checkpoints (`Llama-3-3B`/`8B` + `15B` continual-pretraining tokens, §9.1) or trained from scratch (`50B` FineWeb-Edu + long-context tokens, §9.2).
- **Hope architecture (§8.1–§8.3):** Pairs *Deep Self-Referential Titans*—where 2-layer MLP memories $\mathcal{M}_{\square}$ for $\square \in \{\mathbf{k}, \mathbf{v}, \mathbf{q}, \eta, \alpha, \text{memory}\}$ dynamically generate their own target values $\hat{\mathbf{v}}_{\square, t} = \mathcal{M}_{\square, t-1}(\mathbf{v}_t)$ and update via Delta Gradient Descent—with a multi-frequency `CMS` stack (`Hope` and `Hope-Attention`).

## Main findings

- **Multi-timescale `CMS` improves sequential class-incremental and in-context language learning (§9.1, Figs. 6–8):** Warm-started on `Llama-3-3B`/`8B`, `Hope` outperforms standard `ICL`, `EWC`, and external-learner `InCA` on sequential `CLINC`, `Banking`, and `DBpedia` intent/topic classification (Fig. 6). On sequential in-context translation of two unseen languages (`Manchu -> English` then `Kalamang -> English`, `CTNL`, Fig. 8), `ICL` suffers severe forgetting of the first language, whereas adding `CMS` levels (`Hope-1` to `Hope-3`) progressively recovers single-language ChRF performance.
- **Long-context recall and QA gains, though multi-key NIAH remains far below softmax attention without hybridisation (§9.1–§9.2, Fig. 7, Table 1):** Adding `CMS` levels improves `LongHealth`, `QASPER`, and `MK-NIAH` over `ICL` and `DuoAttention` (Fig. 7). On scratch-trained RULER `16K` (Table 1), `Hope` beats pure recurrent baselines (`Titans`, `RWKV-7`, `Comba`) on `S-NIAH-3` (`24.8%` vs `21.2%` Titans) and `MK-NIAH-1` (`14.8%` vs `8.2%` Titans), while `Hope-Attention` matches or slightly exceeds full `Transformer` (`42.4%` vs `40.8%` on `S-NIAH-3`; `60.8%` vs `61.4%` on `MK-NIAH-1`).

## Limitations

- **Online consolidation only *postpones* forgetting under fixed parameter capacity:** As the authors explicitly note in §1.1 (and revisit in [[Language Models Need Sleep - Behrouz et al. 2026]], §1 & §2.2), `Hope` performs *online* consolidation across fixed-size blocks; when lower-frequency blocks reach their update boundary, capacity remains fixed and interference recurs without offline distillation or parameter expansion.
- **Pure `Hope` still trails softmax attention on exact multi-key / UUID retrieval (Table 1):** At `16K` without global softmax attention (`Hope` vs `Hope-Attention`), `MK-NIAH-1` drops from `60.8%` to `14.8%`, showing parametric compression remains lossy for arbitrary exact keys.
- **Computational and memory overhead (§7.2, §9.1):** Maintaining multiple `CMS` levels and inner gradient states increases memory footprint (preventing direct compute-matched comparison with `Cartridges`, §9.1).

## Critical assessment

*Interpretation (mine).* `Nested Learning` contributes an important conceptual lens: "memory" vs "weights" is not a binary split, but a spectrum of update frequencies and compression ratios. However, Table 1 quietly reinforces the same lesson as [[TTT-E2E - Tandon et al. 2025]]: parametric multi-timescale MLPs (`Hope` without global attention) lose most exact multi-key details (`14.8%` vs `60.8%` at 16K). Multi-frequency parametric memory helps preserve *statistical and procedural abstractions* across sequential episodes, not exact, provenance-tagged propositions.

## Relevance to Elio

- **Informs** [[06 - Knowledge & Memory/Memory Consolidation and Revision]] and [[Literature Synthesis - Continual Learning and Parametric Adaptation]]: motivates separating update timescales so fast conversational fluctuations do not immediately rewrite slow stable representations.
- **Qualifies** [[08 - Ideas & Questions/Should Any Persistent Learning Live in Model Weights Rather Than Explicit Memory?]]: even multi-timescale `CMS` weights remain model-bound and lossy on exact multi-key retrieval, supporting an explicit store for verifiable facts and provenance (`Core Principle 6`, `Core Principle 10`).

## Useful quotations or passages

- "Their knowledge is limited to either, the immediate context that fits into their context window, or the knowledge in MLPs that stores long-past, before the onset of *'end of pre-training.'*" (§1)
- "The higher the lowest-frequency the lower the performance. As discussed above, the lowest-frequency memory is the most persistent memory of the model and so increasing it means that the model has a weaker but more adaptive long-term memory." (§9.1)

## Related

- [[Titans - Behrouz et al. 2024]]
- [[Language Models Need Sleep - Behrouz et al. 2026]]
- [[TTT-E2E - Tandon et al. 2025]]
- [[06 - Knowledge & Memory/Memory Consolidation and Revision]]
