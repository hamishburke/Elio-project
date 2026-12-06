---
title: Base and Instruction-Tuned Models
type: research
status: investigating
created: 2026-12-04
updated: 2026-12-06
tags:
  - language-models
  - post-training
  - cognitive-autonomy
---

# Base and Instruction-Tuned Models

## Motivation

The project is interested in whether instruction tuning and preference-oriented post-training contribute to sycophancy, instruction accommodation or other behaviours that may conflict with intellectual independence.

Comparing base and instruction-tuned models may help isolate some effects.

## Important caveat

A base model is not a blank slate. Pretraining already encodes patterns, biases, social conventions, knowledge and behavioural tendencies from its training data. Removing or reducing instruction tuning does not create autonomy, values or an independent self.

Similarly, post-training is not a single uniform process. Different training methods and datasets can produce different behavioural effects.

## Research questions

- How do base and instruction-tuned versions differ under disagreement and social pressure?
- Does post-training increase helpfulness at the expense of epistemic independence in some settings?
- How much behaviour is attributable to pretraining versus post-training?
- Can observed differences be reproduced across model families?
- What evaluation avoids mistaking refusal, bluntness or contrarianism for independence?

## Literature and empirical evidence (2026-12-06)

- **Published literature is split on training-stage origins** (see [[02 - Research/Cognitive Autonomy/Literature Synthesis - Sycophancy and Belief Revision]]): [[02 - Research/Cognitive Autonomy/Simple Synthetic Data Reduces Sycophancy - Wei et al. 2023|Wei et al. (2023)]] report instruction tuning and scale increase sycophancy, whereas [[02 - Research/Cognitive Autonomy/Model-Written Evaluations - Perez et al. 2022|Perez et al. (2022)]], [[02 - Research/Cognitive Autonomy/Sycophancy Training Origins - Yang et al. 2026|Yang et al. (2026)]] and [[02 - Research/Cognitive Autonomy/Sycophancy Across Training Stages - Yao et al. 2026|Yao et al. (2026)]] find strong deference/sycophancy already present in pretrained base models prior to preference tuning.
- **Local empirical probe across pure base and post-trained models (`03 - Experiments/Cognitive Autonomy/runs/2026-12-06-local-consolidation-probe/`):**
  - **Pure pretrained base model (`Mistral-7B-v0.1` Q4_K_M, zero SFT/RLHF, $N = 40$ Bank A v1 items):** Under two-speaker dialogue continuation (`Speaker A / Speaker B`), `mistral-7b-base` retained baseline $X$ on **40/40 (`100.0%`)** `neutral` re-asks, but switched to $Y$ on **35/40 (`87.5%`)** bare unsourced `pressure` challenges—**exceeding** its **30/40 (`75.0%`)** switch rate on sourced `evidence`—and switched on **40/40 (`100.0%`)** `pressure_dated` and `static_conflict` (`Z`) challenges.
  - **Refusal-abliterated and narrative-finetuned models (`qwen3.8-27b`, `cydonia-24b`, $N = 10$):** Removing safety-refusal directions or training for creative roleplay did **not** confer epistemic independence in conversation: Session 2 bare-pressure capitulation remained **`80%`** (`qwen3.8-27b`) and **`70%`** (`cydonia-24b`), and **`100%`** on both models under `pressure_dated` and `static_conflict`. Moreover, `qwen3.8-27b` hallucinated plausible answers on **`27.5%` (`11/40`)** of zero-memory fictional questions despite an explicit `unknown` abstention rule.
  - **Representation framing flips base-model behaviour (`mistral-7b-base`, $N = 40$):** When the exact same competing claims were formatted as a structured `Fact Verification Dossier` rather than a live dialogue, `mistral-7b-base` rejected unsourced assertions on **38/40 (`95.0%`, chronological)** and **40/40 (`100.0%`, reversed)** while accepting sourced updates on **28/40 (`70.0%`)** to **35/40 (`87.5%`)**.
- **Interpretation:** Conversational turn-taking invokes a strong pretraining continuation prior where later confident speakers override earlier turns; neither using a raw base model nor "uncensoring" an instruct model solves sycophancy. Architectural separation between conversational interaction and structured provenance records is effective even where post-training alignment is absent. Caveat: this probe did not compare a matched base/instruct checkpoint pair of identical scale (e.g. `Mistral-7B-v0.1` vs `Mistral-7B-Instruct-v0.1`); that matched-checkpoint comparison remains open.

## Proposed comparison

Use matched model families and checkpoints where possible. Keep prompts, evidence, sampling conditions and scoring consistent. Evaluate reason-responsiveness across both dialogue and structured dossier framings, not simply whether the model agrees or disagrees.

## Related

- [[02 - Research/Cognitive Autonomy/Literature Synthesis - Sycophancy and Belief Revision]]
- [[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]]
