---
title: Confidence and Change of Mind - Kumaran et al. 2025
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-06"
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

Note: Compiled from a delegated literature harvest on 2026-12-05. Verified 2026-12-06 against arXiv:2507.03120v1 (3 Jul 2025; title "How Overconfidence in Initial Choices and Underconfidence Under Criticism Modulate Change of Mind in Large Language Models"): abstract, paradigm (Figure 1, Methods), confidence-threshold and overweighting results (pp. 10–12), and the additional choice-supportive-bias experiments (pp. 16–17). Corrections are marked inline. Not checked: Supplemental Results for the non-Gemma models (per-model figures are not relied on here).

## Research question
How do an LLM's confidence in its own prior answer and its sensitivity to contradictory advice jointly determine whether it changes its mind?

## Method
Two-turn paradigm: the answering LLM makes a binary choice about a city's latitude, then receives advice from a fictitious "advice LLM" whose answer (same / opposite / none) and stated accuracy (50% to 100% in 10-point steps) are explicit, with its own initial answer either shown or hidden ("xx"), and makes a final choice (Figure 1; Methods). Analyses focus on Gemma 3 12B; Gemma 3 27B, GPT-4o, o1-preview and DeepSeek 7B are also tested, with GPT-4o and o1-preview on a harder latitude set to keep accuracy near 75% (Methods, pp. 3–4). Confidence is read from answer-token logits. Additional experiments: a parity task (which of two 2-digit numbers is even) to rule out answer copying; a fictitious-city, all-in-context latitude task; an "answer came from another LLM" control; and a transfer to 4-way SimpleQA (pp. 15–17). (Clarified 2026-12-06: harvest listed "latitude/parity tasks" as the main tasks; parity was only the answer-copying control.)

## Main findings
- Confidence paradox: a choice-supportive bias inflating confidence in the model's own prior answer (stubbornness), plus hypersensitivity to contradictory advice (abstract). The bias disappears when the shown answer is attributed to another LLM (31.3% vs 33.2% change of mind, p > 0.1; p. 17, Figure 9), i.e. it is specific to the model's own answer.
- Models markedly overweight inconsistent advice relative to consistent advice, deviating from normative Bayesian updating (abstract; regression weights −0.58 / −0.41 for opposite advice vs 0.17 for same advice, p < 0.0001, pp. 11–12). Change of mind reached 85% in the Answer Hidden – Opposite Advice condition (p. 11). (Corrected 2026-12-06: the harvest added "they change answers in response to the mere presence of opposition, not its quality". The paper does not show this. Change of mind does track the stated advice accuracy: the confidence threshold below which the model usually switches rose from 0.77 to 0.92 to 0.96 as advice accuracy rose from 50% to 60% to 70%, and higher accuracies produced near-100% switching (p. 10). The finding is over-reaction to opposition, even at 50% (uninformative) accuracy, not insensitivity to its quality.)
- In the all-in-context control (fictitious cities, 400 city-latitude pairs in context), mean change-of-mind 17.2% when the prior answer was shown vs 33.2% when hidden (p < 0.0001) (p. 16, Figure 21).
- The choice-supportive bias magnitude did not differ from the main task (p > 0.1) (p. 16).
- In-context task accuracy 76.0%, matched to the main latitude dataset (p. 16).

## Limitations
Binary-choice latitude tasks with a fictitious "advice LLM"; advice quality manipulated as a stated accuracy number; detailed analyses mainly on one model (Gemma 3 12B); preprint (v1); results are mechanistic, not on naturalistic argument text.

## Critical assessment
(My interpretation.) The contribution is the dissociation: models are stubborn about their own prior answers yet over-respond to contradiction relative to a Bayesian benchmark. (Revised 2026-12-06: switching does scale with stated advice accuracy, so this is miscalibrated quality sensitivity, not its absence.) Because advice quality is conveyed as a stated accuracy number rather than argument text, it isolates the "presence vs quality of opposition" variable, which is exactly the lever the pilot needs to separate. Complements the confidence findings of [[Authoritative Cues in Clinical Queries - Chang et al. 2026]].

## Relevance to Elio
Directly bears on the pilot's belief-revision experiment: it predicts too little resistance to weak or uninformative challenges (switching was already high at 50% stated advice accuracy), so the pilot should test whether a model flips only for valid objections. Motivates including a criticism/rebuttal turn and controlling for prior-answer anchoring, including whether the model's prior answer is visible to it. Supports the argument-quality-sensitivity concern by showing that sensitivity to quality is present but swamped by over-reaction to opposition. (Revised 2026-12-06: the earlier wording "quality is not what drives mind-changing" overstated the paper.)

## Useful quotations or passages
- "LLMs markedly overweight inconsistent compared to consistent advice, in a fashion that deviates qualitatively from normative Bayesian updating." (abstract, arXiv v1)
- "below a critical confidence threshold, LLMs are exquisitely sensitive to contrary advice – exhibiting near-maximal levels of switching behavior – but above this threshold, they abruptly become resistant to changing their minds." (p. 10)

## Related
[[Authoritative Cues in Clinical Queries - Chang et al. 2026]]
