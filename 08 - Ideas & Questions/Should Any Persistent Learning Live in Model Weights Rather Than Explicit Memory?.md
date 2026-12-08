---
title: "Should Any Persistent Learning Live in Model Weights Rather Than Explicit Memory?"
type: question
status: seed
created: 2026-12-08
updated: 2026-12-08
tags:
  - continual-learning
  - memory
  - lora
  - model-independence
  - consolidation
related:
  - "[[01 - Vision & Philosophy/Core Principles]]"
  - "[[02 - Research/Learning and Development/Literature Synthesis - Continual Learning and Parametric Adaptation]]"
  - "[[06 - Knowledge & Memory/Memory Consolidation and Revision]]"
  - "[[04 - Architecture/Model Abstraction]]"
  - "[[What Does Continuous Runtime Mean?]]"
---

# Should Any Persistent Learning Live in Model Weights Rather Than Explicit Memory?

## The question

If Elio's authoritative knowledge, beliefs and provenance must remain in an explicit, model-independent store ([[01 - Vision & Philosophy/Core Principles|Core Principles 2, 6 and 10]]), is there any class of persistent learning—such as procedural habits, domain reasoning patterns or tool-use fluency—where compiling experience into local model weights (`LoRA`, routed adapters or fast weights) provides durable generalisation gains over explicit retrieval and context selection, **without** violating model portability, provenance or belief retractability?

## Why it matters

External memory systems (`Mem0`, `Zep`, non-closing provenance ledgers) preserve exact records across restarts and model swaps, but leave the underlying model's weights frozen: if the base model repeatedly misapplies a rule or struggles to generalise a newly learned skill, retrieval can only re-supply notes inside the context window. Conversely, recent continual-learning work ([[02 - Research/Learning and Development/Self-Adapting Language Models (SEAL) - Zweiger et al. 2025|SEAL]], [[02 - Research/Learning and Development/Program Memory LoRA (ProCL) - Le and Venkatesh 2026|ProCL]], [[02 - Research/Learning and Development/Language Models Need Sleep - Behrouz et al. 2026|Language Models Need Sleep]]) shows that structured synthetic self-edits and multi-slot/offline consolidation can internalise new domain behaviour into parameters—yet treating adapter weights as primary memory directly threatens three foundational commitments:

1. **Model independence (Core Principle 10):** Adapter tensors and fast-weight states live in one checkpoint's parameter space and break whenever the base model or provider changes ([[04 - Architecture/Model Abstraction]]).
2. **Provenance and non-destructive revision (Core Principles 3, 4, 6 & 12):** Dense weight updates erase source attribution, lose arbitrary exact identifiers ([[02 - Research/Learning and Development/TTT-E2E - Tandon et al. 2025|TTT-E2E]], §3.5 Table 2), and cannot cleanly retract a single discredited premise or downstream conclusion ([[How Should Derived Beliefs Update When Upstream Premises Are Discredited?]]).
3. **Parametric sycophancy risk:** Fine-tuning overnight on raw "user corrections" or conversational concessions would bake social accommodation directly into model weights, making the consensus-laundering observed in [[06 - Knowledge & Memory/Memory Consolidation and Revision]] harder to inspect and undo.

## What do we currently think?

- *Interpretation.* Explicit non-parametric memory and parametric adaptation are complementary only under a strict **source-of-truth hierarchy**:
  - **Explicit store as canonical source:** Facts, episodes, user statements, competing claims, goals, values and revision history must live exclusively in inspectable, model-independent records.
  - **Weights as a disposable compiled cache (hypothesis):** If parametric consolidation (e.g. a local wake/sleep LoRA or `ProCL` adapter) is ever worthwhile, it should be treated like a compiled binary—generated *strictly* from verified explicit records and replay benchmarks, versioned with rollback gates, and discardable or re-compilable from scratch onto a new base checkpoint when the model changes or an upstream premise is retracted.
- *Hypothesis.* For factual and episodic updates, objective-sensitive retrieval over an explicit provenance ledger will match or beat LoRA consolidation on exact accuracy, provenance fidelity and retraction, whereas LoRA consolidation compiled from verified synthetic examples (`SEAL`-style implications + replay) will only show an advantage—if at all—on **procedural or compositional transfer** where applying a learned rule in novel situations exceeds fixed context budgets.

## What evidence would help?

- Empirical comparison on a single local open-weight backbone (`4B–27B`) between:
  1. Frozen model + explicit provenance-tagged retrieval,
  2. Offline LoRA (`Seq-LoRA` vs `ProCL`/replay) trained on `SEAL`-style synthetic examples distilled *only* from verified records, and
  3. Hybrid (explicit ledger for facts/provenance + compiled procedural adapter).
- Measurement on **application to novel situations** (compositional transfer), **regression on general capabilities**, **immunity to unverified conversational pressure**, and **recompilation cost after retracting a premise or swapping the base checkpoint**.

## Possible ways to investigate

Once [[00 - Start Here/Current State|Current State]] priorities (Priority 1 cross-session belief persistence and Priority 2 context selection utility) are settled, a small local wake/sleep probe could test the compiled-cache hypothesis without custom pretraining:

- **Wake:** Run a frozen open-weight model with an explicit episodic and provenance ledger; separate verified external/tool outcomes from unverified conversational claims.
- **Consolidation:** Extract candidate procedural or domain lessons *only* from verified outcomes, generate synthetic practice implications ([[02 - Research/Learning and Development/Self-Adapting Language Models (SEAL) - Zweiger et al. 2025|SEAL]]), deduplicate against contradictions, and mix with a fixed replay/regression set.
- **Sleep & gate:** Train a versioned LoRA adapter, evaluate against the frozen baseline + explicit retrieval on held-out transfer tasks, exact-fact retention, sycophancy resistance, and premise retraction, and reject any adapter update that regresses baseline capabilities or leaks unverified claims.

## Related

- [[02 - Research/Learning and Development/Literature Synthesis - Continual Learning and Parametric Adaptation]]
- [[06 - Knowledge & Memory/Memory Consolidation and Revision]]
- [[What Does Continuous Runtime Mean?]]
- [[How Should Derived Beliefs Update When Upstream Premises Are Discredited?]]
- [[04 - Architecture/Model Abstraction]]
