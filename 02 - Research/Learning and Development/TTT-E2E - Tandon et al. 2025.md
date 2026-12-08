---
title: "TTT-E2E - Tandon et al. 2025"
type: literature
status: investigating
created: 2026-12-08
updated: 2026-12-08
authors: [Arnuv Tandon, Karan Dalal, Xinhao Li, Daniel Koceja, Marcel Rød, Sam Buchanan, Xiaolong Wang, Jure Leskovec, Sanmi Koyejo, Tatsunori Hashimoto, Carlos Guestrin, Jed McCaleb, Yejin Choi, Yu Sun]
year: 2025
doi: 10.48550/arXiv.2512.23675
url: https://arxiv.org/abs/2512.23675
tags:
  - continual-learning
  - test-time-training
  - fast-weights
  - long-context
  - meta-learning
related:
  - "[[Titans - Behrouz et al. 2024]]"
  - "[[In-Place Test-Time Training - Feng et al. 2026]]"
  - "[[Literature Synthesis - Continual Learning and Parametric Adaptation]]"
---

# TTT-E2E - Tandon et al. 2025

## Citation

Tandon, A., Dalal, K., Li, X., Koceja, D., Rød, M., Buchanan, S., Wang, X., Leskovec, J., Koyejo, S., Hashimoto, T., Guestrin, C., McCaleb, J., Choi, Y., & Sun, Y. (2025). *End-to-End Test-Time Training for Long Context.* arXiv:2512.23675v2 [cs.LG] (31 Dec 2025). Affiliations: Stanford University; Astera Institute; UC Berkeley; UC San Diego; NVIDIA. Code: https://github.com/test-time-training/e2e. Accessed: 2026-12-08. Version: preprint v2. Verification (2026-12-08): Read the full HTML text of v2 (§1–§5).

## Research question

If long-context modelling is treated as continual next-token-prediction training at inference time—paired with outer-loop meta-learning so weights are initialised specifically for post-update loss—can a standard sliding-window Transformer match full-attention context scaling at constant $O(1)$ per-token inference cost?

## Method

- **Inner-loop end-to-end TTT + sliding-window attention (§2.1–§2.3):** Uses a standard Transformer with sliding-window attention (`SWA`, default window $k = 8\text{K}$). Incoming context is partitioned into mini-batches of size $b = 1\text{K}$ ($k \ge b$), and after each mini-batch the model takes a gradient-descent step directly on the end-of-network cross-entropy next-token prediction loss (rather than layer-wise key–value reconstruction `TTT-KVB`, §2.4). Only MLP weights in the **last $1/4$ of Transformer blocks** are updated, while a second static "safe" MLP per updated block preserves pretrained knowledge (§2.3.1).
- **Outer-loop meta-learning (§2.2):** Pretrains initial weights $W_0$ by differentiating through the inner-loop test-time gradient updates ("gradients of gradients") so training loss matches post-TTT test loss (`TTT-E2E` vs `TTT-naive` dynamic evaluation).
- **Scale and benchmarks (§3.1):** Models from `125M` to `3B` parameters pretrained on `DCLM-Baseline` (up to `164B` tokens for `3B` at `8K`) and context-extended on `Books` up to `128K`; compared against full attention, `SWA`, `5:1` hybrid `SWA`/full attention, `Mamba 2`, `Gated DeltaNet`, and `TTT-KVB` on `Books` test loss, `RULER S-NIAH` (`8K–128K`), long decoding (`8K` prefill + `8K` decode), and H100/H200 latency.

## Main findings

