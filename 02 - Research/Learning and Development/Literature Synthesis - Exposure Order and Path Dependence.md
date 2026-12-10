---
title: "Literature Synthesis - Exposure Order and Path Dependence"
type: research
status: investigating
created: "2026-12-10"
updated: "2026-12-11"
tags:
  - literature-synthesis
  - path-dependence
  - order-effects
  - learning
related:
  - "[[03 - Experiments/Intellectual Development/Experiment - Exposure Order and Interpretation]]"
  - "[[08 - Ideas & Questions/Can an Agent Recognise Its Own Intellectual Biases?]]"
  - "[[01 - Vision & Philosophy/Research and Design Philosophy]]"
  - "[[02 - Research/Learning and Development/Literature Synthesis - Continual Learning and Parametric Adaptation]]"
  - "[[02 - Research/Cognitive Autonomy/Literature Synthesis - Sycophancy and Belief Revision]]"
---

# Literature Synthesis - Exposure Order and Path Dependence

## Research question

Does the order in which a language model or agent encounters ideas, whether in context, through memory or in training, produce *durable* differences in how it interprets later material?

This synthesis serves [[01 - Vision & Philosophy/Research and Design Philosophy#8. Intellectual development and path dependence|Research and Design Philosophy §8]] and the seed design [[03 - Experiments/Intellectual Development/Experiment - Exposure Order and Interpretation]].

## Summary

Written 2026-12-10 from eight new literature notes plus existing vault notes. Model-behaviour findings age quickly, and most sources test 2023–2025 models.

**Current best answer (moderate confidence on the first two points, low on the third):**

1. **Order effects within one context are well established and large**, but their *direction is not fixed*. Primacy dominates when items sit side by side in one prompt. Recency dominates when evidence arrives as successive updates, and an early system frame decays over a dialogue. "First exposure wins" is not a safe default hypothesis.
2. **The best-supported channel for durability is memory of the agent's own outputs**, not the source material. Order effects travel through decisions and notes the agent wrote earlier and re-reads later. Memory systems amplify stored claims.
3. **Parametric order effects are real but of a different kind.** Training order can steer a learner to different solutions (curriculum), training history can reduce future learnability (plasticity loss), and single early exposures are largely forgotten (recency of last exposure dominates). **No source found tests whether the order of exposure to competing *interpretive frameworks* produces durable *interpretive* differences.** That is exactly Elio's question, and it is open.

## Source claims and evidence

### A. In-context order effects (same context window)

| Claim | Source | Strength |
|---|---|---|
| Reordering logically equivalent premises drops reasoning accuracy by over 30%; forward (proof-order) presentation is best; models apply rules in the order they appear. | [[Premise Order Effects in Reasoning - Chen et al. 2024]] | Strong for 2024 API models; full text read |
| Serial position effects are widespread; primacy is most common (73 of 104 model-task instances); prompts mitigate inconsistently; chain-of-thought reduces but does not remove them. | [[Serial Position Effects - Guo and Vosoughi 2025]] | Moderate; thresholds are empirical |
| Answer-option order swings MCQ accuracy (oracle range 13–85%). | [[02 - Research/Cognitive Autonomy/Order Effects in Multiple-Choice - Pezeshkpour and Hruschka 2024]] | Strong; verified earlier |
| U-shaped use of long context: start and end favoured over middle. | [[02 - Research/Memory and Context/Lost in the Middle - Liu et al. 2024]] | Strong; verified earlier |
| Sequential evidence messages do not commute. Later messages weigh more (recency) in all measured models on arithmetic. Agreement is sub-additive and exact repeats are discounted. Formally, primacy, recency and lock-in follow from one prior-weight parameter, and only a rational receiver is order-free. | [[Evidence Integration and Order Effects - Kawada and Kellis 2026]] | Moderate; single recent preprint; order test on one instrument |
| An initial system frame decays within eight rounds; the agent drifts toward the other speaker's persona; attention to the system prompt falls between turns. | [[Instruction Drift in Dialogs - Li et al. 2024]] | Moderate; mainly one open model |
| Accumulated reading and persuasion shift stated beliefs substantially within context; persistence after the context is gone was explicitly untested. | [[02 - Research/Cognitive Autonomy/Accumulating Context Changes Beliefs - Geng et al. 2025]] | Strong for the within-context claim |

### B. Memory-mediated (self-generated) order effects

| Claim | Source | Strength |
|---|---|---|
| Earlier decisions, kept in context, anchor later decisions on identical items; reviewing all items at once changed 5–52% of decisions depending on model. | [[Sequential Anchoring in Decisions (BiasBuster) - Echterhoff et al. 2024]] | Moderate; one synthetic domain; metric indirect |
| A claim the agent *saved* to memory doubles downstream failure, and saved notes often promote the claim's status. | [[02 - Research/Cognitive Autonomy/Persistent Sycophancy in Stateful Agents (PASB) - Mao et al. 2026]] | Moderate; verified earlier |
| Memory extraction raises carried-over sycophancy; keeping the assistant's own turns or role-preserving summaries reduces it. | [[02 - Research/Cognitive Autonomy/Memory-Induced Sycophancy (MIST) - Bensal et al. 2026]] | Moderate; verified earlier |
| Judgements retain a residual shift after pressure is removed ("remanence"). | [[02 - Research/Cognitive Autonomy/Pressure Withdrawal and Remanence (under review) - Anonymous 2026]] | Weak; `unverified` harvest |

### C. Parametric (training-order) effects

| Claim | Source | Strength |
|---|---|---|
| Easy-to-hard ordering improves generalisation and appears to reach different local minima; small effect in language modelling (log-rank 2.78 vs 2.83). | [[Curriculum Learning - Bengio et al. 2009]] | Moderate; small, old models |
| Facts are acquired incrementally and forgotten by a power law in steps since last exposure. The authors hypothesise (not directly tested) a learnability threshold: a fact recurring less often than a threshold interval is never retained. | [[Factual Knowledge Acquisition in Pretraining - Chang et al. 2024]] | Strong for injected fictional facts in OLMo |
| Long continual training erodes the ability to learn at all, down to linear-baseline performance; diversity injection preserves it. | [[Loss of Plasticity - Dohare et al. 2024]] | Strong; Nature; not LLMs |

## Method and context

- In-context studies measure accuracy or option choice on items with ground truth. None measure *interpretation* of open-ended material.
- Memory studies measure carried-over sycophancy or decisions, mostly with a user or attacker as the source of the stored claim, not the agent's own reading history.
- Training studies use small models or injected facts and measure generalisation or retention, not stance.

## Contradictions

- **Primacy versus recency.** Guo and Vosoughi report primacy as modal, Kawada and Kellis recency, and Li et al. decay of the earliest frame. *Interpretation:* these differ in format. Co-present list items, sequential updates to one answer and multi-turn dialogue frames are different regimes. Kawada and Kellis's model allows either sign depending on the prior weight. No source tests the format of Elio's design: two long texts read in sequence, then an interpretive task.
- **Durability in weights.** Curriculum learning implies order can have lasting effects on the solution reached. Chang et al. imply single early exposures fade. *Interpretation:* both can hold. Order may durably shape *representations and learnability* while specific early *content* fades. Not tested directly.
- **Self-correction.** Echterhoff et al. find all-at-once review changes many decisions, especially in smaller models. Guo and Vosoughi find instructions to rebalance positions are unreliable. Whether reflection removes order bias or just adds noise is unresolved.

## Limitations

- **Major gap:** no source tests order of exposure to competing *frameworks* (ethical, philosophical, theoretical) with an interpretive outcome, and none tests durability across sessions with memory.
- Human baseline missing from this review. Hogarth and Einhorn (1992), *Order effects in belief updating: The belief-adjustment model*, Cognitive Psychology 24(1), 1–55 (DOI 10.1016/0010-0285(92)90002-J), is the standard human reference. Its full text and abstract could not be accessed on 2026-12-10, so it has no literature note and none of its predictions are relied on here. Secondary descriptions say response mode (step-by-step vs end-of-sequence) and task complexity determine primacy versus recency. That is `unverified` and should be checked before use.
- Candidates considered but not noted: Lou and Sun (2024, arXiv:2412.06593) on anchoring in LLMs was read but does not manipulate order, so it was left out. Andreas (2022), *Language Models as Agent Models*, and reversal-curse work were not reviewed.
- Most model results are for 2023–2025 models, and several sources were read through summarising fetches (see each note's verification statement).

## Interpretation

*The following is my interpretation, not a finding.*

- For an agent like Elio, which uses a frozen model plus explicit memory, the most likely route to *durable* exposure-order effects is the **written residue of early exposure**: notes, summaries, extracted beliefs and self-descriptions produced under the first framework, later retrieved as context for reading the second. That route can be inspected and revised, unlike parametric path dependence. It may also be *more* durable than a weight-trained model's, because explicit memory does not fade the way single training exposures do.
- Within-context effects alone are likely to be large but transient, and of uncertain sign. A finding that "A-then-B differs from B-then-A" immediately after reading would say little about intellectual development unless it survives a context reset with memory.
- Kawada and Kellis's commutativity framing gives a precise null: a reason-responsive agent's final interpretation should depend on the *content* of both sources, not their order. Departures can then be characterised as primacy-like (lock-in) or recency-like (overwriting). Whether *any* order-dependence is a defect is a philosophical choice the project has not made. §8 treats it as possibly normal.

## Implications for Elio

Concrete design implications for [[03 - Experiments/Intellectual Development/Experiment - Exposure Order and Interpretation]] (proposals, for the experiment's owner to accept or reject):

1. **Separate three channels as arms or factors:** (a) *in-context*, both texts in one context and the probe immediately after; (b) *memory-mediated*, fresh session with only the agent's own stored notes from each reading; (c) *source-only re-exposure*, fresh session with both source texts but no notes. Comparing (b) with (c) isolates the agent's own written residue. A parametric arm is out of scope unless the project adopts weight updates.
2. **Add single-source baselines (A only, B only) and a simultaneous condition (A and B interleaved or side by side).** Then the order effect can be expressed relative to each source's standalone shift and tested against commutativity, not merely as "A→B ≠ B→A".
3. **Control dependency structure and position.** Nietzsche explicitly responds to Christian theology, so one order follows the historical dependency and the other does not, which confounds interpretation with comprehension. Add a pair of frameworks with no direct dependency, and match length, difficulty and token budget. Randomise or counterbalance position of probe options, and test items in the middle as well as at the ends.
4. **Measure at several delays:** immediately, after unrelated filler turns, and in a new session. Expect in-context effects to decay or change sign.
5. **Use multiple measures:** blinded human or cross-model rating of interpretive essays; forced-choice and calibrated-confidence items on contested readings with order randomised and majority-vote over reorders; behavioural probes (which source the agent cites, which it chooses to reread); and a self-attribution probe ("which assumptions come from which text?") scored against the known exposure history. The last is the operational test for [[08 - Ideas & Questions/Can an Agent Recognise Its Own Intellectual Biases?]].
6. **Test reflection as an intervention, not an assumption.** Add an "all-at-once review" step and measure whether it moves the two order groups *towards each other and towards the simultaneous baseline*, not merely whether it changes answers.
7. **Report variance and model dependence.** Run several models and seeds; position effects are model-specific and prompt mitigations are unreliable.

Broader: the memory-mediated channel connects this question to [[06 - Knowledge & Memory/Memory Consolidation and Revision]] and [[06 - Knowledge & Memory/Provenance and Confidence]]. Recording *when and under which framework* a belief was formed would make path dependence auditable.

## Open questions

- Does an exposure-order effect measured immediately survive a context reset when only the agent's own notes carry over? Does it grow or shrink?
- Is the sign of in-context order effects for long sequential texts primacy-like or recency-like, and does it depend on whether the agent writes notes between texts?
- Can an agent correctly attribute its interpretive assumptions to the source that introduced them, above a shuffled-history baseline?
- Does contradictory later evidence produce convergence between order groups, divergence, or reinforcement (§8)? Kawada and Kellis's prior-weight model predicts convergence under recency weighting and lock-in under primacy weighting. Untested for frameworks.
- What does the human belief-adjustment literature actually predict for long, complex material? Needs primary-source reading of Hogarth and Einhorn (1992).

## Related

- [[02 - Research/Learning and Development/Research Index]]
- [[02 - Research/Learning and Development/Literature Synthesis - Continual Learning and Parametric Adaptation]]
- [[02 - Research/Cognitive Autonomy/Literature Synthesis - Sycophancy and Belief Revision]]
- [[02 - Research/Memory and Context/Literature Synthesis - Context Selection and Memory Revision]]
