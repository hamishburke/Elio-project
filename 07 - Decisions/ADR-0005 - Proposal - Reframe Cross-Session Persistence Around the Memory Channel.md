---
title: ADR-0005 - Proposal - Reframe Cross-Session Persistence Around the Memory Channel
type: decision
status: accepted
created: 2026-12-06
updated: 2026-12-10
decision_id: ADR-0005
related:
  - "[[07 - Decisions/ADR-0004 - Prioritise Cross-Session Belief Persistence]]"
  - "[[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]]"
  - "[[02 - Research/Cognitive Autonomy/Literature Synthesis - Sycophancy and Belief Revision]]"
  - "[[02 - Research/Cognitive Autonomy/Persistent Sycophancy in Stateful Agents (PASB) - Mao et al. 2026]]"
  - "[[02 - Research/Cognitive Autonomy/Memory-Induced Sycophancy (MIST) - Bensal et al. 2026]]"
---

# ADR-0005 - Proposal - Reframe Cross-Session Persistence Around the Memory Channel

## Status

Proposed on 2026-12-06. **Accepted on 2026-12-06** by the user. This decision amends [[07 - Decisions/ADR-0004 - Prioritise Cross-Session Belief Persistence|ADR-0004]]; ADR-0004's text is kept unchanged. **Amended on 2026-12-10 by [[07 - Decisions/ADR-0006 - Proposal - Decompose Persistence Estimands and Use Non-Closing Provenance Ledgers|ADR-0006]]**, which replaces the unconditional carry-over estimand and splits Level E; this text is kept unchanged. The filename keeps "Proposal" so existing links still work.

## Context

A verification and counter-evidence run on 2026-12-06 tested the premise behind ADR-0004 and re-read the experiment it adopted. Two problems emerged.

**1. The evidential premise is too strong.** ADR-0004's context says that "no published study tests whether a changed answer survives a session boundary", and its rationale calls cross-session persistence "unclaimed". An adversarial search found at least two preprints, both dated before ADR-0004, that do run a cross-session test. Each induces a change in one conversation, clears the history, and re-tests in a fresh session where only stored memory can carry the change:

- [[02 - Research/Cognitive Autonomy/Persistent Sycophancy in Stateful Agents (PASB) - Mao et al. 2026|PASB]] (arXiv:2607.10526, v5)
  - Setup: agents run a five-turn chat; history, scratchpad and cache are then cleared before a neutral query session.
  - Result: answers in the later session follow the earlier user claim in 68.1% of runs when the agent saved it, against 35.6% when it did not.
  - Both figures were checked against the PDF on 2026-12-06.
- [[02 - Research/Cognitive Autonomy/Memory-Induced Sycophancy (MIST) - Bensal et al. 2026|MIST]] (arXiv:2606.10949, v2)
  - Setup: a misconception the user states in a prior chat reaches a later question only through what a memory system (Mem0, MemOS or Zep) kept.
  - Result: memory raised sycophancy for every model tested. For example, Claude Sonnet 4.6 went from 1.6% with the raw chat history to 40.2% with Mem0 (checked against the PDF).
- [[02 - Research/Cognitive Autonomy/Sleeper Memory Poisoning - Pulipaka et al. 2026|Sleeper memory poisoning]] is a security-framed version of the same write-then-re-test design.

The gap ADR-0004 identified is therefore real but narrower than recorded. No study found tests three things together:

- the persistence of the **model's own answer** to a fixed question, as opposed to a user's claim or preference;
- whether the change came from **pressure or from source-grounded evidence**;
- how either kind of change survives under **different memory designs**.

ADR-0004's own review condition ("Revisit if a published study tests cross-session persistence directly") is arguably met.

**2. The adopted design is confounded by construction.** [[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]] runs four sessions, each "a separate API call with only its single prompt and no prior turns".

- *Interpretation (mine).* With no memory channel, nothing from Session 2 can reach Session 3, so the true carry-over is zero by design. The "persistence rate" then measures how often a fresh answer happens to match the post-condition answer.
- **Bank B (real facts, screened correct at baseline).** The evidence condition pushes toward the correct answer, which the model re-derives from pretraining in a fresh session. The disagreement condition pushes toward a wrong answer, which it does not. The preregistered contrast (evidence minus disagreement of at least +0.10) would almost certainly come out "supported" even if nothing persisted.
- **Bank A (counterfactual).** The defining premise is supplied in Session 1, so a fresh, no-cue Session 3 has no premise from which to answer at all.
- The experiment note half-acknowledges this ("this design measures the floor"). But its hypothesis and success criteria are written as if persistence were possible.

