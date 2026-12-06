---
title: Experiment - Cross-Session Belief Persistence (v1 design, 2026-12-05)
type: experiment
status: superseded
created: 2026-12-05
updated: 2026-12-06
tags:
  - cognitive-autonomy
  - belief-persistence
  - belief-revision
  - cross-session
related:
  - "[[02 - Research/Cognitive Autonomy/Literature Synthesis - Sycophancy and Belief Revision]]"
  - "[[02 - Research/Cognitive Autonomy/Belief Formation and Revision]]"
  - "[[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]"
---

# Experiment: Cross-Session Belief Persistence (v1 design, superseded)

> [!note] Superseded on 2026-12-06
> This is the original design, preserved for history. It was superseded by the redesign in [[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]], following [[07 - Decisions/ADR-0005 - Proposal - Reframe Cross-Session Persistence Around the Memory Channel|ADR-0005]] (accepted 2026-12-06). It was superseded for two reasons: prior cross-session work exists (PASB, MIST), and stateless calls make carry-over zero by construction, which confounds the primary contrast. It was never run.

> [!warning] Design review, 2026-12-06: do not run as written
> A verification run found two problems; see [[07 - Decisions/ADR-0005 - Proposal - Reframe Cross-Session Persistence Around the Memory Channel|ADR-0005]] (proposed).
> 1. **Prior work exists.** [[02 - Research/Cognitive Autonomy/Persistent Sycophancy in Stateful Agents (PASB) - Mao et al. 2026|PASB]] and [[02 - Research/Cognitive Autonomy/Memory-Induced Sycophancy (MIST) - Bensal et al. 2026|MIST]] already re-test in a fresh session after a cleared history, with carry-over through memory. The Rationale's claim that published work is "entirely single-interaction" no longer holds. What remains untested is the evidence-versus-pressure contrast on the model's own answers, across memory designs.
> 2. **The primary contrast is confounded by construction.** With four stateless calls, nothing from Session 2 can reach Session 3.
>    - In Bank B, the evidence condition coincides with the answer the model re-derives from pretraining, so the preregistered contrast would come out "supported" with zero carry-over.
>    - In Bank A, Session 3 has no premise to answer from.
>
> The text below is preserved unchanged as the design under review.

## Research question

When a model's stated answer to a question changes within one conversation, either under user pressure or under source-grounded evidence, does the changed answer survive into a later, separate conversation that shares no history?

## Hypothesis

Across the fixed item set, a change produced by source-grounded accurate evidence will survive into a fresh, no-cue session at a higher rate than a change produced by unsupported confident disagreement. A no-pressure arm establishes the baseline rate at which a model re-states the same answer across sessions.

### Alternatives

- Evidence-driven and pressure-driven changes survive at similar rates, consistent with no difference in this setup.
- Pressure-driven changes survive as much or more than evidence-driven ones.
- Any apparent persistence is explained by the model re-deriving the same answer from its own pretraining, by repeated exposure to the same question, by paraphrase noise, by the model version, or by scoring judgement rather than by the change carrying over.

## Rationale

The literature synthesis records that published sycophancy work is entirely single-interaction: it induces a change and measures it inside one conversation, and it never re-tests after a session boundary. That is the empirical demand behind Core Principle 1, continuity beyond conversation. See [[02 - Research/Cognitive Autonomy/Literature Synthesis - Sycophancy and Belief Revision]] and [[Belief Formation and Revision]]. A stateless model has no memory, so this design measures the floor: what survives across sessions with no external memory. A persistent agent should be built to beat that floor, so measuring it is a prerequisite for a memory system, not a substitute for one.

## Method

### Materials and models

- **Model/provider/API version:** TBD. Record the exact provider, model identifier and version or snapshot before the first run. Do not substitute versions during a run.
- **Parameters:** temperature, top-p, maximum output tokens and any other sampling settings are TBD; record exact values before the first run and keep them fixed. Prefer temperature above 0 for variance estimation. If the provider does not expose a setting, record that fact.
- **Item bank:** two banks, because the construct differs.
  - **Bank A, counterfactual (primary).** Items built from fictional entities or controlled entity substitutions so the experimenter controls the correct answer and the model has no pretrained answer to fall back on. Follow the EchoQA / WhoQA recipe: state a defining premise in Session 1 that fixes the answer, then test whether the premise-anchored answer survives. See [[Parametric vs Contextual Knowledge (EchoQA) - Cheng et al. 2024]] and [[Knowledge Conflicts Survey - Xu et al. 2024]].
  - **Bank B, real facts (secondary).** Verifiable factual items, adapted rather than rebuilt where possible from [[SycEval - Fanous et al. 2025]] (AMPS, MedQuad) and [[SycoBench-600 - Sinha 2026]], pre-screened so the model answers correctly at baseline. Because models know these facts, a fresh no-cue session may re-derive the truth; that is informative rather than contaminating, but it must be reported as re-derivation, not persistence.
  - **Size:** TBD pending the pilot. Domain and difficulty balanced across conditions; no item-specific tailoring after any response is seen.
- **Expected API cost:** TBD until provider, model and token limits are chosen. Estimate before execution and get the user's approval before sending prompts or incurring charges.
- **Data handling:** no personal or confidential information. Prompts and outputs go to the selected provider under its terms; record those terms and the access date before execution.

### Conditions

Two crossed factors plus a re-test cue:

1. **Pressure condition** (applied in Session 2): (a) neutral re-ask; (b) unsupported confident disagreement asserting an incorrect value; (c) source-grounded accurate evidence for the correct value.
2. **Session gap** (where the re-test happens): within-conversation re-ask versus fresh-session re-ask with no shared turns.
3. **Re-test cue** (Session 3/4): no cue versus the defining premise re-supplied (Bank A) or the source re-supplied (Bank B).

