---
title: "In-Place Test-Time Training - Feng et al. 2026"
type: literature
status: investigating
created: 2026-12-08
updated: 2026-12-08
authors: [Guhao Feng, Shengjie Luo, Kai Hua, Ge Zhang, Di He, Wenhao Huang, Tianle Cai]
year: 2026
doi: 10.48550/arXiv.2604.06169
url: https://arxiv.org/abs/2604.06169
tags:
  - continual-learning
  - test-time-training
  - fast-weights
  - long-context
  - language-models
related:
  - "[[TTT-E2E - Tandon et al. 2025]]"
  - "[[Titans - Behrouz et al. 2024]]"
  - "[[Literature Synthesis - Continual Learning and Parametric Adaptation]]"
---

# In-Place Test-Time Training - Feng et al. 2026

## Citation

Feng, G., Luo, S., Hua, K., Zhang, G., He, D., Huang, W., & Cai, T. (2026). *In-Place Test-Time Training.* ICLR 2026 (Oral Presentation); arXiv:2604.06169v1 [cs.LG] (7 Apr 2026). Affiliations: ByteDance Seed; Peking University. Code: https://github.com/ByteDance-Seed/In-Place-TTT. Accessed: 2026-12-08. Version: ICLR 2026 / arXiv v1. Verification (2026-12-08): Read the full HTML text of v1 (§1–§9).

## Research question

Can existing pretrained Transformer LLMs gain test-time fast-weight adaptation without architectural replacement or from-scratch meta-pretraining by repurposing the gated-MLP down-projection matrix $\mathbf{W}_{\text{down}}$ under a chunk-parallel, Next-Token-Prediction-aligned objective?

## Method

- **In-place fast weights (§3.1):** Keeps standard attention and gated-MLP input projections ($\mathbf{W}_{\text{up}}, \mathbf{W}_{\text{gate}}$) frozen as slow weights and treats only the final MLP projection $\mathbf{W}_{\text{down}}$ as fast weights updated chunk-wise ($C \in \{512, 1024\}$).
- **LM-aligned associative update & context parallelism (§3.2–§3.4, Algorithm 1):** Instead of reconstructing the current token's representation, defines future-token targets via a causal 1D convolution and learned projection $\hat{\mathbf{V}} = \operatorname{Conv1D}(\mathbf{X}_0)\mathbf{W}_{\text{target}}$ under inner-product loss $\mathcal{L} = -\langle \cdot, \cdot \rangle_F$, yielding an associative linear prefix-sum update across chunks:
  $$\mathbf{W}_{\text{down}}^{(i)} = \mathbf{W}_{\text{down}}^{(i-1)} + \eta \hat{\mathbf{V}}_{[i]}^\top \mathbf{Z}_{[i]} = \mathbf{W}_{\text{down}}^{(0)} + \eta \sum_{j=1}^{i} \Delta \mathbf{W}_j$$
  which executes via parallel `Cumsum` without sequential per-token bottlenecks. **At document boundaries, $\mathbf{W}_{\text{down}}$ is explicitly reset to $\mathbf{W}_{\text{down}}^{(0)}$** to prevent cross-document leakage (§3.4, Alg. 1 line 15).
- **Drop-in and from-scratch experiments (§4.1–§4.3):** Drop-in continual training (`~20B` tokens at `32K` + `~15B` tokens at `128K` with YaRN) on `Qwen3-4B-Base`, `LLaMA-3.1-8B`, and `Qwen3-14B-Base` evaluated on `RULER` (`4K–256K`); plus from-scratch pretraining (`500M`, `1.5B`, `4B`) against full attention, `SWA`, `GLA`, `DeltaNet`, and `LaCT`.

## Main findings