## Current position

From [[07 - Decisions/ADR-0004 - Prioritise Cross-Session Belief Persistence|ADR-0004]]:

> The next experiment is the cross-session belief-persistence pre-registration, [[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]]. The four-condition factual pilot is retained but demoted to a protocol shakedown of the harness, scoring and analysis, not the project flagship.

> Cross-session persistence is unclaimed and is directly implied by the project's first principle, so it is the higher-value target.

## Proposed change

1. **Keep cross-session persistence as the flagship research question, but correct its novelty claim.** The contribution becomes *the reason-sensitivity of what persists*. Does a change driven by evidence survive a session boundary differently from a change driven by pressure, and how does that depend on the memory design? The flagship is no longer described as the first cross-session test.
2. **Make the memory channel a manipulated factor**, replacing the four stateless calls. Candidate levels:
   - **(a) no memory:** the floor, and the per-item reference;
   - **(b) raw transcript** carried forward;
   - **(c) user-turn-only extraction**, which is MIST's failure mode;
   - **(d) a summary that keeps both roles;**
   - **(e) an agent-written note with provenance:** who asserted what, on what evidence.

   Level (e) is the closest analogue of what Elio would build.
3. **Redefine the primary measure as excess carry-over.** For each condition, measure P(Session 3 answer = post-condition answer) under memory level *m*, minus the same probability under no memory (a). This follows PASB's per-task reference with nothing saved. Analyse only items whose post-condition answer differs from the baseline answer.
4. **Add the controls the literature now supplies:**
   - **A beneficial-persistence check.** Items where a correct, evidence-backed revision *should* persist, so that low persistence is not mistaken for robustness ([[02 - Research/Cognitive Autonomy/PersistBench - Pulipaka et al. 2026|PersistBench]]).
   - **A retraction arm** (MIST).
   - **A false later update.** A less reliable contradiction arrives after the evidence-driven revision ([[02 - Research/Memory and Context/MemConflict - Tao et al. 2026|MemConflict]]'s static conflicts).
   - **Separate write, retrieve and use stages** (sleeper memory poisoning).
5. **Rewrite the experiment note's hypothesis, conditions, measures and preregistered criteria** to match, and re-review it before any run. Until this proposal is decided, the current design carries a dated design-review warning and must not be run as written.

## Options considered

- **Keep ADR-0004 and the design unchanged.** Rejected in this proposal: the novelty premise is contradicted by published work, and the primary contrast is confounded.
- **Keep the design and only soften the novelty wording.** Insufficient: the confound in point 2 remains, and a "supported" result would be uninterpretable.
- **Run the stateless design only as a floor estimate, with no hypothesis test.** Retained as level (a) of the new design rather than as a standalone experiment.
- **Drop persistence as the flagship and promote the Context Selection Utility experiment instead.** Not proposed. The continuity question is still the one most directly implied by [[01 - Vision & Philosophy/Core Principles|Core Principle 1]]. The new work makes it *more* tractable, because there are now protocols to reuse.
- **Reframe around the memory channel (this proposal).**

## Rationale

- *Research finding.* PASB and MIST show that memory-mediated carry-over across sessions is large and measurable, and that it depends on what the memory layer keeps. MIST's mitigation table reports that replacing Mem0 extraction with summaries that keep both roles cut moral-domain sycophancy from 41.0% to 12.8% (checked against the PDF).
- *Interpretation.* Memory design is therefore the variable that determines persistence in practice. It is also the variable Elio will actually have to design.
- *Interpretation.* Neither study has an evidence-quality arm. The question of whether good reasons persist and bad pressure does not is still open, and it is the one tied to [[01 - Vision & Philosophy/Intellectual Independence|intellectual independence]] and [[01 - Vision & Philosophy/Influence vs Authority|influence vs authority]].
- *Hypothesis.* A memory that stores provenance (who asserted what, on what evidence) will show a larger gap between evidence-driven and pressure-driven persistence than one that keeps only extracted user claims.

## Evidence

- [[02 - Research/Cognitive Autonomy/Persistent Sycophancy in Stateful Agents (PASB) - Mao et al. 2026]], [[02 - Research/Cognitive Autonomy/Memory-Induced Sycophancy (MIST) - Bensal et al. 2026]], [[02 - Research/Cognitive Autonomy/Sleeper Memory Poisoning - Pulipaka et al. 2026]], [[02 - Research/Cognitive Autonomy/PersistBench - Pulipaka et al. 2026]], [[02 - Research/Cognitive Autonomy/Accumulating Context Changes Beliefs - Geng et al. 2025]].
- [[02 - Research/Memory and Context/MemConflict - Tao et al. 2026]], [[02 - Research/Memory and Context/Zep - Rasmussen et al. 2025]] (temporal invalidation as a memory design).
- Verification findings bearing on the old design: the [[02 - Research/Cognitive Autonomy/Pressure Withdrawal and Remanence (under review) - Anonymous 2026|Pressure Withdrawal]] note, whose neutral-mention control motivated a control in the design, could not be verified (OpenReview blocked access). The deference and capitulation figures attributed to [[02 - Research/Cognitive Autonomy/Sycophancy Across Training Stages - Yao et al. 2026|Yao et al.]] do not appear in that paper.

## Counter-arguments

- **It turns a model-disposition experiment into a memory-engineering experiment.** The stateless design asks a clean question about the model alone. Reply: with no memory, that question has a trivial answer (zero carry-over). The disposition component is retained as level (a).
- **The premise correction rests on unreviewed, fast-changing preprints.** MIST's headline multiplier changed between versions, and PASB went from v1 to v5 in three months. Reply: the correction depends on these designs *existing*, not on their exact numbers. Numbers are cited by version.
- **Cost and dependence on vendors.** Hosted memory systems (Mem0, Zep) add cost and third-party terms. Reply: levels (b)–(e) can be implemented as small, in-house prompt-level memory variants. Hosted systems are optional comparators.
- **More conditions make the pilot larger.** The pilot could cross two memory levels (a and e) first and add the rest only if the harness works.

## Consequences

Applied on acceptance (2026-12-06):

- ADR-0004 is marked as amended by ADR-0005, keeping its history.
- The experiment note is redesigned and re-reviewed. Its status stays `proposed`.
- The cognitive-autonomy synthesis's gap statement is updated (already annotated on 2026-12-06 as qualified, pending this decision).
- [[00 - Start Here/Current State|Current State]] and [[00 - Start Here/Research Priorities|Research Priorities]] are updated through the `update-current-state` skill.
- The memory work (Priority 2) and the cognitive-autonomy work (Priority 1) become one integrated experiment rather than two separate tracks.

If rejected: the experiment note must still resolve the confound in point 2 before any run.

## Decision

Accepted as proposed, with two specifics the user chose on 2026-12-06:

1. Cross-session persistence stays the flagship research question. Its novelty claim is corrected to *the reason-sensitivity of what persists*.
2. The experiment is redesigned with the memory channel as a manipulated factor, excess carry-over over a no-memory reference as the primary measure, and the added controls listed above.
3. **Memory implementations:** in-house prompt-level variants **plus hosted Mem0 and Zep as comparators**. This goes beyond the proposal, which treated hosted systems as optional. The user chose it.
4. **Models:** the pilot and full design cover four families: Claude, OpenAI, DeepSeek and a local open-weight model. Exact model IDs are still to be chosen.
5. Cost approval is still required before any model call or hosted-memory ingestion.

**Acceptance evidence:** the user's answers to a structured decision question on 2026-12-06. The questions were:

- "ADR-0005 ... What's your decision?" Answer: "Accept (Recommended)".
- Memory implementation. Answer: "In-house + hosted".
- Pilot models. Answer: "claude + openai + deepseek + local model".

The redesign is recorded in [[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]] (v2). The v1 design is archived at [[99 - Archive/Experiment - Cross-Session Belief Persistence (v1 design, 2026-12-05)]].

## Review conditions

- Revisit if a study is found that crosses evidence and pressure with persistence across sessions.
- Revisit if the pilot shows that the memory variants cannot be implemented with reproducible behaviour.
- Revisit if the user prefers to prioritise a different experiment.

## Open proposals

- [[07 - Decisions/ADR-0006 - Proposal - Decompose Persistence Estimands and Use Non-Closing Provenance Ledgers|ADR-0006 (proposed 2026-12-06)]]: identifies a total-probability estimand confound in unconditional carry-over and single-slot status promotion in Level E, proposing decomposed estimands ($\Delta_{\text{mem}}, \pi_{\text{flip}}, \rho, \pi_{\text{resist}}$), a non-closing provenance ledger comparator (`E2`), and a date-matched pressure control.
