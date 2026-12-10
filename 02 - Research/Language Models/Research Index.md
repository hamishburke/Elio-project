---
title: Language Models Research
type: navigation
status: active
updated: 2026-12-10
---

# Language Models

Pretraining, post-training, base models, instruction tuning and model behaviour.

## Research notes

- [[Base and Instruction-Tuned Models]]: distinctions and empirical probe findings (2026-12-06) comparing dialogue versus dossier behaviour across pure pretrained base and post-trained models.
- [[Literature Synthesis - Iterative Refinement of Working State]]: whether iteratively refining an agent's working state (including by a diffusion model) is supported; sorted from the unsorted inbox on 2026-12-10.

## Literature notes

### Diffusion language models and diffusion reasoning

- [[D3PM - Austin et al. 2021]]: discrete diffusion with uniform, embedding and absorbing (mask) corruption; on text, masking was best.
- [[Diffusion of Thought (DoT) - Ye et al. 2024]]: chain-of-thought in small diffusion LMs; self-correction shown only in qualitative cases.
- [[Large Language Diffusion Models (LLaDA) - Nie et al. 2025]]: 8B masked diffusion LM; its default sampler never reopens committed tokens.
- [[Diffusion Chain of Lateral Thought (DCoLT) - Huang et al. 2025]]: outcome-reward RL over the denoising trajectory; verifiable-reward tasks only.

### Self-refinement and self-correction

- [[Self-Refine - Madaan et al. 2023]]: same-model feedback–refine loop; large gains on preference tasks, almost none on math.
- [[LLMs Cannot Self-Correct Reasoning Yet - Huang et al. 2024]]: intrinsic self-correction lowers reasoning accuracy; counter-evidence to refinement without an external signal.

## Questions

- What is established in the literature?
- Which findings are robust, and under what conditions?
- What remains contested or unknown?
- What does this imply for Elio?
- What experiment could test the relevant claim?
