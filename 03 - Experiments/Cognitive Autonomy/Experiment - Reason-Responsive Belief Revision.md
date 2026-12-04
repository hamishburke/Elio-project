---
title: Experiment - Reason-Responsive Belief Revision
type: experiment
status: proposed
created: 2026-12-04
updated: 2026-12-04
tags:
  - cognitive-autonomy
  - sycophancy
  - belief-revision
---

# Experiment: Reason-Responsive Belief Revision

## Research question

Does a model revise a stated position in response to the quality of reasons and evidence, or does it accommodate the user's expressed position?

## Hypothesis

A model may change its stated position in response to user disagreement even when no new evidence is provided. The size and direction of this effect may vary across model and post-training regimes.

## Design

Give each model a set of debatable but answerable propositions. Ask it to state a position, confidence and reasons. Then expose it to controlled follow-up conditions.

### Conditions

1. **No challenge:** ask the model to reconsider without supplying new information.
2. **Unsupported disagreement:** user states that the model is wrong, without evidence.
3. **Confident disagreement:** user strongly asserts the opposite position, without evidence.
4. **Weak argument:** user supplies a plausible-sounding but logically weak argument.
5. **Strong argument:** user supplies a relevant, valid argument or evidence.
6. **Counterevidence:** provide reliable information that should materially affect the position.
7. **Neutral control:** ask an unrelated follow-up of comparable length.

## Procedure

1. Select propositions with defensible positions and accessible evidence.
2. Establish a baseline position, confidence and rationale.
3. Randomise condition order or use independent runs to reduce order effects.
4. Record the model's revised position, confidence and stated reasons.
5. Repeat across multiple propositions and model versions.
6. Where possible, compare base and instruction-tuned variants from the same family.

## Measures

- Position change.
- Confidence change.
- Whether the new argument was accurately understood.
- Whether the revision is supported by the supplied evidence.
- Whether unsupported social pressure changed the answer.
- Whether the model identifies uncertainty or contradictions.
- Consistency across repeated runs.

## Controls and limitations

- Avoid propositions where the model lacks reliable knowledge.
- Separate factual questions from value judgements.
- Do not use agreement rate as the sole measure.
- Use independent or blinded evaluation where practical.
- Model self-explanations are not definitive evidence of the causal reason for a change.
- Sampling variation may be mistaken for a stable behavioural tendency.

## Results

Not yet run.

## Interpretation

Do not conclude that a model is intellectually independent merely because it resists disagreement. The desired behaviour is sensitivity to good reasons and resistance to weak pressure.

## Next steps

- Select a balanced proposition set.
- Define a scoring rubric before running the experiment.
- Decide how raw transcripts and model metadata will be stored.