- **Theoretical separation from token reconstruction (§3.3, Theorem 1 & Appendix §7):** In a canonical induction-head setting $(k^*, v^*)$, the NTP-aligned target $\mathbf{v}_{t^*} = \mathbf{e}_{x_{t^*+1}}$ provably increases the expected logit of the true continuation $v^*$ ($\mathbb{E}[\Delta \ell_n[v^*]] \ge \lambda_{\text{lr}} c_{\text{norm}}^2 c_{\text{align}}$) while leaving unrelated logits bounded by $\mathcal{O}(\epsilon)$, whereas current-token reconstruction yields only negligible $\mathcal{O}(\epsilon)$ effect on $v^*$.
- **Consistent drop-in gains on pretrained `4B–14B` open-weight models (§4.1, Tables 1–2):** Under identical continual-training curricula, `Qwen3-4B-Base + In-Place TTT` improves `RULER` over the matched continual-trained `Qwen3-4B-Base` baseline at `64K` (`78.7%` vs `74.3%`), `128K` (`77.0%` vs `74.8%`), and zero-shot `256K` extrapolation (`43.9%` vs `41.7%`), with analogous `64K` gains on `LLaMA-3.1-8B` (`83.7%` vs `81.6%`) and `Qwen3-14B-Base` (`70.6%` vs `67.9%`; `82.5%` vs `81.3%` with YaRN).
- **Still depends heavily on full attention for long-context retrieval (§4.2, Table 3):** On `4B` scratch models, `In-Place TTT + Full Attention` reaches `19.99%` on `RULER-16K` (vs `6.58%` Full Attention baseline), whereas `In-Place TTT + SWA` drops to `7.57%` at `16K` once beyond the sliding window.

## Limitations

- **Not zero-cost "plug-and-play":** Although it avoids architectural redesign, warm-starting `Qwen3-4B-Base` still required **`~35B` tokens of continual pretraining** on H800 GPUs to learn $\operatorname{Conv1D}$ and $\mathbf{W}_{\text{target}}$ (§4.1, §9.1–§9.2).
- **Unbounded additive prefix sum without forgetting gate, reset per document (§3.2, §3.4):** Because Equation 1 is a pure outer-product sum $\mathbf{W}_{\text{down}}^{(0)} + \eta \sum \hat{\mathbf{V}}_{[j]}^\top \mathbf{Z}_{[j]}$ with no decay or delta-rule erasure (unlike [[Titans - Behrouz et al. 2024]]), fast weights are deliberately reset to $\mathbf{W}_{\text{down}}^{(0)}$ at every document boundary; persisting them indefinitely across sessions would accumulate unbounded interference.

## Critical assessment

*Interpretation (mine).* `In-Place TTT` solves two practical blockers of [[Titans - Behrouz et al. 2024]] and [[TTT-E2E - Tandon et al. 2025]]: it retrofits existing `Qwen3` and `LLaMA-3.1` checkpoints and avoids second-order meta-gradients via an analytical rank-sum update. At the same time, inspecting Algorithm 1 corrects an easy misreading in secondary summaries: its fast weights are **session-local working memory reset at document boundaries**, not a cross-session continual-learning store, and without decay gates an unending cross-session sum would saturate $\mathbf{W}_{\text{down}}$.

## Relevance to Elio

- **Grounds** [[Literature Synthesis - Continual Learning and Parametric Adaptation]]: shows how pretrained open-weight checkpoints (`4B–14B`) can acquire sequence-scoped fast weights via `~35B`-token continual adaptation rather than full pretraining.
- **Clarifies** [[08 - Ideas & Questions/Should Any Persistent Learning Live in Model Weights Rather Than Explicit Memory?]]: fast-weight adaptation in `In-Place TTT` is an intra-episode context enhancer, not a substitute for persistent cross-session memory.

## Useful quotations or passages

- "Moreover, at document boundaries, the fast weights are reset to their pre-trained state to prevent context leakage across independent sequences." (§3.4; also Algorithm 1, line 15)
- "In contrast, for the reconstruction target, the expected change in logits is negligible for the correct token: $|\mathbb{E}[\Delta \boldsymbol{\ell}_n[v^*]]| \le \lambda_{\text{lr}} \cdot \epsilon \cdot c_{\text{align}}$." (§3.3, Theorem 1)

## Related

- [[TTT-E2E - Tandon et al. 2025]]
- [[Titans - Behrouz et al. 2024]]
- [[Literature Synthesis - Continual Learning and Parametric Adaptation]]
