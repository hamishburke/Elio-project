---
title: "Diffusion Chain of Lateral Thought (DCoLT) - Huang et al. 2025"
type: literature
status: investigating
created: 2026-12-10
updated: 2026-12-11
authors: [Zemin Huang, Zhiyang Chen, Zijun Wang, Tiancheng Li, Guo-Jun Qi]
year: 2025
doi: 10.48550/arXiv.2505.10446
url: https://arxiv.org/abs/2505.10446
tags:
  - language-models
  - diffusion-language-models
  - reasoning
  - reinforcement-learning
related:
  - "[[Diffusion of Thought (DoT) - Ye et al. 2024]]"
  - "[[Large Language Diffusion Models (LLaDA) - Nie et al. 2025]]"
  - "[[Literature Synthesis - Iterative Refinement of Working State]]"
---

# Diffusion Chain of Lateral Thought (DCoLT) - Huang et al. 2025

## Citation

Huang, Z., Chen, Z., Wang, Z., Li, T., & Qi, G.-J. (2025). *Reinforcing the Diffusion Chain of Lateral Thought with Diffusion Language Models.* NeurIPS 2025. arXiv:2505.10446v3 [cs.CL] (31 Oct 2025). Code: https://github.com/maple-research-lab/LLaDOU. Accessed: 2026-12-10. Version read: arXiv v3. The NeurIPS 2025 acceptance is from the arXiv comment field. Verification (2026-12-10): read the full PDF text (§1–§5 and Appendices A–C).

## Research question

If every intermediate state of a diffusion LM's reverse process is treated as a "thinking action", and the whole trajectory is optimised with outcome-only reinforcement learning, does reasoning improve over SFT and RL baselines?

## Method

- **Framing (§3.1).** The sequence of intermediate states $x_{0:N}$ of the reverse process is the "Diffusion Chain of Lateral Thought". The paper contrasts it with chain-of-thought on three properties: *bidirectional* (each token attends to preceding and succeeding content), *format-free* (early intermediate states need not be grammatical or correct), and *nonlinear* (tokens are filled at arbitrary positions).
- **Training.** Outcome-rewarded RL (GRPO) with a rule-based 0/1 reward on the final answer, and no supervision of intermediate steps.
- **SEDD (§3.2, §4.1).** SEDD-medium, about 400M parameters, continuous-time discrete diffusion, tested on Sudoku 4×4 and GSM8K-Aug.
- **LLaDA (§3.3, §4.2).** LLaDA 8B (masked diffusion). An *Unmasking Policy Module* (UPM) scores masked positions, and a Plackett–Luce ranking chooses which K tokens to unmask and "retain" at each step. The order of unmasking becomes a learnable action. Training used 15K public GSM8K and MATH training samples on 16 H800 GPUs. The resulting model is called "LLaDOU".

## Main findings