- **Matches full-attention test-loss scaling up to 128K at $2.7\times$ faster prefill (§3.3–§3.4, §3.7, Figs. 1, 5, 6):** On `3B` models trained on `164B` tokens, `TTT-E2E` maintains a constant negative loss gap below full attention from `8K` to `128K` on `Books`, whereas `Mamba 2`, `Gated DeltaNet`, `TTT-KVB`, and `SWA` degrade as context grows (Fig. 1 left). Prefill latency per token remains constant regardless of context length ($2.7\times$ faster than full attention at `128K` on an H100, Fig. 1 right). Naive dynamic evaluation without outer meta-learning (`TTT-naive`) barely improves over the attentionless baseline (Fig. 2 right).
- **Severe failure on exact Needle-in-a-Haystack recall at long context (§3.5, Table 2):** On `RULER` passkey, number, and UUID needle retrieval (`S-NIAH-1/2/3`) at `128K`, full attention achieves `0.99 / 0.86 / 0.64`, whereas `TTT-E2E` collapses to **`0.06 / 0.05 / 0.03`** (essentially tied with `SWA` at `0.07 / 0.05 / 0.05` once the needle leaves the `8K` sliding window). The authors note explicitly that `TTT-E2E` works via *lossy compression* that discards seemingly irrelevant details such as arbitrary target strings (§3.5).

## Limitations

- **Lossy compression drops arbitrary specific facts outside the attention window (§3.5, Table 2):** Any isolated identifier, citation, date or passkey not predictable from or reinforced across the surrounding passage is lost once the `8K` sliding window passes it.
- **Slow second-order meta-training (§3.7, Fig. 8):** Computing gradients of gradients prevents using standard cuDNN FlashAttention backward kernels and requires $\mathcal{O}(\log T)$ time-wise gradient checkpointing, making `8K` pretraining **$3.4\times$ slower** than full attention on an H200 (only becoming $1.2\times$ faster at `128K`).Warm-starting from a non-TTT checkpoint is left as untested future work (§3.7).
- **Evaluated only on single-sequence base-model perplexity, not cross-session dialogue or conflicting claims (§3.6):** No post-training/RL evaluation, no persistence across independent conversations, and self-training during long generation (`8K` decode) is only checked via `Qwen3-8B-Base` perplexity and 20 inspected samples.

## Critical assessment

*Interpretation (mine).* Table 2 of `TTT-E2E` is one of the clearest empirical boundary results in the test-time-training literature, and an essential corrective to secondary summaries (including the original inbox overview) that treat fast-weight context compression as a general substitute for long-context recall. Compressing a book's style, themes and recurring entities into MLP weights lowers perplexity on narrative continuation, while **erasing exact arbitrary strings (`0.03–0.06` NIAH at 128K)**. For an agent like Elio that relies on exact source citations, dates, identifiers and competing claims (`ADR-0006`), fast weights cannot replace explicit addressable memory.

## Relevance to Elio

- **Refines** [[Literature Synthesis - Continual Learning and Parametric Adaptation]] and [[06 - Knowledge & Memory/Memory Taxonomy]]: distinguishes *gist/distributional compression* (where end-to-end MLP fast weights excel) from *lossless episodic and provenance recall* (where fast weights fail once tokens leave local attention).
- **Supports** keeping explicit records in [[04 - Architecture/Memory Architecture]] and [[06 - Knowledge & Memory/Provenance and Confidence]]: source IDs, dates and exact claims look like "needles" to a next-token compression loss and would be discarded by pure fast-weight state.

## Useful quotations or passages

- "Overall, Transformer with full attention dramatically outperforms the other methods, including ours, especially in long context. This observation, combined with findings from our previous subsections, supports the intuition that the strength of full attention lies in its nearly lossless recall... In contrast, the key mechanism in our method is compression, which leaves out seemingly irrelevant details, such as the target string." (§3.5, Table 2 & text)
- "At training time, TTT-E2E takes gradients of gradients, which is a much less optimized procedure compared to training a regular Transformer... our training latency is $1.2\times$ faster than full attention at 128K context length, but $3.4\times$ slower at 8K." (§3.7)

## Related

- [[In-Place Test-Time Training - Feng et al. 2026]]
- [[Titans - Behrouz et al. 2024]]
- [[02 - Research/Memory and Context/RAG or Long-Context - Li et al. 2024]]
- [[06 - Knowledge & Memory/Context Selection]]
