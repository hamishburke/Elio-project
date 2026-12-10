---
title: Learning and Development Research
type: navigation
status: active
updated: 2026-12-10
---

# Learning and Development

Path dependence, developmental processes, continual learning and intellectual history.

## Syntheses

- [[Literature Synthesis - Continual Learning and Parametric Adaptation]]: compares depth recurrence, test-time training (fast weights), continual LoRA adaptation and parametric wake/sleep consolidation against explicit memory (2026-12-08).
- [[Literature Synthesis - Exposure Order and Path Dependence]]: in-context, memory-mediated and parametric order effects, with implications for the Exposure Order experiment (2026-12-10).

## Literature

Depth recurrence (latent compute without weight updates)
- [[Recurrent Depth (Huginn) - Geiping et al. 2025]]: unrolled shared-layer latent reasoning (`3.5B`); scales reasoning compute without adding factual storage or cross-session persistence.

Test-time training and fast weights
- [[Titans - Behrouz et al. 2024]]: surprise- and momentum-driven MLP sequence memory with adaptive weight decay.
- [[Nested Learning and Hope - Behrouz et al. 2025]]: multi-frequency `Continuum Memory System` and self-referential `Hope` blocks unifying architectures and optimisers.
- [[TTT-E2E - Tandon et al. 2025]]: end-to-end next-token test-time training on standard Transformer MLPs; matches full-attention perplexity scaling to `128K` at $O(1)$ latency, but loses exact Needle-in-a-Haystack strings outside the sliding window.
- [[In-Place Test-Time Training - Feng et al. 2026]]: drop-in chunk-parallel fast weights repurposing gated-MLP $\mathbf{W}_{\text{down}}$ on pretrained `4B–14B` LLMs, reset at document boundaries.

Continual fine-tuning, self-editing and parametric sleep
- [[Self-Adapting Language Models (SEAL) - Zweiger et al. 2025]]: RL-trained synthetic implication "self-edits" applied via LoRA SFT; outperforms raw-passage SFT on closed-book QA while exhibiting sequential forgetting.
- [[Program Memory LoRA (ProCL) - Le and Venkatesh 2026]]: attention-routed LoRA program slots with reference anchoring and EMA consolidation into a single inference adapter.
- [[Language Models Need Sleep - Behrouz et al. 2026]]: periodic offline MoE parameter expansion, upward self-distillation (*Self-Knowledge Seeding*), and random-expert synthetic *Dreaming*.

Exposure order and path dependence (in context)
- [[Premise Order Effects in Reasoning - Chen et al. 2024]]: reordering equivalent premises cuts reasoning accuracy by over 30%; proof-order presentation is best.
- [[Serial Position Effects - Guo and Vosoughi 2025]]: primacy is the most common serial position effect across models and tasks; prompt mitigations are unreliable.
- [[Evidence Integration and Order Effects - Kawada and Kellis 2026]]: sequential evidence does not commute; later messages weigh more; a prior-weight model unifies primacy, recency and lock-in.
- [[Instruction Drift in Dialogs - Li et al. 2024]]: an initial system frame decays within eight dialogue rounds as attention to it falls.

Exposure order and path dependence (self-generated history)
- [[Sequential Anchoring in Decisions (BiasBuster) - Echterhoff et al. 2024]]: the model's own earlier decisions anchor later ones; all-at-once review changes many decisions.

Exposure order and path dependence (training)
- [[Curriculum Learning - Bengio et al. 2009]]: easy-to-hard training order improves generalisation and appears to reach different local minima.
- [[Factual Knowledge Acquisition in Pretraining - Chang et al. 2024]]: facts accumulate per exposure and are forgotten by a power law since the last exposure.
- [[Loss of Plasticity - Dohare et al. 2024]]: long continual training erodes learnability itself; injecting diversity preserves it.

## Related

- [[03 - Experiments/Intellectual Development/Experiment - Exposure Order and Interpretation|Exposure Order and Interpretation]]
- [[06 - Knowledge & Memory/Memory Consolidation and Revision]]
- [[08 - Ideas & Questions/Should Any Persistent Learning Live in Model Weights Rather Than Explicit Memory?]]
