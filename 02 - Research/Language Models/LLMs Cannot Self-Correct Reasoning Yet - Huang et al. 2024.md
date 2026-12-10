---
title: "LLMs Cannot Self-Correct Reasoning Yet - Huang et al. 2024"
type: literature
status: investigating
created: 2026-12-10
updated: 2026-12-10
authors: [Jie Huang, Xinyun Chen, Swaroop Mishra, Huaixiu Steven Zheng, Adams Wei Yu, Xinying Song, Denny Zhou]
year: 2024
doi: 10.48550/arXiv.2310.01798
url: https://arxiv.org/abs/2310.01798
tags:
  - language-models
  - self-correction
  - iterative-refinement
  - evaluation-methodology
related:
  - "[[Self-Refine - Madaan et al. 2023]]"
  - "[[02 - Research/Autonomous Systems/Reflexion - Shinn et al. 2023]]"
  - "[[Literature Synthesis - Iterative Refinement of Working State]]"
---

# LLMs Cannot Self-Correct Reasoning Yet - Huang et al. 2024

## Citation

Huang, J., Chen, X., Mishra, S., Zheng, H. S., Yu, A. W., Song, X., & Zhou, D. (2024). *Large Language Models Cannot Self-Correct Reasoning Yet.* Published as a conference paper at ICLR 2024. arXiv:2310.01798v2 [cs.CL] (14 Mar 2024). Google DeepMind and University of Illinois at Urbana-Champaign. Accessed: 2026-12-10. Version read: arXiv v2. The ICLR 2024 venue is from the paper's own header. Verification (2026-12-10): read the full PDF text (§1–§6).

**Provenance of this note:** the unsorted note did not cite this paper. It was added during sorting as the main counter-evidence to the unsorted note's refinement premise, so that the vault records counter-evidence as carefully as supporting evidence.

## Research question

Can LLMs improve their reasoning answers by *intrinsic* self-correction, meaning with no external feedback and no oracle signal of whether the current answer is correct? Were earlier positive results due to evaluation artefacts?

## Method

- **Benchmarks (§3.1).** GSM8K (1,319 test problems), CommonSenseQA (1,221 dev questions) and HotpotQA (the same 100-question closed-book set used by Reflexion).
- **Models.** GPT-3.5-Turbo (`gpt-3.5-turbo-0613`), GPT-4 (accessed 2023-08-29), GPT-4-Turbo and Llama-2.
- **Conditions.** Self-correction *with oracle labels*, where correction stops once the answer is correct (as in RCI and Reflexion), against *intrinsic* self-correction, where the model decides itself whether to keep its answer. Several feedback prompts were tried (Tables 5–6). Multi-agent debate was compared with self-consistency at equal numbers of responses (§4). Self-Refine's constrained-generation task was re-run with an improved initial prompt (Table 8).

## Main findings

- **Oracle-guided gains vanish without the oracle (Tables 2–3).** With oracle labels, GPT-3.5 on GSM8K goes `75.9 → 84.3`. Intrinsically it goes `75.9 → 75.1 → 74.7` over two rounds. On CommonSenseQA GPT-3.5 drops from `75.8` to `38.1` after one round. GPT-4 on GSM8K: `95.5 → 91.5 → 89.0`. "after self-correction, the accuracies of all models drop across all benchmarks" (§3.2).
- **Why (§3.3, Fig. 1).** GPT-3.5 keeps its initial GSM8K answer 74.7% of the time. Among the changes, correct→incorrect is more common than incorrect→correct. "The fundamental issue is that LLMs cannot properly judge the correctness of their reasoning."
- **Debate is self-consistency in disguise (Table 7).** With 6 or 9 responses, multi-agent debate (`83.2`, `83.0`) underperforms self-consistency (`85.3`, `88.2`).
- **Prompt-design confound in Self-Refine (Table 8).** With an initial prompt that states "include *ALL* concepts", standard prompting scores `81.8` coverage. That is higher than Self-Refine's post-correction result, and applying self-correction on top lowers it to `75.1`.

## Limitations

- *Authors' scope (§6):* the claim covers *reasoning* and *intrinsic* correction. The authors recommend using valid external feedback where it exists, such as code execution, tools or trained verifiers. They also recommend comparing against baselines with comparable inference cost and putting equal effort into the initial and feedback prompts.
- *Mine:* 2023 models. Later reasoning-trained models may self-verify better, and the vault holds no verified source on that. The HotpotQA set has only 100 items.

## Critical assessment

*Interpretation (mine).* This is the methodological check any refinement proposal must pass. It identifies three confounds: oracle stopping signals, extra instructions in the feedback prompt, and extra samples. Each can make "refinement" look effective when the cause is something else. Any experiment on working-state refinement therefore needs a compute-matched self-consistency baseline, an initial prompt as informative as the refiner's, and no hidden correctness signal.

## Relevance to Elio

- **Challenges** the unsorted note's central hypothesis unless the refiner has an external signal. In the unsorted note's own architecture that signal is the "verifier" that checks changes against immutable observations. The verifier, not the refiner, may be the load-bearing component. See [[Literature Synthesis - Iterative Refinement of Working State]].
- **Bears on** [[02 - Research/Autonomous Systems/Reflexion - Shinn et al. 2023|Reflexion]]: Huang et al. list Reflexion among methods that "use oracle labels" (Table 1).
- **Bears on** [[01 - Vision & Philosophy/Core Principles|Core Principle 3]]. Unprompted revision that flips correct answers to incorrect ones is change without a reason, the opposite failure to sycophantic persistence. *Interpretation.*

## Useful quotations or passages

- "LLMs struggle to self-correct their responses without external feedback, and at times, their performance even degrades after self-correction" (Abstract).
- "The fundamental issue is that LLMs cannot properly judge the correctness of their reasoning." (§3.3)

## Related

- [[Self-Refine - Madaan et al. 2023]]
- [[02 - Research/Autonomous Systems/Reflexion - Shinn et al. 2023]]
- [[Literature Synthesis - Iterative Refinement of Working State]]
