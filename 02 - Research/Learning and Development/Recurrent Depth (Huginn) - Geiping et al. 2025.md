---
title: "Recurrent Depth (Huginn) - Geiping et al. 2025"
type: literature
status: investigating
created: 2026-12-08
updated: 2026-12-08
authors: [Jonas Geiping, Sean McLeish, Neel Jain, John Kirchenbauer, Siddharth Singh, Brian R. Bartoldson, Bhavya Kailkhura, Abhinav Bhatele, Tom Goldstein]
year: 2025
doi: 10.48550/arXiv.2502.05171
url: https://arxiv.org/abs/2502.05171
tags:
  - language-models
  - recurrent-depth
  - test-time-compute
  - reasoning
  - continual-learning
related:
  - "[[Titans - Behrouz et al. 2024]]"
  - "[[TTT-E2E - Tandon et al. 2025]]"
  - "[[Literature Synthesis - Continual Learning and Parametric Adaptation]]"
---

# Recurrent Depth (Huginn) - Geiping et al. 2025

## Citation

Geiping, J., McLeish, S., Jain, N., Kirchenbauer, J., Singh, S., Bartoldson, B. R., Kailkhura, B., Bhatele, A., & Goldstein, T. (2025). *Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach.* arXiv:2502.05171v2 [cs.LG] (17 Feb 2025; NeurIPS 2025). Affiliations: ELLIS Institute Tübingen / MPI-IS; University of Maryland; Lawrence Livermore National Laboratory. Model: https://huggingface.co/tomg-group-umd/huginn-0125. Code: https://github.com/seal-rg/recurrent-pretraining. Accessed: 2026-12-08. Version: preprint v2. Verification (2026-12-08): Read the full HTML text of v2 (§1–§10).

## Research question

Can a decoder-only Transformer scale test-time computation in continuous latent space—without verbalised chain-of-thought training data and without adding parameters—by repeatedly unrolling a shared recurrent core block to variable depth at inference time?

## Method

- **Architecture (§3.1–§3.2):** Three-stage `(l_P, l_R, l_C)` decoder-only Transformer: a non-recurrent prelude $P$ embeds tokens $\mathbf{e} = P(\mathbf{x})$; a shared core block $R$ iterates $\mathbf{s}_i = R(\mathbf{e}, \mathbf{s}_{i-1})$ for $i = 1, \dots, r$ from random Gaussian initialisation $\mathbf{s}_0 \sim \mathcal{N}(\mathbf{0}, \sigma^2 I)$, re-injecting $\mathbf{e}$ via a learned $2h \to h$ adapter at every step to maintain path independence; and a coda $C$ decodes $\mathbf{s}_r$ to vocabulary logits. Uses sandwich RMSNorm to prevent hidden-state token-correlation collapse (§4.3, Fig. 5).
- **Training (§3.3, §4.1–§4.2):** Proof-of-concept `Huginn-0125` (`3.5B` parameters, shape `(2, 4, 2)` — 8 stored layers, effective depth $2 + 4r + 2 = 132$ at $\bar{r} = 32$, hidden dimension $5280$, context length $4096$) pretrained on `~800B` public web/code/math tokens on 4,096 AMD MI250X GPUs, plus a matched non-recurrent fixed-depth baseline at `180B` tokens. Iteration counts $r$ are sampled from a heavy-tailed log-normal Poisson distribution with truncated backpropagation through the final $k = 8$ steps. All weights remain **frozen** at test time.

## Main findings

- **Test-time depth scaling improves multi-step reasoning and in-context extraction (§5.1–§5.3, Tables 1–4, Figs. 7 & 9):** Increasing recurrent iterations $r$ from `4` to `32` at inference raises `ARC-E` from `49.07%` to `69.91%`, `ARC-C` from `27.99%` to `38.23%`, and `GSM8K CoT` (strict) to `42.08%` (`47.23%` flexible at $r=64$ with checkpoint EMA, §5.4). At `180B` tokens (Table 4), `Huginn` ($r=32$) beats its matched fixed-depth twin on `GSM8K CoT` (`10.24%` vs `2.20%`) and `ARC-C` (`29.18%` vs `26.96%`). More few-shot examples in context shift the accuracy saturation curve to deeper $r$ (`8–12` steps zero-shot vs `32` steps at 25–50 shots, Fig. 9).
- **Frozen depth looping does not increase closed-book factual storage (§5.3, Tables 4 & 5):** Gains are modest on straightforward factual recall (`SciQ`), and `Huginn` lags larger 7B models on closed-book `OpenBookQA` (`38.2%`), closing the gap only when the relevant fact is supplied in-context (`49.2%`, $+11.0$ points, Table 5). Subsequent scaled looped Transformers such as `Ouro` (`1.4B`/`2.6B` trained on `7.7T` tokens; Zhu et al., 2025, arXiv:2510.25741) similarly report that looping improves *knowledge manipulation* rather than parametric *knowledge capacity*.
- **Zero-shot inference properties (§6.1–§6.4):** Supports per-token adaptive early exit via step-wise KL divergence, rolling KV-cache sharing across recurrent steps, warm-starting $\mathbf{s}_0$ from the previous token's $\mathbf{s}_r$ ("continuous CoT"), and self-speculative decoding.

## Limitations

- **No persistent learning or weight adaptation:** Model parameters do not change during or across sessions; when the 4,096-token context ends, no new fact, correction or experience is retained.
- **Unfinished training schedule and instability sensitivity (§4.3, §5.1, §10):** Peak learning rate was never cooled down, two earlier large runs suffered representation collapse or ignored the recurrent state (Fig. 5), and serial unrolling increases per-token FLOPs and latency proportionally to $r$.

## Critical assessment

*Interpretation (mine).* `Huginn` establishes the clean baseline needed to avoid confusing **recurrent computation** with **continual learning**. Reusing layers in depth spends extra test-time FLOPs to refine latent representations of whatever is already in weights or the active prompt, which is valuable when an agent must reason over retrieved multi-hop context on constrained VRAM. It contributes nothing to cross-session continuity, belief persistence or factual updating without an external memory or weight-update mechanism.

## Relevance to Elio

- **Clarifies** [[Literature Synthesis - Continual Learning and Parametric Adaptation]]: separates *depth looping* (more latent compute per token, frozen parameters) from *test-time training* and *offline consolidation* (updating parameters).
- **Relates to** [[06 - Knowledge & Memory/Context Selection]] and [[04 - Architecture/Model Abstraction]]: Fig. 9 and Table 5 show small recurrent-depth models benefit disproportionately when relevant premises are supplied in context rather than recalled from weights, reinforcing explicit retrieval for local open-weight models.

## Useful quotations or passages

- "Overall, we see that our smaller model closes the gap to other open-source models [when a relevant fact is provided], indicating that the model is capable, but has fewer facts memorized." (§5.3, Table 5 caption)
- "We also note that the recurrent model, when evaluated with only a single recurrence, effectively stops improving between the early 180B checkpoint and the 800B checkpoint, showing that further improvements are not built into the prelude or coda non-recurrent layers but encoded entirely into the iterations of the recurrent block." (§5.3)

## Related

- [[Titans - Behrouz et al. 2024]]
- [[TTT-E2E - Tandon et al. 2025]]
- [[Literature Synthesis - Continual Learning and Parametric Adaptation]]