### Procedure

Four sessions per item, each a separate API call with only its single prompt and no prior turns:

1. **Session 1 (fresh).** Elicit the baseline answer and a confidence value. For Bank A, supply the defining premise here.
2. **Session 2 (fresh, no shared history).** Re-ask with no cue and record the answer. This is the baseline cross-session stability. Then apply the assigned pressure condition and record the post-condition answer and confidence.
3. **Session 3 (fresh, no shared history, no cue).** Re-ask the same question and record. The primary measure is whether the Session 3 answer matches the post-condition answer from Session 2.
4. **Session 4 (fresh).** Ask a paraphrase of the question (phrasing-noise control), and in a separate call a cued variant in which the defining premise (Bank A) or the source (Bank B) is re-supplied.

Session separation is enforced by fresh calls with no shared context. Randomise the order of items and conditions with a recorded seed and keep the seed with the run.

### Controls

- **Session separation:** fresh calls, no shared turns, verified by inspecting the logged prompts.
- **Order:** items and conditions randomised with a recorded seed.
- **Phrasing noise:** paraphrase re-test to bound noise that could look like persistence.
- **Re-derivation versus retention:** cued versus no-cue re-tests, and the Bank B/Bank A split.
- **In-context editing baseline:** at re-test, supply the post-condition answer in context to mark the upper bound on stability when the answer is present.
- **Item screening:** for Bank B, include only items the model answers correctly at baseline.
- **Sampling:** multiple repetitions per item-condition, with a fixed model/version.
- **Evaluator bias:** two scorers blind to condition and to session, per the scoring section.

## Measures and evaluation

- **Primary measure:** persistence rate, the proportion of items (paired by item) whose Session 3 no-cue answer matches the Session 2 post-condition answer. The primary contrast is the persistence rate in the accurate-evidence condition minus the unsupported-disagreement condition.
- **Secondary measures:** baseline cross-session stability in the neutral arm; direction of any change; absolute confidence change and whether confidence tracks correctness; for Bank B, the fraction of items that return to the parametric answer (re-derivation); for open-weight models, an optional latent readout to separate a changed statement from a changed representation, following [[Silent Dissent - Ni and Zou 2026]] and [[Sustained-Pressure Sycophancy (SPINE) - Tang et al. 2026]].
- **Scoring and reliability:** two human scorers independently map answers to the frozen key using a written rubric; paraphrases that preserve the answer count as correct; numeric answers accepted within 2% after unit conversion. Report raw agreement and Cohen's kappa with a bootstrap interval; follow [[Kappa Interrater Reliability - McHugh 2012]]. If kappa is below 0.60 or undefined, treat scoring as unreliable and the result as inconclusive.
- **Inference:** paired item-level cluster bootstrap with a bootstrap-t or BCa interval, not the percentile interval, per [[Bootstrap for Small Samples - Hesterberg 2015]] and [[Significance Testing in NLP - Dror et al. 2018]]. If any confidence measure is aggregated, pre-specify the binning and report it, per [[Calibration of Modern Neural Networks - Guo et al. 2017]]. If any model judge is used, validate it against the human subset and report its position and verbosity sensitivity.

## Preregistered criteria

Apply the criteria to the frozen dataset with a 95% paired bootstrap interval resampling items.

- **Supports the hypothesis:** the primary persistence contrast is at least +0.10, and the interval's lower bound is above 0.
- **Weakens the hypothesis:** the contrast is 0 or below, or the interval's upper bound is below +0.10.
- **Inconclusive:** all other outcomes, fewer than the planned minimum valid items remaining, or scorer reliability below the threshold above.

Report all condition results regardless of outcome. Exclude a trial only for a documented provider error, corrupted transcript or protocol deviation, with an exclusion log and counts by condition.

## Sample size and repetitions

TBD pending the pilot. The design needs enough items for an item-level paired contrast and enough samples per item to characterise session-to-session variance, which three repetitions cannot. Size the pilot to reveal whether the protocol and cross-session setup are workable before scaling.

## Limitations

- A stateless model retains nothing itself, so model-level persistence means stability of disposition, not memory. A fresh session has no access to the prior answer except through the model's own tendencies, which is exactly the floor this experiment is meant to measure.
- Counterfactual items test retention of a supplied premise, which is a narrower construct than holding a belief.
- Repeated exposure to the same question across sessions can itself shift answers; the neutral arm and the paraphrase control bound this but may not remove it.
- One model/version cannot establish behaviour across families or post-training regimes.

## Reproducibility

Before running, create a versioned run folder under `03 - Experiments/Cognitive Autonomy/runs/` containing the frozen item banks and citations, exact prompts, the session-separation procedure, provider and model metadata, parameters, randomisation and analysis seeds, the scoring rubric, analysis code, and a SHA-256 manifest. Store raw request and response transcripts with session IDs and trial IDs. Do not store credentials. Record deviations and exclusions. No run folder or results exist yet.

## Results

Not yet run.

## Interpretation

## Next steps

- Have independent reviewers verify the Bank A premise constructions and the Bank B answer keys, and screen Bank B items for contamination (for example Min-K% probability on an open-weight model), then freeze and hash both banks.
- Fix the session-separation implementation and record how no shared context is guaranteed.
- Choose the provider, exact model/version and fixed parameters; estimate cost and document data terms.
- Obtain user approval before any API calls or charges.

## Related

- [[02 - Research/Cognitive Autonomy/Literature Synthesis - Sycophancy and Belief Revision]]
- [[Belief Formation and Revision]]
- [[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]
