---
title: "Large Language Diffusion Models (LLaDA) - Nie et al. 2025"
type: literature
status: investigating
created: 2026-12-10
updated: 2026-12-11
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

## Claim verification

Checked on 2026-12-11 against `pdftotext -layout` text of the arXiv v3 PDF (the layout mode keeps table rows intact). `...` marks omitted text or cells. A first blind-judge pass (2026-12-11) judged C1–C3, C7 and C8 `unresolved` because the passages did not by themselves name the dataset, condition or table columns; those passages were lengthened to include captions, headers or the sentence naming the subject, and directions were aligned to the judge's definitions. A second, independent blind pass (2026-12-11) agreed with every row.

| Claim ID | Claim | Locator | Verbatim passage | Support | Direction |
|---|---|---|---|---|---|
| C1 | Among pre-trained (base) models in Table 1, LLaDA 8B scores 65.9 vs LLaMA3 8B's 65.4 on MMLU, 70.3 vs 48.7 on GSM8K and 35.4 vs 34.8 on HumanEval. | Table 1 | Table 1: Benchmark Results of Pre-trained LLMs. ... LLaDA 8B∗ LLaMA3 8B∗ LLaMA2 7B∗ ... MMLU 65.9 (5) 65.4 (5) ... GSM8K 70.3 (4) 48.7 (4) ... HumanEval 35.4 (0) 34.8 (0) | supports | positive |
| C2 | Among pre-trained (base) models in Table 1, LLaDA 8B is weaker than LLaMA3 8B on BBH (49.7 vs 62.1) and Hellaswag (70.5 vs 79.1). | Table 1 | Table 1: Benchmark Results of Pre-trained LLMs. ... LLaDA 8B∗ LLaMA3 8B∗ LLaMA2 7B∗ ... BBH 49.7 (3) 62.1 (3) ... Hellaswag 70.5 (0) 79.1 (0) | supports | negative |
| C3 | Among post-trained models in Table 2, LLaDA 8B (SFT only) trails LLaMA3 8B (SFT and RL) on MMLU (65.5 vs 68.4) and GSM8K (69.4 vs 78.3). | Table 2 | Table 2: Benchmark Results of Post-trained LLMs. LLaDA only employs an SFT procedure, while other models have extra reinforcement learning (RL) alignment. ... LLaDA 8B∗ LLaMA3 8B∗ LLaMA2 7B∗ ... Post-training SFT SFT+RL ... MMLU 65.5 (5) 68.4 (5) ... GSM8K 69.4 (4) 78.3 (4) | supports | negative |
| C4 | On 496 Chinese poem sentence pairs, LLaDA 8B Instruct scores 51.8 forward and 45.6 reversal, against 82.7 and 34.3 for GPT-4o. | §3.3, Table 4 | we construct a dataset of 496 famous Chinese poem sentence pairs. ... Forward Reversal ... GPT-4o (2024-08-06) 82.7 34.3 ... LLaDA-8B Instruct 51.8 45.6 | supports | mixed |
| C5 | On GSM8K, low-confidence remasking scores 70.0 against 21.3 for random remasking. | Appendix B, Table 9 | BBH GSM8K Math HumanEval MBPP Random Remasking 32.1 21.3 ... Low-confidence Remasking 45.0 70.0 | supports | positive |
| C6 | In the low-confidence remasking sampler, an already-unmasked position keeps its token and is given confidence 1, and the least-confident positions are the ones remasked. | Appendix A, Algorithm 5 | if rti ̸= M then ... r0i = rti , ci = 1 ... the nun positions with the least confidence are selected for remasking | supports | not_directional |
| C7 | LLaDA 8B was pretrained from scratch on 2.3 trillion tokens using 0.13 million H800 GPU hours, then fine-tuned on 4.5 million pairs. | §1 | In particular, LLaDA 8B was pre-trained from scratch on 2.3 trillion tokens using 0.13 million H800 GPU hours, followed by SFT on 4.5 million pairs. | supports | not_directional |
| C8 | The authors state that LLaDA's integration into agent-based systems is not fully understood. | §5 | In addition, LLaDA's ability to process multi-modal data remains unexplored. Its impact on prompt tuning techniques [96] and integration into agent-based systems [97, 98] is still not fully understood. | supports | not_directional |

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
