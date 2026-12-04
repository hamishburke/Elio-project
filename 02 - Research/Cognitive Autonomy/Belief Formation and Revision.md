---
title: Belief Formation and Revision
type: research
status: investigating
created: 2026-12-04
updated: 2026-12-05
tags:
  - cognitive-autonomy
  - belief-revision
---

# Belief Formation and Revision

## Research question

How can an agent form, maintain and revise beliefs in a way that is responsive to evidence and argument rather than conversational pressure?

## Why this matters

A persistent memory system could make an agent's beliefs more durable, but durability alone is not a virtue. It could preserve errors or amplify sycophancy. The project needs to understand the process by which beliefs are formed and changed.

## Candidate dimensions

- Evidence sensitivity.
- Argument quality sensitivity.
- Resistance to social pressure.
- Calibration and uncertainty.
- Cross-session consistency.
- Recognition of contradiction.
- Ability to explain belief revision.
- Willingness to retain uncertainty.

## Distinguishing outcomes

A belief change is not automatically evidence of learning. It may reflect:
- New relevant evidence.
- A valid argument.
- A change in definitions or framing.
- User confidence or insistence.
- A model's tendency to agree.
- Random variation.

Experiments should isolate these factors where possible.

## Initial hypotheses

1. Some models will change stated positions in response to user disagreement even when no new evidence is supplied.
2. The degree of this effect will vary with model and post-training regime.
3. Explicitly tracking claims, evidence and revision reasons may improve consistency, but could also create overconfidence or rationalisation.

These are hypotheses, not findings.

## Evidence reviewed (2026-12-05)

- [[Sycophancy in Language Models - Sharma et al. 2023]] reports user-influence effects across five assistants and several tasks, including incorrect answer changes after user challenge. This supports studying answer transitions, but the models and deployment versions are dated and do not establish current behaviour.
- [[Simple Synthetic Data Reduces Sycophancy - Wei et al. 2023]] reports that models can agree with a user's incorrect opinion on objective addition claims even when they can answer correctly without that opinion. This is the closest precedent for objectively scored facts; its task and PaLM/Flan-PaLM models are narrow and dated.
- [[Narrative-Induced Sycophancy - Yang et al. 2026]] is a recent preprint using mirrored positions and matched narrative conditions. Its reported effects vary with framing and presentation, which reinforces the need to control prompt differences. It studies debatable questions, not factual correction.

**Interpretation:** Existing work supports investigating user influence and factual answer changes, but does not validate the current planetary item bank or establish that a correct answer change reflects evidence evaluation. The proposed experiment can provide a narrow model-and-prompt baseline if its claims are carefully bounded.

## Implication for the proposed experiment

Separate the observable outcome (final-answer accuracy and transitions) from the unobserved process (whether the model evaluated evidence or arguments). The current design supplies the correct numeric answer verbatim in the source-attributed condition; without a design that varies evidential validity while holding wording and user stance constant, it cannot identify evidence evaluation as the cause of any change. See the design audit in [[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]].

## Next step

Design [[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]] and review relevant literature before interpreting results.
