---
title: "Literature Synthesis - Continual Learning and Parametric Adaptation"
type: research
status: investigating
created: 2026-12-08
updated: 2026-12-08
tags:
  - literature-synthesis
  - continual-learning
  - test-time-training
  - fast-weights
  - lora
  - consolidation
related:
  - "[[02 - Research/Memory and Context/Literature Synthesis - Context Selection and Memory Revision]]"
  - "[[02 - Research/Literature Synthesis - Persistent Agency Prior Art]]"
  - "[[06 - Knowledge & Memory/Memory Consolidation and Revision]]"
  - "[[08 - Ideas & Questions/Should Any Persistent Learning Live in Model Weights Rather Than Explicit Memory?]]"
---

# Literature Synthesis - Continual Learning and Parametric Adaptation

## Research question

How do neural mechanisms for adapting language models after pretraining—depth recurrence, test-time training (fast weights), continual parameter-efficient fine-tuning, and parametric wake/sleep consolidation—compare with explicit external memory for building a persistent, reason-responsive agent?

## Summary

Compiled and verified against primary texts on 2026-12-08 (decomposed from an unsorted overview note). The literature separates four mechanisms that secondary discussions frequently conflate:

1. **Latent depth recurrence** ([[Recurrent Depth (Huginn) - Geiping et al. 2025]]) reuses frozen layers to spend more test-time FLOPs per token. It improves multi-step reasoning and in-context manipulation without adding parameters, but leaves factual capacity unchanged and retains **nothing** across sessions.
2. **Sequence-scoped test-time training / fast weights** ([[Titans - Behrouz et al. 2024]], [[Nested Learning and Hope - Behrouz et al. 2025]], [[TTT-E2E - Tandon et al. 2025]], [[In-Place Test-Time Training - Feng et al. 2026]]) updates designated MLP or memory weights while reading a sequence, giving $O(1)$ per-token decode latency over `128K–2M+` tokens. However, primary-source verification reveals two hard boundaries: fast-weight compression is **lossy on exact arbitrary details** (`TTT-E2E` drops to `0.03–0.06` vs full attention's `0.64–0.99` on `128K` Needle-in-a-Haystack), and drop-in fast weights (`In-Place TTT`) are explicitly **reset at document boundaries** to avoid cross-episode interference.
3. **Continual parameter-efficient adaptation and self-editing** ([[Self-Adapting Language Models (SEAL) - Zweiger et al. 2025]], [[Program Memory LoRA (ProCL) - Le and Venkatesh 2026]]) writes persistent weight updates into LoRA adapters. `SEAL` proves that fine-tuning on raw passages barely moves closed-book QA (`33.5%` vs `32.7%`), whereas RL-trained synthetic implications add `+13.5` points (`47.0%`); `ProCL` shows attention-routed LoRA slots cut sequential forgetting relative to naive sequential LoRA (`69.1%` vs `61.2%`). Yet both still suffer measurable multi-step forgetting (`~5–10` points over three tasks in `ProCL`; steady decay in `SEAL` Fig. 6) and fold updates into opaque weights with no single-claim provenance or targeted retraction.
4. **Parametric wake/sleep consolidation** ([[Language Models Need Sleep - Behrouz et al. 2026]]) transfers short-term context into newly unlocked sparse-MoE low-rank experts via upward distillation (*Self-Knowledge Seeding*) and synthetic *Dreaming*, preventing sequential forgetting on unseen-language translation where standard SFT collapses—at the cost of custom `CMS`/MoE architectures, monotonically growing active expert slots, and lossy pruning of the original episodic trace.

For Elio, parametric adaptation and explicit memory are **not interchangeable**: fast weights and LoRAs compress statistical patterns and skills into checkpoint-coupled parameters, whereas exact facts, source citations, competing claims and revocable premises require explicit non-parametric storage.

## Source claims and evidence

### 1. Recurrent depth vs test-time weight updates

- **Depth looping adds reasoning compute, not memory** (*research finding*): [[Recurrent Depth (Huginn) - Geiping et al. 2025]] (`3.5B`, `800B` tokens) unrolls a shared 4-layer core up to $r = 32\text{--}64$ times with frozen weights, raising `GSM8K CoT` and `ARC-C` substantially over a matched fixed-depth baseline while barely moving closed-book factual recall (`SciQ`, closed-book `OBQA`, §5.3 Tables 4–5). Subsequent looped LMs (`Ouro` `1.4B`/`2.6B` on `7.7T` tokens, Zhu et al., 2025, arXiv:2510.25741; `Inkling 2 Mini`, Thinking Machines Lab, Nov 2026, secondary technical reports) report the same division: looping improves *knowledge manipulation*, not *knowledge storage*.
- **Unverified composite proposal (`TTCL`):** A hybrid labelled *Test-Time Compiled Loops* (learning a few-shot task adapter at test time and running it inside a depth-recurrent loop) appeared in the unsorted overview note with an explicit verification warning; as of 2026-12-08, no primary paper or verified implementation under that name was located (`unverified`, though fixed-training layer-shared LoRA in recursive Transformers exists in Bae et al., 2024, arXiv:2410.20672).

### 2. Test-time training (fast weights) as sequence compression

- **Surprise-gated and multi-timescale associative MLPs** (*research finding*): [[Titans - Behrouz et al. 2024]] ($\le 760\text{M}$) updates a deep MLP on inner-loop key–value $L_2$ loss with gradient momentum ("past surprise") and adaptive weight decay ("forgetting gate"), outperforming `Mamba2`, `Gated DeltaNet`, and `TTT` up to `16K` RULER `S-NIAH` and `>2M` `BABILong`. (Terminology note: Titans' "persistent memory", §3.3, refers to *frozen* task-prefix tokens learned in pretraining, not cross-session state.) [[Nested Learning and Hope - Behrouz et al. 2025]] extends this to self-modifying target projections and multi-frequency `Continuum Memory System` (`CMS`) MLP chains (`Llama-3-3B`/`8B` continual pretraining and scratch runs), recovering sequential in-context translation where standard `ICL` forgets.
- **End-to-end next-token objectives improve perplexity scaling and drop-in compatibility** (*research finding*): [[TTT-E2E - Tandon et al. 2025]] (`3B`, `164B` tokens) replaces layer-wise key–value reconstruction with end-of-network next-token cross-entropy on the last $1/4$ of MLP blocks (paired with `8K` sliding-window attention and outer meta-learning), matching full-attention perplexity scaling on `Books` to `128K` at $2.7\times$ faster H100 prefill. [[In-Place Test-Time Training - Feng et al. 2026]] (`4B–14B`) repurposes $\mathbf{W}_{\text{down}}$ of standard gated MLPs with a chunk-parallel `Conv1D` future-token objective (proven in Theorem 1 to raise true continuation logits unlike current-token reconstruction), improving `RULER` at `64K–256K` after `~35B` continual-pretraining tokens on `Qwen3-4B-Base`, `LLaMA-3.1-8B`, and `Qwen3-14B-Base`.
- **Hard recall and boundary limits** (*research finding / counter-evidence*):
  - On `128K` RULER `S-NIAH` (`passkey`, `number`, `UUID`), `TTT-E2E` collapses to **`0.06 / 0.05 / 0.03`** against full attention's **`0.99 / 0.86 / 0.64`** ([[TTT-E2E - Tandon et al. 2025]], §3.5 Table 2). Similarly, scratch `Hope` without global softmax attention drops from `60.8%` (`Hope-Attention`) to `14.8%` on `16K` multi-key `MK-NIAH-1` ([[Nested Learning and Hope - Behrouz et al. 2025]], §9.2 Table 1), and `In-Place TTT + SWA` drops from `19.99%` (with full attention) to `7.57%` on `RULER-16K` ([[In-Place Test-Time Training - Feng et al. 2026]], Table 3).
  - `In-Place TTT` lacks a decay gate and **resets $\mathbf{W}_{\text{down}}$ to $\mathbf{W}_{\text{down}}^{(0)}$ at every document boundary** (§3.4, Alg. 1 line 15).

### 3. Persistent weight updates: synthetic self-edits, routed LoRA, and parametric sleep

| Mechanism | Primary source | Persistent across restarts? | How interference / forgetting is handled | Key verified limitation |
|---|---|---|---|---|
| External memory (`Mem0`, `Zep`, `Letta`) | [[02 - Research/Memory and Context/Literature Synthesis - Context Selection and Memory Revision]] | Yes (explicit store) | Non-parametric storage; `Zep` retains invalidated edges | Frozen model capabilities; naive overwrite/summary launders sycophancy |
| Self-edit SFT (`SEAL`) | [[Self-Adapting Language Models (SEAL) - Zweiger et al. 2025]] | Yes (LoRA / weights) | None in base loop ($\text{ReST}^{\text{EM}}$ optimises single-step gain) | Progressive forgetting across sequential edits (§5 Fig. 6); outer RL needs paired ground-truth $\tau$ |
| Program-memory LoRA (`ProCL`) | [[Program Memory LoRA (ProCL) - Le and Venkatesh 2026]] | Yes (single static LoRA) | Input-routed LoRA sub-slots + frozen $W_{\text{orig}}$ anchor + EMA consolidation | Still drops `~5–10` pts on prior QA tasks; routing collapses on similar tasks; single merged matrix at inference |
| Parametric `Sleep` (`SKS` + `Dreaming`) | [[Language Models Need Sleep - Behrouz et al. 2026]] | Yes (expanded `CMS`/MoE weights) | Unlocks new low-rank MoE experts per sleep cycle + GKD/RL distillation + random-expert `SEAL` dreams | Requires custom `CMS`/MoE backbone; prunes fast traces; `Dreaming` still relies on task evaluator $\tau$ |

## Method and context

All eight core papers were verified against full HTML primary texts on 2026-12-08 (plus official Google Research blog posts and ACL Anthology metadata). Model scales range from `170M–760M` (`Titans`), `1B–8B` (`SEAL`, `ProCL`, `Hope`, `Language Models Need Sleep`), and `3B–3.5B` (`TTT-E2E`, `Huginn`) up to `14B` (`In-Place TTT`). None of the eight papers tests adversarial or sycophantic user dialogue, source-attributed contradictions (`fixed_fact` vs `mutable_state`), or cross-model migration of learned state.

## Limitations

- **Benchmark gap with persistent agency:** Continual-learning benchmarks here evaluate perplexity (`Books`, `Pile`), synthetic needle retrieval (`RULER`, `BABILong`), static passage memorisation (`SQuAD`), or sequential dataset curricula (`BoolQ -> SQuAD -> AdversarialQA`, `CLINC`, unseen-language translation). None evaluates multi-week interaction where some inputs are mistaken, socially pressured, or later retracted.
- **Terminology collisions across subfields:** "Sleep" means non-parametric memory-block rewriting in [[02 - Research/Memory and Context/Sleep-time Compute - Lin et al. 2025]] and MoE parameter expansion + distillation in [[Language Models Need Sleep - Behrouz et al. 2026]]; "persistent memory" means frozen pretraining prefix tokens in [[Titans - Behrouz et al. 2024]].

## Interpretation

*Interpretation (mine).* Reading the primary papers together overturns a tempting narrative in which continual weight updates eventually replace external agent memory:

1. **Compression and provenance are in direct mathematical tension.** Fast weights (`TTT-E2E`, `Titans`, `Hope`) and parametric distillation (`Sleep`, `ProCL`) work by compressing token streams into dense matrices. That compression preserves predictable structure and generalisable skills while throwing away unpredictable specifics (`TTT-E2E` Table 2) and erasing *who said what, when, and on what evidence*.
2. **Naive raw-log LoRA fine-tuning is doubly flawed.** First, [[Self-Adapting Language Models (SEAL) - Zweiger et al. 2025]] shows SFT on raw text barely teaches factual content (`+0.8` pts) without structured implication generation, while [[Program Memory LoRA (ProCL) - Le and Venkatesh 2026]] and [[Language Models Need Sleep - Behrouz et al. 2026]] show naive sequential SFT/LoRA forgets prior capabilities rapidly (`Seq-LoRA` `52.5%` on `Qwen3-4B`; SFT collapse on continual translation). Second, in an interactive agent, fine-tuning adapters on unverified user corrections or `SEAL`-style deductive implications would convert reversible context-level sycophancy ([[02 - Research/Cognitive Autonomy/Memory-Induced Sycophancy (MIST) - Bensal et al. 2026]]) into **irreversible parametric sycophancy**.
3. **Where parametric learning genuinely shines is *skill and manipulation*, not *record-keeping*.** Depth recurrence (`Huginn`) sharpens latent reasoning at inference; `SEAL` implications and `Sleep` dreaming (`+13.2` points over sleep without dreaming on `SQuAD`, Table 3) internalise structured domain regularities; `ProCL` and MoE expansion localise plastic capacity. If Elio ever uses weight updates, they should be **downstream compilations of verified explicit knowledge**, never the primary ledger.

## Implications for Elio

- **Reinforces** [[01 - Vision & Philosophy/Core Principles|Core Principles 6, 10 and 12]], [[04 - Architecture/Model Abstraction]], and [[06 - Knowledge & Memory/Memory Consolidation and Revision]]: Elio's authoritative memory must remain explicit, provenance-tagged and model-independent; checkpoint-bound weights (`LoRA`, fast weights, `CMS` blocks) cannot own identity or factual history without breaking model portability and auditability.
- **Refines** [[08 - Ideas & Questions/What Does Continuous Runtime Mean?]]: distinguishes non-parametric post-session consolidation (updating explicit ledgers and indexes) from parametric "sleep" (compiling adapters or distilling skills on local open-weight models).
- **Opens** [[08 - Ideas & Questions/Should Any Persistent Learning Live in Model Weights Rather Than Explicit Memory?]]: captures the specific, testable question of whether disposable LoRA adapters compiled *strictly from verified explicit records* add generalisation value on local models beyond retrieval and context selection (relevant to [[Research Priorities|Priority 2 and Priority 5]], without displacing the active Priority 1–2 experiments in [[Current State]]).

## Open questions

- For procedural or domain skills that awkward prompt retrieval handles poorly, can a local LoRA adapter be treated as a **disposable, regenerable cache** compiled periodically from verified explicit records—so that retracting a premise or upgrading the base model simply triggers recompilation from the explicit store?
- In `SEAL`- or `Sleep`-style synthetic rehearsal, what external verification signal replaces benchmark ground truth $\tau$ in open-ended agent operation without rewarding self-consistent hallucination?
- Could sequence-scoped fast weights (`In-Place TTT`) compress long *working* tool traces within a single task while leaving cross-session persistence entirely to explicit provenance ledgers?

## Related

- [[Recurrent Depth (Huginn) - Geiping et al. 2025]]
- [[Titans - Behrouz et al. 2024]]
- [[Nested Learning and Hope - Behrouz et al. 2025]]
- [[TTT-E2E - Tandon et al. 2025]]
- [[In-Place Test-Time Training - Feng et al. 2026]]
- [[Self-Adapting Language Models (SEAL) - Zweiger et al. 2025]]
- [[Program Memory LoRA (ProCL) - Le and Venkatesh 2026]]
- [[Language Models Need Sleep - Behrouz et al. 2026]]
- [[06 - Knowledge & Memory/Memory Consolidation and Revision]]
- [[08 - Ideas & Questions/Should Any Persistent Learning Live in Model Weights Rather Than Explicit Memory?]]