- **SEDD (Table 1).** SEDD + DCoLT reaches `96.2%` on Sudoku 4×4 and `57.0%` on GSM8K-Aug. SEDD + DoT (SFT) reaches `79.4%` / `53.5%`, and GPT-2 + CoT (SFT) `71.5%` / `43.9%`. The GPT-2 + CoT row is cited to prior work (Deng et al., the paper's reference [10]); its GSM8K-Aug figure is not a result of this paper.
- **LLaDA (Table 2, zero-shot).** LLaDA 8B baseline → LLaDOU: GSM8K `78.3 → 88.1`, MATH `38.9 → 44.6`, HumanEval `39.6 → 59.1`, MBPP `40.2 → 51.6`. These match the gains the unsorted note cited (+9.8, +5.7, +19.5, +11.4). LLaDOU also beats d1-LLaDA (SFT + diffu-GRPO), whose MATH figure in Table 2 is on the MATH-500 subset rather than full MATH.
- **Comparison with autoregressive models.** LLaDOU's `88.1%` GSM8K matches DeepseekMath-RL 7B (`88.2%`, `unverified`: the blind check could not confirm which column this figure sits in; see C6), which was trained on far more data. On MATH and on code, the DeepseekMath and DeepseekCoder instruction models still score higher (Table 2). The DeepseekMath and DeepseekCoder figures are reported from their original papers, not re-run by the authors (Table 2 caption), and some were evaluated with an unknown number of shots.

## Claim verification

Checked on 2026-12-11 against `pdftotext -layout` text of the arXiv v3 PDF (the layout mode keeps table rows intact). `...` marks omitted text. A first blind-judge pass (2026-12-11) judged C4 and C9 `unresolved` because the passages did not by themselves name the dataset, condition or table columns; those passages were lengthened to include captions, headers or the sentence naming the subject, and directions were aligned to the judge's definitions. A second, independent blind pass (2026-12-11) agreed with every row except two, adjudicated by the coordinating agent: C3 is kept as `prior-work-only` (the judge said `supports`, reading the claim's own attribution as confirmed; the vault's rule is that figures a paper cites from earlier work are labelled `prior-work-only`), and C6 is now `unresolved` because the passage does not show which columns 88.2 and 51.7 belong to.

| Claim ID | Claim | Locator | Verbatim passage | Support | Direction |
|---|---|---|---|---|---|
| C1 | DCoLT on SEDD reaches 96.2% accuracy on Sudoku 4×4 and 57.0% on GSM8K-Aug. | §1; Table 1 | After training the DCoLT on the SEDD 400M model, it achieves 96.2% and 57.0% in accuracy on Sudoku 4×4 and GSM8K-Aug | supports | positive |
| C2 | In Table 1 (Sudoku 4×4 / GSM8K-Aug), SEDD + DoT (SFT) scores 79.4 / 53.5 and SEDD + DCoLT (RL) 96.2 / 57.0. | Table 1 | Models Post-Training Sudoku 4×4 GSM8K-Aug ... SEDD + DoT [42] SFT 79.4 53.5 SEDD + DCoLT RL 96.2 57.0 | supports | positive |
| C3 | The GPT-2 + CoT (SFT) baseline row, 71.5 on Sudoku 4×4 and 43.9 on GSM8K-Aug, is cited to prior work [10]. | Table 1 | Models Post-Training Sudoku 4×4 GSM8K-Aug GPT2 + CoT[10] SFT 71.5 43.9 | prior-work-only | not_directional |
| C4 | In Table 2's zero-shot math and code accuracies, LLaDA 8B scores 78.3 GSM8K, 38.9 MATH, 39.6 HumanEval and 40.2 MBPP; LLaDOU (LLaDA + DCoLT) scores 88.1, 44.6, 59.1 and 51.6. | Table 2 | Table 2: Model accuracies on math and code generation benchmarks. ... The numbers in parentheses represent the number of shots for the in-context learning ... Math Code Method Post-Training GSM8K MATH HumanEval MBPP Diffusion Language Models Dream 7B∗ [43] baseline 81.1 (0) 42.9 (0) 51.8 (0) 49.6 (0) LLaDA 8B∗ [27] baseline 78.3 (0) 38.9 (0) 39.6 (0) 40.2 (0) ... LLaDOU (LLaDA + DCoLT) 8B∗ + RL 88.1 (0) 44.6 (0) 59.1 (0) 51.6 (0) | supports | positive |
| C5 | DCoLT-reinforced LLaDA gains +9.8%, +5.7%, +11.4% and +19.5% on GSM8K, MATH, MBPP and HumanEval. | Abstract | DCoLT-reinforced LLaDA boosts its reasoning accuracy by +9.8%, +5.7%, +11.4%, +19.5% on GSM8K, MATH, MBPP, and HumanEval. | supports | positive |
| C6 | DeepseekMath-RL 7B scores 88.2 on GSM8K and 51.7 on MATH, figures reported from its original paper rather than re-run. | Table 2 and caption | others are reported in original papers ... DeepseekMath-RL 7B [36] + SFT† + RL† 88.2 (-) 51.7 (-) | unresolved | not_directional |
| C7 | LLaDOU is trained on 15K public GSM8K and MATH samples and matches DeepseekMath's GSM8K performance (88.1%). | §4.2.2 | LLaDOU is trained on just 15K public training samples from GSM8K and MATH. Despite using nearly two orders of magnitude fewer data for RL training, LLaDOU matches DeepseekMath's performance on GSM8K (88.1%) | supports | positive |
| C8 | The authors state that DCoLT has only been validated on tasks with a verifiable reward function. | §5, Limitations | currently DCoLT is only validated on tasks having a verifiable reward function | supports | not_directional |
| C9 | The authors state that, unlike autoregressive models, diffusion models do not require intermediate reasoning steps to conform to grammatical rules. | §1 | Unlike auto-regressive models, diffusion models generate all tokens in parallel from a prior distribution. Each token can attend freely to all others under a non-causal mask in self attention, and intermediate reasoning steps are not required to conform to grammatical rules during multi-step generation | supports | not_directional |

## Limitations

- *Authors' (§5):* limited data and compute; DCoLT "is only validated on tasks having a verifiable reward function", and general tasks would need a reward model.
- *Mine:* the intermediate states are shaped only by outcome reward, so nothing makes them faithful, inspectable or meaningful as a record of reasons. In the LLaDA variant, unmasked tokens are retained, as in [[Large Language Diffusion Models (LLaDA) - Nie et al. 2025|LLaDA]], so the "lateral" process orders the filling of positions rather than rewriting earlier content. Benchmarks are math and code only. The "lateral thinking" analogy to human cognition is rhetorical framing, not something the paper tests.

## Critical assessment

*Interpretation (mine).* DCoLT shows that the trajectory of a diffusion LM's intermediate states can be optimised as a reasoning process, and that this pays off on verifiable tasks. It supports the unsorted note's claim that "intermediate diffusion states can be meaningful computational steps", but only in the instrumental sense that they lead to correct answers. It says nothing about intermediate states being useful as a *working state for another agent*. Because these states are explicitly allowed to be incomplete and ungrammatical, they are a poor model for Elio's working state, which must stay inspectable and provenance-bearing.

## Relevance to Elio

- **Relates to** [[08 - Ideas & Questions/Can Iterative Refinement of a Working State Improve an Agent's Later Reasoning?]]. It is the strongest verified evidence that iterative non-causal generation can be *trained* to improve reasoning, and it depends on a verifiable outcome reward.
- **Tension with** [[01 - Vision & Philosophy/Core Principles|Core Principle 6 (provenance)]]: optimising intermediate states only for final-answer reward provides no guarantee that they record why a conclusion holds. Compare [[02 - Research/Cognitive Autonomy/Unfaithful Chain-of-Thought Explanations - Turpin et al. 2023]].

## Useful quotations or passages

- "intermediate reasoning steps are not required to conform to grammatical rules during multi-step generation" (§1).
- "DCoLT is only validated on tasks having a verifiable reward function" (§5).

## Related

- [[Diffusion of Thought (DoT) - Ye et al. 2024]]
- [[Large Language Diffusion Models (LLaDA) - Nie et al. 2025]]
- [[Literature Synthesis - Iterative Refinement of Working State]]
