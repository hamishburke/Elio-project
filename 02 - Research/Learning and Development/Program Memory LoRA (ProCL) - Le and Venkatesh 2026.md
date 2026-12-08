---
title: "Program Memory LoRA (ProCL) - Le and Venkatesh 2026"
type: literature
status: investigating
created: 2026-12-08
updated: 2026-12-08
authors: [Hung Le, Svetha Venkatesh]
year: 2026
doi: 10.18653/2026.findings-emnlp.1048
url: https://aclanthology.org/2026.findings-emnlp.1048/
tags:
  - continual-learning
  - lora
  - catastrophic-forgetting
  - memory
  - parameter-efficient-tuning
related:
  - "[[Self-Adapting Language Models (SEAL) - Zweiger et al. 2025]]"
  - "[[Language Models Need Sleep - Behrouz et al. 2026]]"
  - "[[Literature Synthesis - Continual Learning and Parametric Adaptation]]"
---

# Program Memory LoRA (ProCL) - Le and Venkatesh 2026

## Citation

Le, H., & Venkatesh, S. (2026). *Continual Fine-Tuning of Large Language Models via Program Memory.* In *Findings of the Association for Computational Linguistics: EMNLP 2026*, pp. 22177–22193, Budapest, Hungary. DOI: 10.18653/2026.findings-emnlp.1048. Preprint: arXiv:2605.13162v1 [cs.LG] (13 May 2026). Affiliation: Deakin Applied AI Initiative, Deakin University. Accessed: 2026-12-08. Version: Findings of EMNLP 2026 / arXiv v1. Verification (2026-12-08): Verified metadata on ACL Anthology and read the full HTML text of arXiv:2605.13162v1 (§1–§6).

## Research question

Can partitioning a single LoRA adapter into attention-routed "program memory" slots during sequential task training—combined with moving-average consolidation into a static inference adapter—reduce cross-task gradient interference and catastrophic forgetting without adding deployment latency or external replay buffers?

## Method

- **Program-partitioned LoRA and batch-routed training (§4.1–§4.2):** Splits a rank-$R$ LoRA factor $W \in \mathbb{R}^{R \times D}$ into $N$ slots $W^{(1)}, \dots, W^{(N)} \in \mathbb{R}^{(R/N) \times D}$ (default $N = 4$). Mean-pooled input embeddings pass through a lightweight encoder to query learnable slot keys via $N$-head softmax attention, averaged across each training mini-batch ($\bar{\alpha}_h$) to softly compose $\hat{W}(x)$.
- **Reference anchoring and EMA consolidation (§4.3):** Forms the executing training adapter $W_{\text{exec}} = \gamma W_{\text{orig}} + \hat{W}(x)$ against a frozen pre-task reference $W_{\text{orig}}$, then folds updates into $W$ via exponential moving average $W \leftarrow (1 - \lambda)W + \lambda W_{\text{exec}}$ (default $\lambda = 0.9$). **At inference time, routing and $W_{\text{orig}}$ are discarded** and $W$ is used as a single standard LoRA adapter ($6\text{--}8\times$ faster inference than routed `DEAL`, §4.3 & §5.4).
- **Benchmarks and models (§5.1):** Evaluated over 3 runs across `Llama-3.2-3B`, `Llama-3.1-8B`, `Qwen3-4B`, `Qwen3-8B`, and `Flan-T5-Base`/`Large` on (1) sequential 3-task QA (`BoolQ -> SQuAD -> AdversarialQA`, 5K train / 1K test per task) against `Seq-LoRA`, `EWC`, `Replay`, `O-LoRA`, and `DEAL`, and (2) 3-, 4-, and 15-task text-classification curricula.

## Main findings

