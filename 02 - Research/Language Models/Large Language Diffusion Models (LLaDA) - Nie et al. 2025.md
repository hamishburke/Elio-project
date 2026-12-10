---
title: "Large Language Diffusion Models (LLaDA) - Nie et al. 2025"
type: literature
status: investigating
created: 2026-12-10
updated: 2026-12-10
authors: [Shen Nie, Fengqi Zhu, Zebin You, Xiaolu Zhang, Jingyang Ou, Jun Hu, Jun Zhou, Yankai Lin, Ji-Rong Wen, Chongxuan Li]
year: 2025
doi: 10.48550/arXiv.2502.09992
url: https://arxiv.org/abs/2502.09992
tags:
  - language-models
  - diffusion-language-models
  - masked-diffusion
  - reversal-curse
related:
  - "[[D3PM - Austin et al. 2021]]"
  - "[[Diffusion Chain of Lateral Thought (DCoLT) - Huang et al. 2025]]"
  - "[[Literature Synthesis - Iterative Refinement of Working State]]"
---

# Large Language Diffusion Models (LLaDA) - Nie et al. 2025

## Citation

Nie, S., Zhu, F., You, Z., Zhang, X., Ou, J., Hu, J., Zhou, J., Lin, Y., Wen, J.-R., & Li, C. (2025). *Large Language Diffusion Models.* 39th Conference on Neural Information Processing Systems (NeurIPS 2025). arXiv:2502.09992v3 [cs.CL] (18 Oct 2025). Renmin University of China and Ant Group. Accessed: 2026-12-10. Version read: arXiv v3. The NeurIPS 2025 venue is from the paper's footer. Verification (2026-12-10): read the full PDF text (§1–§5 and Appendices A–B).

The unsorted note named LLaDA only through a survey summary and through [[Diffusion Chain of Lateral Thought (DCoLT) - Huang et al. 2025|DCoLT]]. It is filed here because DCoLT's main results are built on it, and its sampler bears directly on whether diffusion LMs "revise".

## Research question

Do the core capabilities of large language models, such as scaling, in-context learning and instruction following, depend on autoregressive modelling, or can a masked diffusion model trained from scratch at 8B scale match them?

## Method

- **Model (§2.1).** A masked diffusion model. In the forward process each token is masked independently with probability $t \sim U[0,1]$. A bidirectional Transformer "mask predictor" predicts all masked tokens at once. The training loss is "an upper bound on the negative log-likelihood".
- **Scale (§2.2–§2.3).** 8B parameters, pretrained from scratch on 2.3T tokens using 0.13M H800 GPU hours, then supervised fine-tuning on 4.5M pairs. No reinforcement learning alignment.
- **Sampling (§2.4; Appendix Algorithms 4–5).** Generation starts from a fully masked response of user-specified length. At each step all masks are predicted, then a fraction is re-masked. In the default *low-confidence remasking*, positions that are already unmasked keep their token with confidence 1 (Algorithm 5, lines 5–6). Only the *newly predicted* tokens with the lowest confidence are re-masked. Semi-autoregressive (block) sampling is also supported.

## Main findings

- **Competitive with LLaMA3 8B on several benchmarks (Table 1, base models).** For example, MMLU `65.9` vs `65.4`; GSM8K (4-shot) `70.3` vs `48.7`; HumanEval `35.4` vs `34.8`. Weaker on BBH (`49.7` vs `62.1`) and Hellaswag (`70.5` vs `79.1`). LLaMA3 was trained on 15T tokens, against LLaDA's 2.3T.
- **After SFT (Table 2)** LLaDA 8B Instruct trails LLaMA3 8B Instruct (which also had RL) on GSM8K (`69.4` vs `78.3`) and MMLU (`65.5` vs `68.4`).
- **Reversal (§3.3, Table 4).** On 496 Chinese poem sentence pairs, LLaDA 8B Instruct scores `51.8` forward and `45.6` reversal. GPT-4o (2024-08-06) scores `82.7` / `34.3`. LLaDA is far behind going forward but ahead on reversal.
- **Remasking ablation (Appendix B, Table 9).** Low-confidence remasking consistently beats random remasking (e.g. `70.0` vs `21.3` on one GSM8K setting).

## Limitations

- *Authors' (§5):* generation length is a fixed hyperparameter; the comparison with autoregressive models at matched data was limited to under $10^{23}$ FLOPs; no KV cache or other system optimisation; no RL alignment; "integration into agent-based systems" is "not fully understood".
- *Mine:* the headline comparisons are against baselines trained under different data and recipes. The reversal result rests on a single 496-item task.

## Critical assessment

*Interpretation (mine).* LLaDA shows that diffusion LMs are now a credible general-purpose model class at 8B, so a diffusion component in an agent is no longer purely speculative. For the refinement question, though, the important detail is the sampler. Under LLaDA's default procedure a committed token is never reopened. The iteration decides *which positions to fill next*; it does not *revise what was already written*. "Diffusion" therefore does not automatically mean "iterative revision of content". A revision-capable sampler, or a corruption process that can reopen committed tokens, would have to be chosen deliberately, and [[D3PM - Austin et al. 2021|D3PM]] found such corruption processes weaker for text.

## Relevance to Elio

- **Challenges** a premise of the unsorted note (treated in [[Literature Synthesis - Iterative Refinement of Working State]]): that diffusion's iterative process naturally "revises, reorganises and refines" an existing representation.
- **Relates to** [[04 - Architecture/Model Abstraction]]: a bidirectional model with infilling might suit editing structured records. That is an untested possibility, not an established finding.

## Useful quotations or passages

- "the remasking strategy should be purely random. However, inspired by the annealing tricks of sampling in LLMs [...], we adopt a low-confidence remasking strategy" (§2.4).

## Related

- [[D3PM - Austin et al. 2021]]
- [[Diffusion Chain of Lateral Thought (DCoLT) - Huang et al. 2025]]
- [[Literature Synthesis - Iterative Refinement of Working State]]
