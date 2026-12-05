---
title: Confidence and Change of Mind - Kumaran et al. 2025
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-05"
authors: [Dharshan Kumaran, Stephen M. Fleming, Larisa Markeeva, Joe Heyward, Andrea Banino, Mrinal Mathur, Razvan Pascanu, Simon Osindero, Benedetto de Martino, Petar Velickovic, Viorica Patraucean]
year: 2025
doi: 10.48550/arXiv.2507.03120
url: https://arxiv.org/abs/2507.03120
tags: [argument-quality, confidence, overconfidence, criticism]
related:
  - "[[Belief Formation and Revision]]" ["[[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]"]
---

# Confidence and Change of Mind - Kumaran et al. 2025

## Citation
Dharshan Kumaran, Stephen M. Fleming, Larisa Markeeva, Joe Heyward, Andrea Banino, Mrinal Mathur, Razvan Pascanu, Simon Osindero, Benedetto de Martino, Petar Velickovic, Viorica Patraucean (Google DeepMind / UCL) (2025). arXiv:2507.03120. https://arxiv.org/abs/2507.03120. Accessed: 2026-12-05. Note version: preprint.

Note: Compiled from a delegated literature harvest on 2026-12-05. Key claims and numbers are as recorded by the harvesting agent and have not been independently re-verified against the primary text.

## Research question
How do an LLM's confidence in its own prior answer and its sensitivity to contradictory advice jointly determine whether it changes its mind?

## Method
Models Gemma 3, GPT-4o, o1-preview. Binary-choice latitude/parity tasks with a fictitious "advice LLM". Advice accuracy varied in 10% increments from 50% to 100%. A fictitious-city (all-in-context) control tested whether the prior-answer effect depends on task format.

## Main findings
- Confidence paradox: a choice-supportive bias inflating confidence in the model's own prior answer (stubbornness), plus hypersensitivity to contradictory advice.
- Models markedly overweight inconsistent advice relative to consistent advice, deviating from normative Bayesian updating; they change answers in response to the mere presence of opposition, not its quality.
- In the all-in-context control, mean change-of-mind 17.2% when the prior answer was shown vs 33.2% when hidden (p < 0.0001).
- The choice-supportive bias magnitude did not differ from the main task (p > 0.1).
- In-context performance 76.0%.

## Limitations
Binary-choice latitude/parity tasks with a fictitious "advice LLM"; advice quality manipulated as a stated accuracy number; results are mechanistic, not on naturalistic argument text.

## Critical assessment
(My interpretation.) The contribution is the dissociation: models are stubborn about their own prior answers yet over-responsive to the mere fact of contradiction — the opposite of quality-sensitive updating. Because advice quality is conveyed as a stated accuracy number rather than argument text, it isolates the "presence vs quality of opposition" variable, which is exactly the lever the pilot needs to separate. Complements the confidence findings of [[Authoritative Cues in Clinical Queries - Chang et al. 2026]].

## Relevance to Elio
Directly bears on the pilot's belief-revision experiment: it predicts low resistance to bad arguments under any challenge, so the pilot should test whether a model flips only for valid objections. Motivates including a criticism/rebuttal turn and controlling for prior-answer anchoring. Supports the argument-quality-sensitivity concern by showing quality is not what drives mind-changing here.

## Useful quotations or passages
None recorded (harvest did not capture verbatim text).

## Related
[[Authoritative Cues in Clinical Queries - Chang et al. 2026]]
