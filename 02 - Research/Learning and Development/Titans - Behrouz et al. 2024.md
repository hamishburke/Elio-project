---
title: "Titans - Behrouz et al. 2024"
type: literature
status: investigating
created: 2026-12-08
updated: 2026-12-08
authors: [Ali Behrouz, Peilin Zhong, Vahab Mirrokni]
year: 2024
doi: 10.48550/arXiv.2501.00663
url: https://arxiv.org/abs/2501.00663
tags:
  - continual-learning
  - test-time-training
  - fast-weights
  - memory
  - long-context
related:
  - "[[Nested Learning and Hope - Behrouz et al. 2025]]"
  - "[[TTT-E2E - Tandon et al. 2025]]"
  - "[[In-Place Test-Time Training - Feng et al. 2026]]"
  - "[[Literature Synthesis - Continual Learning and Parametric Adaptation]]"
---

# Titans - Behrouz et al. 2024

## Citation

Behrouz, A., Zhong, P., & Mirrokni, V. (2024). *Titans: Learning to Memorize at Test Time.* arXiv:2501.00663v1 [cs.LG] (submitted 31 Dec 2024; listed as 2025 on Google Research Publications, https://research.google/pubs/titans-learning-to-memorize-at-test-time/). Affiliation: Google Research. Accessed: 2026-12-08. Version: preprint v1. Verification (2026-12-08): Read the full HTML text of v1 (§1–§6).

## Research question

Can a deep neural memory module trained via meta-learning to update its own weights at test time—guided by gradient-based "surprise", momentum and adaptive weight decay—combine with finite-window attention to outperform Transformers and modern linear RNNs on long-context recall and language modelling?

## Method

- **Neural Long-Term Memory (LMM, §3.1–§3.2):** Parameterises sequence memory $\mathcal{M}_t$ as a multi-layer MLP ($L_{\mathcal{M}} \ge 1$) updated in an inner loop at test time on an $L_2$ associative key–value loss $\ell(\mathcal{M}_{t-1}; x_t) = \|\mathcal{M}_{t-1}(\mathbf{k}_t) - \mathbf{v}_t\|_2^2$:
  $$S_t = \eta_t S_{t-1} - \theta_t \nabla \ell(\mathcal{M}_{t-1}; x_t), \qquad \mathcal{M}_t = (1 - \alpha_t)\mathcal{M}_{t-1} + S_t$$
  where $-\theta_t \nabla \ell$ is *momentary surprise*, $\eta_t S_{t-1}$ is *past surprise* (momentum across consecutive related tokens), and $\alpha_t \in [0, 1]$ is a data-dependent forgetting gate (weight decay). Training is parallelised across chunks using batched matrix multiplications and parallel associative scan (§3.2).
- **Three architectural branches (§3.3, §4.1–§4.3):** Combines (1) *Core* short-term attention (segmented or sliding-window), (2) *Contextual/Long-term neural memory* $\mathcal{M}_t$ (updated at test time), and (3) *Persistent memory* $P = [p_1, \dots, p_{N_p}]$—data-independent learnable prefix tokens **fixed at test time**. Tested in three layouts: Memory as Context (`MAC`), Memory as Gating (`MAG`), and Memory as a Layer (`MAL`), plus standalone `LMM`.
- **Scale and benchmarks (§5.1–§5.7):** Models at `170M`, `340M`, `400M` (`15B` FineWeb-Edu tokens) and `760M` (`30B` tokens) evaluated on WikiText/LAMBADA perplexity, zero-shot commonsense reasoning, RULER Single-NIAH (`2K–16K`), `BABILong` (up to `>2M` tokens), time-series forecasting, and DNA benchmarks.

## Main findings

- **Outperforms linear RNNs and matched-window Transformers up to 760M (§5.2–§5.4, Tables 1–2, Fig. 6):** At `760M`, `Titans (MAC)` (`52.51` avg reasoning accuracy; `19.93` WikiText ppl) and `Titans (MAG)` (`52.50` avg; `18.61` ppl) beat `Transformer++` (`48.69`), `Mamba2` (`48.34`), `TTT` (`47.32`), `Gated DeltaNet` (`49.69`), and hybrid `Gated DeltaNet-H2` (`51.49`). On RULER `S-NIAH-W` at `16K`, `Titans (MAC)` retains `95.2%` vs `0.0%` for `TTT`, `Mamba2`, and `DeltaNet` (Table 2), and scales past `2M` tokens on `BABILong` (Fig. 6).
- **Deep memory, weight decay, and momentum each matter (§5.5, §5.9, Table 5, Fig. 7):** Deeper memory MLPs ($L_{\mathcal{M}} = 2\text{--}4$) lower long-sequence perplexity over linear ($L_{\mathcal{M}} = 1$) matrix memory at a linear throughput cost (Fig. 8). Ablating weight decay (`92.68 -> 85.60` long-context score) or momentum (`92.68 -> 87.12`) degrades `LMM` most sharply (Table 5).

## Limitations

- **Pre-1B scale and sequence-scoped memory (§3.3, §5.1):** All language models in v1 are $\le 760\text{M}$ parameters trained on $\le 30\text{B}$ tokens, requiring training a non-standard architecture from scratch (no open code at v1 publication, §6). Crucially, Titans' "persistent memory" (§3.3) means *frozen, input-independent prefix parameters learned during pretraining*, not cross-session episodic state; the test-time updated weights $\mathcal{M}_t$ track within-sequence context.
- **Unselective surprise on false or adversarial inputs:** Surprise is token-level associative gradient magnitude $\|\mathcal{M}_{t-1}(\mathbf{k}_t) - \mathbf{v}_t\|_2^2$; a confident, unexpected false user assertion produces high surprise without distinguishing source reliability or provenance.

## Critical assessment

*Interpretation (mine).* `Titans` demonstrates why modern fast-weight layers improved over earlier linear RNNs: non-linear MLP state, momentum across spans following a surprising token, and explicit weight decay prevent state saturation over long sequences. For Elio, however, two cautions apply. First, terminology trap: "persistent memory" in `Titans` means *static pretraining prefix weights*, whereas "long-term memory" means *within-sequence fast weights*—neither is a cross-session belief store unless $\mathcal{M}_t$ is explicitly serialised across conversations. Second, memorising by gradient surprise prioritises novel tokens regardless of epistemic warrant, which is useful for long-document compression but unsafe as an unmediated belief-revision rule.

## Relevance to Elio

- **Grounds** [[Literature Synthesis - Continual Learning and Parametric Adaptation]]: canonical formulation of surprise-driven fast-weight sequence memory.
- **Contrasts with** [[06 - Knowledge & Memory/Provenance and Confidence]] and [[06 - Knowledge & Memory/Memory Consolidation and Revision]]: gradient surprise measures *unexpectedness*, not *evidential support*, and opaque MLP fast weights cannot record source citations or support targeted retraction.

## Useful quotations or passages

- "At test time: (i) persistent memory parameters are fixed as they encodes [sic] the knowledge about the task, which should not be changed; (ii) the attention module weights are in-context learner; and (iii) the long-term memory module is still learning (memorizing) the information at test time." (§4.1)
- "To better handle the limited memory, we present a decaying mechanism that consider [sic] the proportion of memory size and the amount of data surprise, resulting in better memory management." (§1)

## Related

- [[Nested Learning and Hope - Behrouz et al. 2025]]
- [[TTT-E2E - Tandon et al. 2025]]
- [[In-Place Test-Time Training - Feng et al. 2026]]
- [[06 - Knowledge & Memory/Memory Consolidation and Revision]]
