---
title: "D3PM - Austin et al. 2021"
type: literature
status: investigating
created: 2026-12-10
updated: 2026-12-11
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
- **Speed.** On text8 the absorbing model is reported as "nearly 20x faster than an autoregressive transformer of the same size" (§5.1). The paper does not say which configurations this ratio compares, and the sample times in Table 1 do not make it obvious, so treat it as the authors' statement rather than a checked figure. *Interpretation (mine).*

## Claim verification

Checked on 2026-12-11 against `pdftotext -layout` text of the arXiv v3 PDF (the layout mode keeps table rows intact). `...` marks omitted text or cells. Blind-judge round 1 (2026-12-11) judged most table rows `unresolved` because passages lacked captions or headers; passages were lengthened to include them, and directions were aligned to the judge's definitions (C5 left without a direction: "only narrowly improves" is neither a clear gain nor a null effect). A second, independent blind pass (2026-12-11) agreed with every row; C6's direction was changed to `not_directional` to match it, since the claim only reports values.

| Claim ID | Claim | Locator | Verbatim passage | Support | Direction |
|---|---|---|---|---|---|
| C1 | On text8 (Table 1), the absorbing (mask) D3PM was the best-performing D3PM variant. | §5.1, Table 1 | Table 1: Quantitative results on text8. ... Table 1 shows that for D3PM, the D3PM absorbing model performed the best, exceeding the uniform and NN diffusion models. ... D3PM with the mask absorbing token was by far the best performing model | supports | positive |
| C2 | On text8 at 1000 model steps, D3PM uniform, NN and mask reach NLL bounds of ≤ 1.61, ≤ 1.59 and ≤ 1.45 bits/char respectively. | Table 1 | Table 1: Quantitative results on text8. ... Model Model steps NLL (bits/char) (↓) Sample time (s) (↓) ... D3PM uniform [20] (ours) 1000 ≤ 1.61 ± 0.02 3.6 ± 0.4 D3PM NN (Lvb ) (ours) 1000 ≤ 1.59 ± 0.03 3.1474 ± 0.0002 D3PM mask (Lλ=0.01 ) (ours) 1000 ≤ 1.45 ± 0.02 | supports | not_directional |
| C3 | On text8 at 20 model steps, the absorbing D3PM reaches an NLL bound of ≤ 1.56 bits/char. | Table 1 | Table 1: Quantitative results on text8. ... Model Model steps NLL (bits/char) (↓) Sample time (s) (↓) ... D3PM uniform [20] (ours) 20 ≤ 1.79 ± 0.03 0.0771 ± 0.0005 D3PM NN (Lvb ) (ours) 20 ≤ 1.75 ± 0.02 0.1110 ± 0.0001 D3PM absorbing (Lλ=0.01 ) (ours) 20 ≤ 1.56 ± 0.04 | supports | not_directional |
| C4 | On text8 at 256 steps, the absorbing D3PM's NLL bound (≤ 1.47 bits/char) is worse than the 1.23 of the authors' own Transformer decoder (lower is better). | Table 1 | Table 1: Quantitative results on text8. NLL is reported on the entire test set. Sample times are for generating a single example of length 256. Results are reported on two seeds. All models are standard 12-layer transformers unless otherwise noted. ... Model Model steps NLL (bits/char) (↓) Sample time (s) (↓) ... D3PM absorbing (Lλ=0.01 ) (ours) 256 ≤ 1.47 ± 0.03 0.598 ± 0.002 Transformer decoder (ours) 256 1.23 | supports | negative |
| C5 | On text8, nearest-neighbour D3PM only narrowly improves on uniform D3PM, which the authors call a surprising negative result. | §5.1, Table 1 | Table 1: Quantitative results on text8. ... Nearest-neighbor diffusion only narrowly improves upon a D3PM-uniform model: this was a surprising negative result for us, suggesting that not all notions of structure are meaningful. | supports |  |
| C6 | On LM1B test perplexity at 1000 inference steps, D3PM uniform scores 137.9, NN 149.5 and absorbing 76.9; the authors' Transformer is listed at 43.6 (lower is better). | Table 2 | Table 2: Quantitative results on LM1B. Perplexity reported on the test set. ... Metric: Perplexity (↓) Sample time‡ (s) (↓) inference steps: 1000 128 64 1000 128 64 D3PM uniform 137.9 ± 2.1 139.2 ± 1.2 145.0 ± 1.2 1.82 0.21 0.08 D3PM NN 149.5 ± 1.3 158.6 ± 2.2 160.4 ± 1.2 21.29 6.69 5.88 D3PM absorbing 76.9 ± 2.3 80.1 ± 1.2 83.6 ± 6.1 1.90 0.19 0.10 Transformer (ours) - 43.6 | supports | not_directional |
| C7 | On LM1B, D3PM NN is worse than D3PM uniform in log-likelihood, which the authors take to suggest that word-embedding similarity may not be a meaningful locality for diffusion. | §5.2 | Table 2 contains results from experiments on LM1B. ... We find, surprisingly, that the D3PM NN model performs worse than the uniform model in terms of log likelihoods ... This suggests that word embedding similarity may not be a meaningful kind of locality in a diffusion process | supports | negative |
| C8 | The authors state that their models are still inferior to strong autoregressive models such as Transformer XL for text generation. | §8 | our models are still inferior to strong autoregressive models like Transformer XL for text generation | supports | negative |
| C9 | In discussing the text8 results, the authors state that their model is nearly 20x faster than an autoregressive transformer of the same size. | §5.1 | Table 1: Quantitative results on text8. ... Table 1 shows that for D3PM, the D3PM absorbing model performed the best ... It is also nearly 20x faster than an autoregressive transformer of the same size. | supports | positive |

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
