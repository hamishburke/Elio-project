---
title: "Can Iterative Refinement of a Working State Improve an Agent's Later Reasoning?"
type: question
status: seed
created: 2026-12-10
updated: 2026-12-10
tags:
  - working-state
  - iterative-refinement
  - memory
  - belief-revision
  - diffusion-language-models
related:
  - "[[02 - Research/Language Models/Literature Synthesis - Iterative Refinement of Working State]]"
  - "[[06 - Knowledge & Memory/Memory Consolidation and Revision]]"
  - "[[06 - Knowledge & Memory/Provenance and Confidence]]"
  - "[[06 - Knowledge & Memory/Memory Taxonomy]]"
  - "[[06 - Knowledge & Memory/Context Selection]]"
---

# Can Iterative Refinement of a Working State Improve an Agent's Later Reasoning?

## The question

During a long task an agent builds up a *working state*: observations, candidate hypotheses, links between evidence and hypotheses, open questions and a plan. Most agent designs append to this state, summarise it or rebuild it from retrieval.

**Hypothesis (H1, not established):** a separate process that periodically *revises* the revisable parts of that state, with every change checked against immutable observations, improves the agent's later decisions. The comparison is with append-only or summarise-only state at matched compute.

**Hypothesis (H2, more speculative):** a diffusion language model is a better proposer of such revisions than an autoregressive LLM.

Both hypotheses come from an unsorted note sorted on 2026-12-10 (see [[02 - Research/Language Models/Literature Synthesis - Iterative Refinement of Working State|the synthesis]]). Neither has been tested in this project.

## Why it matters

- Elio is meant to hold a persistent knowledge state ([[01 - Vision & Philosophy/Core Principles|Core Principles 1–2]]). The short-horizon working state of a task is where beliefs are first formed, before anything is consolidated. How it is revised shapes what later reaches [[06 - Knowledge & Memory/Memory Consolidation and Revision|consolidation]].
- A refiner is a mechanism that *changes beliefs*. Elio requires revision to respond to reasons ([[01 - Vision & Philosophy/Core Principles|Core Principle 3]]) and requires provenance to survive ([[01 - Vision & Philosophy/Core Principles|Core Principle 6]]). A refiner that tidies away qualifications or promotes a hypothesis to "fact" would break both, however coherent the result looked.
- [[06 - Knowledge & Memory/Memory Taxonomy]] has no category for a task-scoped working state, and does not say whether hypotheses under investigation are "beliefs". This question exposes that gap.

## What do we currently think?

*Current view, based on* [[02 - Research/Language Models/Literature Synthesis - Iterative Refinement of Working State]]*:*

- **Research finding:** refinement *without an external correctness signal* does not reliably improve reasoning and can make it worse ([[02 - Research/Language Models/Self-Refine - Madaan et al. 2023|Self-Refine]] math results; [[02 - Research/Language Models/LLMs Cannot Self-Correct Reasoning Yet - Huang et al. 2024|Huang et al. 2024]]).
- **Research finding:** a diffusion LM trained for the task can revise its *own* reasoning trace non-causally ([[02 - Research/Language Models/Diffusion of Thought (DoT) - Ye et al. 2024|DoT]], [[02 - Research/Language Models/Diffusion Chain of Lateral Thought (DCoLT) - Huang et al. 2025|DCoLT]]). However, standard masked diffusion does not reopen committed tokens ([[02 - Research/Language Models/Large Language Diffusion Models (LLaDA) - Nie et al. 2025|LLaDA]], [[02 - Research/Language Models/D3PM - Austin et al. 2021|D3PM]]).
- **Interpretation:** if H1 holds, the verifier (what checks each change) is likely to matter more than the proposer. H2 is a long way from current priorities.
- **Open:** no verified source tests a separate refiner over another agent's working state.

## What evidence would help?

- A dedicated literature search for external "state refiners" or "belief-state editors" in agent work, beyond what the unsorted note cited.
- Evidence on whether 2025–2026 reasoning-trained models still fail at intrinsic self-correction.
- Results that separate the contribution of the *verifier* from that of the *refiner*.

## Possible ways to investigate

This is a rough sketch, not a pre-registration. It is adapted from the unsorted note's proposed programme, with controls added from Huang et al.

1. **Conditions:**
   - (a) append-only working state;
   - (b) summarise-only state;
   - (c) same-model Self-Refine of the state;
   - (d) a separate LLM refiner with a verifier that rejects any change not grounded in an immutable observation record;
   - (e) the same as (d) without the verifier;
   - (f) only if (d) beats (c): a diffusion refiner.
2. **Controls:**
   - compute-matched self-consistency;
   - initial prompts as informative as the refiner's prompts;
   - no oracle correctness signals.
3. **Measures:**
   - downstream decision accuracy;
   - correct → incorrect flips;
   - unsupported claims introduced;
   - qualifications or provenance lost relative to the observation record;
   - retention of minority hypotheses that later turn out correct;
   - context size and latency.
4. **Possible task source:** multi-step tasks with accumulating and partly conflicting evidence. The Elio-specific variant: whether a refiner launders a pressured capitulation into the working state, mirroring the `D_summary` consensus-laundering pilot finding in [[06 - Knowledge & Memory/Memory Consolidation and Revision]].

Before running anything, promote this to `03 - Experiments/` with `design-experiment`, and only if [[00 - Start Here/Research Priorities]] or the user calls for it.

## Related

- [[02 - Research/Language Models/Literature Synthesis - Iterative Refinement of Working State]]
- [[06 - Knowledge & Memory/Memory Consolidation and Revision]]
- [[06 - Knowledge & Memory/Provenance and Confidence]]
- [[06 - Knowledge & Memory/Context Selection]]
- [[07 - Decisions/ADR-0006 - Proposal - Decompose Persistence Estimands and Use Non-Closing Provenance Ledgers]]
- [[How Should Derived Beliefs Update When Upstream Premises Are Discredited?]]
- [[Can Context Selection Learn from Outcomes?]]
- [[02 - Research/Memory and Context/Sleep-time Compute - Lin et al. 2025]]
