---
title: "D3PM - Austin et al. 2021"
type: literature
status: investigating
created: 2026-12-10
updated: 2026-12-10
authors: [Jacob Austin, Daniel D. Johnson, Jonathan Ho, Daniel Tarlow, Rianne van den Berg]
year: 2021
doi: 10.48550/arXiv.2107.03006
url: https://arxiv.org/abs/2107.03006
tags:
  - language-models
  - diffusion-language-models
  - discrete-diffusion
  - iterative-refinement
related:
  - "[[Large Language Diffusion Models (LLaDA) - Nie et al. 2025]]"
  - "[[Diffusion of Thought (DoT) - Ye et al. 2024]]"
  - "[[Literature Synthesis - Iterative Refinement of Working State]]"
---

# D3PM - Austin et al. 2021

## Citation

Austin, J., Johnson, D. D., Ho, J., Tarlow, D., & van den Berg, R. (2021). *Structured Denoising Diffusion Models in Discrete State-Spaces.* Advances in Neural Information Processing Systems 34 (NeurIPS 2021). arXiv:2107.03006v3 [cs.LG] (22 Feb 2023). Google Research, Brain Team. Accessed: 2026-12-10. Version read: arXiv v3. The NeurIPS 2021 venue is confirmed by the paper's own footer. Verification (2026-12-10): read the full text of v3 (§1–§8 and Appendix A) from the PDF.

## Research question

Can diffusion models be made competitive for discrete data such as text and quantised images, and does the choice of corruption (transition) matrix matter?

## Method

- **Framework (§3).** A forward Markov chain corrupts each categorical variable by a transition matrix $Q_t$, and a learned reverse process denoises. The paper generalises the uniform "multinomial diffusion" of Hoogeboom et al. to structured matrices: uniform; absorbing state (a `[MASK]` token, Appendix A.2.2); discretised Gaussian (for ordinal data such as pixels); and token-embedding nearest-neighbour (NN) transitions.
- **Loss (§3.4, Eq. 5).** A hybrid $L_\lambda = L_{vb} + \lambda\,\mathbb{E}[-\log \tilde p_\theta(x_0 \mid x_t)]$, combining the variational bound with an auxiliary cross-entropy term.
- **Connections (§4).** Shows that BERT's objective, autoregressive models (with a deterministic position-by-position masking schedule) and conditional masked language models are special cases or reweightings of absorbing-state D3PMs.
- **Experiments (§5–§6).** Character-level text8 (27 tokens, length-256 chunks), LM1B with an 8,192-token SentencePiece vocabulary (length 128), and CIFAR-10. Text models are 12-layer Transformers; results over two seeds.

## Main findings

- **The mask (absorbing) variant is by far the best for text (§5.1, Table 1).** On text8 at 1,000 steps: absorbing/mask $\le 1.45$ bits/char vs uniform $\le 1.61$ and NN $\le 1.59$. At 20 steps the absorbing model still reaches $\le 1.56$. A same-size autoregressive Transformer decoder scores `1.23`.
- **Embedding-similarity corruption was a negative result (§5.1–§5.2).** NN diffusion "only narrowly improves" on uniform on text8. On LM1B it is *worse* than uniform (perplexity `149.5` vs `137.9` at 1,000 steps). The authors suggest word-embedding similarity "may not be a meaningful kind of locality".
- **Still behind autoregressive models (§5.2, Table 2; §8).** On LM1B the absorbing D3PM reaches perplexity `76.9` (1,000 steps) against `43.6` for a comparable autoregressive Transformer. The authors state that their models "are still inferior to strong autoregressive models like Transformer XL for text generation" (§8).
- **Speed.** On text8 the absorbing model is reported as "nearly 20x faster than an autoregressive transformer of the same size" (§5.1).

## Limitations

- *Authors' (§8):* inferior text quality to strong autoregressive models; standard image metrics have known biases.
- *Mine:* small-scale models (12 layers) and 2021-era baselines. No reasoning or downstream-task evaluation: this is a likelihood and sample-quality paper.

## Critical assessment

*Interpretation (mine).* D3PM is the formal foundation for discrete text diffusion. It shows that corruption need not be masking. But the variant that would let a model *overwrite* an already-generated token (uniform or NN transitions, where every token can change at every step) performed clearly worse on text than masking. In absorbing-state diffusion, a token that has left the `[MASK]` state is never corrupted again in the forward process. So "diffusion revises text" is true of the family in principle, but its best-performing text variant does not revise committed content. This matters for any proposal to use a diffusion model as a *revision* mechanism (see [[Literature Synthesis - Iterative Refinement of Working State]]).

## Relevance to Elio

- **Relates to** [[08 - Ideas & Questions/Can Iterative Refinement of a Working State Improve an Agent's Later Reasoning?]]. It supplies the vocabulary (absorbing vs uniform corruption) needed to say exactly what kind of "refinement" a diffusion model would perform.
- **Challenges** the unsorted note's framing that D3PM "establishes that diffusion need not operate through masking" as a practical basis for revision. Formally true, but on text the masking variant performed best and the structured alternatives performed worse.

## Useful quotations or passages

- "D3PM with the mask absorbing token was by far the best performing model" (§5.1).
- "word embedding similarity may not be a meaningful kind of locality in a diffusion process" (§5.2).

## Related

- [[Large Language Diffusion Models (LLaDA) - Nie et al. 2025]]
- [[Diffusion of Thought (DoT) - Ye et al. 2024]]
- [[Literature Synthesis - Iterative Refinement of Working State]]
