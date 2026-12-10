---
title: "Diffusion of Thought (DoT) - Ye et al. 2024"
type: literature
status: investigating
created: 2026-12-10
updated: 2026-12-10
authors: [Jiacheng Ye, Shansan Gong, Liheng Chen, Lin Zheng, Jiahui Gao, Han Shi, Chuan Wu, Xin Jiang, Zhenguo Li, Wei Bi, Lingpeng Kong]
year: 2024
doi: 10.48550/arXiv.2402.07754
url: https://arxiv.org/abs/2402.07754
tags:
  - language-models
  - diffusion-language-models
  - reasoning
  - chain-of-thought
  - self-correction
related:
  - "[[D3PM - Austin et al. 2021]]"
  - "[[Diffusion Chain of Lateral Thought (DCoLT) - Huang et al. 2025]]"
  - "[[Self-Refine - Madaan et al. 2023]]"
  - "[[Literature Synthesis - Iterative Refinement of Working State]]"
---

# Diffusion of Thought (DoT) - Ye et al. 2024

## Citation

Ye, J., Gong, S., Chen, L., Zheng, L., Gao, J., Shi, H., Wu, C., Jiang, X., Li, Z., Bi, W., & Kong, L. (2024). *Diffusion of Thought: Chain-of-Thought Reasoning in Diffusion Language Models.* NeurIPS 2024. arXiv:2402.07754v3 [cs.CL] (5 Dec 2024). The University of Hong Kong, Huawei Noah's Ark Lab and Tencent AI Lab. Accessed: 2026-12-10. Version read: arXiv v3. The NeurIPS 2024 venue is from the arXiv comment field. Verification (2026-12-10): read the full PDF text (§1–§6).

*Title note:* the PDF title reads "Diffusion of Thought", while the arXiv listing reads "Diffusion of Thoughts". The method is named "Diffusion-of-Thought (DoT)".

## Research question

Can chain-of-thought reasoning be carried out by a diffusion language model, with the rationale produced over diffusion timesteps rather than left to right? What does that offer in accuracy, efficiency, self-correction and diversity?

## Method

- **Models (§4.1).** Fine-tunes pretrained diffusion LMs (Plaid 1.3B, a *continuous* diffusion model; SEDD-small 170M and SEDD-medium 424M, *discrete*), and also trains a 12-layer Transformer from scratch. Baselines are fine-tuned GPT-2 small, medium and large (124M–774M), Implicit CoT, and few-shot ChatGPT (`gpt-3.5-turbo-1106`).
- **Variants (§3.2).** Single-pass DoT denoises the whole rationale in parallel. Multi-pass DoT (DoT^MP) generates rationales one thought at a time, each conditioned on the previous ones.
- **Training for self-correction (§3.3).** *Scheduled sampling:* during training, the model is sometimes shown its own earlier predictions, re-noised, instead of noised oracle data, so it learns to recover from its own errors. *Coupled sampling* (DoT^MP): noise is also added to previous thoughts, so a later thought is robust to errors in earlier ones.
- **Tasks (§4.1).** 4×4 and 5×5 digit multiplication (BIG-bench), a boolean logic task, and GSM8K, trained on the GSM8K-Aug augmented data. Rationales are ordinary text tokens (e.g. `<<2*3=6>>`).

## Main findings

- **Simple tasks (§4.2, Table 1).** DoT reaches 100% on 4×4 and 5×5 multiplication and boolean logic with 1–2 sampling steps, "achieving maximum 27× speed-up compared to GPT-2".
- **GSM8K (§4.3, Table 1).** From scratch, DoT reaches only `4.6%`. Fine-tuned from pretrained diffusion LMs: Plaid `32.6%`, SEDD-small `45.3%`, SEDD-medium `53.5%` (`59.4%` with self-consistency). The fine-tuned GPT-2 CoT baselines score `39.0–44.8%`. Few-shot ChatGPT CoT scores `61.5%`, above every DoT configuration without self-consistency.
- **Training ablations (Table 2, Plaid on GSM8K).** Removing scheduled sampling lowers DoT from `32.6` to `31.2`. Removing coupled sampling lowers DoT^MP from `37.7` to `35.5`.
- **Self-correction (§4.6, Table 3).** Evidence is three qualitative GSM8K cases from Plaid DoT with T = 8. In one, an incorrect *earlier* thought (`<2*3=4>`) is corrected at a later timestep after the *later* thoughts and the final answer were already correct. The authors read this as showing that "both prior and latter thoughts can help in the prediction of the current thought".
- **Compute–accuracy trade-off (§4.4).** More diffusion timesteps can buy accuracy, and self-consistency over diverse samples helps further (§4.5).

## Limitations

- *Authors' (§6):* DoT "requires additional training to achieve accurate reasoning"; pretrained diffusion LMs are small and early-stage.
- *Mine:* the self-correction claim rests on hand-picked cases and on ablation gaps of about 1.4–2.2 points, with no variance reported. Models are at most 1.3B parameters, trained on task-specific data, so the work does not show general reasoning gains. The comparison with GPT-2 does not show an advantage over modern autoregressive models: ChatGPT few-shot outperforms. All reasoning stays *inside* one diffusion model, and no external agent or working state is involved.

## Critical assessment

*Interpretation (mine).* DoT is real, primary-source evidence that a diffusion LM can revise an earlier step of a reasoning trace in light of later ones. That is not possible in left-to-right decoding without a second pass. Two things limit how far it carries. First, the clearest revision cases come from the *continuous* model Plaid, where every position stays revisable. Masked discrete models behave differently: see [[Large Language Diffusion Models (LLaDA) - Nie et al. 2025]]. Second, its "self-correction" is the denoiser reconciling a trace with itself. It is not correction against external evidence, which is the kind Elio's principles care about.

## Relevance to Elio

- **Partly supports** the idea behind [[08 - Ideas & Questions/Can Iterative Refinement of a Working State Improve an Agent's Later Reasoning?]] (non-causal revision of intermediate steps is possible), but only within a single model's own trace.
- **Does not support** the unsorted note's stronger architecture (an independent diffusion model refining an autoregressive agent's working context). The unsorted note itself acknowledged this.

## Useful quotations or passages

- "A notable limitation of DoT is its requirement for additional training to achieve accurate reasoning." (§6)
- "the correct thoughts may not appear in a left-to-right paradigm as in the traditional chain-of-thought process" (§4.6)

## Related

- [[D3PM - Austin et al. 2021]]
- [[Diffusion Chain of Lateral Thought (DCoLT) - Huang et al. 2025]]
- [[Self-Refine - Madaan et al. 2023]]
- [[Literature Synthesis - Iterative Refinement of Working State]]