- **Improves continual QA retention over sequential, orthogonal, and replay LoRA baselines (§5.2, §5.4, Table 1, Fig. 1):** Across the 6 backbones on sequential QA, `ProCL` averages `69.1% ± 1.1` vs `61.2%` (`Seq-LoRA`), `61.2%` (`Replay`), `61.7%` (`EWC`), `61.9%` (`O-LoRA`), and `66.2%` (`DEAL`), with its largest gain on `Qwen3-4B` (`72.5%` vs `52.5%` `Seq-LoRA` and `68.2%` `DEAL`). On the 15-task classification curriculum, `ProCL` beats `DEAL` by `+0.9` to `+1.3` points across all four tested backbones (Table 2).
- **Both frozen reference anchoring and consolidation matter (§5.3, Table 3):** Ablating $W_{\text{orig}}$ drops QA accuracy from `69.8% -> 65.9%` (`LLaMA-3.2-3B`) and `72.5% -> 67.1%` (`Qwen3-4B`); replacing learned routing with random or uniform weights consistently hurts (`72.5% -> 68.6%` / `70.1%` on `Qwen3-4B`).

## Limitations

- **Forgetting is reduced, not eliminated (§5.4, Fig. 1; §6, Limitations):** `BoolQ` accuracy still drops by `~4.6` to `<10` percentage points after two subsequent QA tasks (Fig. 1), and the authors note two structural limits: (1) **routing collapse** onto a few dominant slots when tasks share overlapping surface features, and (2) **fixed slot capacity** ($N = 4$; increasing to $N = 16$ degraded `LLaMA-3.2-3B` from `69.78%` to `66.29%`, §5.4), which bottlenecks long open-ended task streams.
- **Assumes task-homogeneous training batches (§4.2) and folds into one undifferentiated matrix (§4.3):** Batch-averaged routing ($\bar{\alpha}_h$) assumes each batch comes predominantly from one task, and folding into a single static $W$ means individual learned items cannot be selectively inspected or rolled back without rolling back the entire adapter.
- **Broader Impacts warning noted by the authors themselves:** Improved parametric retention also preserves *outdated or biased information* without a mechanism for targeted forgetting (§6, Broader Impacts).

## Critical assessment

*Interpretation (mine).* Reading the primary text corrects an important conflation in the original inbox note: `ProCL` does **not** maintain separate named domain/preference/behaviour adapters at deployment—it uses soft attention over sub-rank slices during training and merges them into **one static LoRA matrix** for inference. It is solid evidence that naive sequential LoRA (`Seq-LoRA`) forgets badly (`52.5%` vs `72.5%` on `Qwen3-4B`) and that structured subspace routing helps on task benchmarks, while also confirming that fixed-rank adapters still lose `~5–10` points over just three sequential QA datasets and cannot selectively retract a single discredited fact.

## Relevance to Elio

- **Qualifies** LoRA consolidation ideas in [[Literature Synthesis - Continual Learning and Parametric Adaptation]] and [[08 - Ideas & Questions/Should Any Persistent Learning Live in Model Weights Rather Than Explicit Memory?]]: demonstrates both the state of the art and the remaining forgetting/retraction limits of continual LoRA on `3B–8B` open-weight models.
- **Reinforces** [[06 - Knowledge & Memory/Memory Consolidation and Revision]]: parametric LoRA consolidation averages updates into opaque weights ($W \leftarrow (1-\lambda)W + \lambda W_{\text{exec}}$), so time-varying or retractable claims belong in explicit memory rather than adapter weights.

## Useful quotations or passages

- "At inference time, we discard the routing mechanism and directly use the consolidated adapter $W$ (i.e., $W_{\text{exec}} = W$)." (§4.3)
- "ProCL has two key limitations. First, its effectiveness relies on the emergence of routing specialization. When tasks are highly similar or share overlapping features, the routing may collapse to a few dominant programs... Second, ProCL assumes a fixed set of programs; as the number or diversity of tasks grows, this fixed capacity may become a bottleneck..." (§6, Limitations)
- "However, improved retention may also preserve outdated or biased information if not carefully managed." (§6, Broader Impacts)

## Related

- [[Self-Adapting Language Models (SEAL) - Zweiger et al. 2025]]
- [[Language Models Need Sleep - Behrouz et al. 2026]]
- [[Literature Synthesis - Continual Learning and Parametric Adaptation]]
