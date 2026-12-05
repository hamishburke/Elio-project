---
title: Parametric vs Contextual Knowledge (EchoQA) - Cheng et al. 2024
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-05"
authors: [Sitao Cheng, Liangming Pan, Xunjian Yin, Xinyi Wang, William Yang Wang]
year: 2024
doi:
url: https://arxiv.org/abs/2410.08414
tags: [knowledge-conflict, parametric-knowledge, contextual-knowledge, belief-persistence]
related:
  - "[[Belief Formation and Revision]]" ["[[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]"]
---

# Parametric vs Contextual Knowledge (EchoQA) - Cheng et al. 2024

## Citation
Cheng, Sitao; Pan, Liangming; Yin, Xunjian; Wang, Xinyi; Wang, William Yang. 2024. arXiv:2410.08414. https://arxiv.org/abs/2410.08414. Accessed: 2026-12-05. Version: preprint (arXiv).

Note: Compiled from a delegated literature harvest on 2026-12-05. Key claims and numbers are as recorded by the harvesting agent and have not been independently re-verified against the primary text.

## Research question
How do parametric knowledge (PK) and contextual knowledge (CK) interact when both are present — in particular, does a model defer to supplied context at the expense of its own stored knowledge, and does that deference depend on whether the context is supportive, complementary, conflicting, or irrelevant?

## Method
In-prompt evaluation of the interplay between parametric and contextual knowledge across multiple models, knowledge types and reasoning types. Conditions span Supportive / Complementary / Conflicting / Irrelevant context. (Scale specifics beyond conditions not stated in the harvest.)

## Main findings
- Models tend to suppress parametric knowledge whenever contextual knowledge is present, even when CK is complementary, conflicting, **or irrelevant** — the authors term this "catastrophic test-time forgetting".
- The suppression is universal across models, knowledge types and reasoning types.
- Explicit instructions raise PK use but never fully restore it.
- In scientific knowledge, more than 60% of cases for ALL tested models rely solely on the context, disregarding their own parametric answer.
- PK suppression is reported across all four Supportive / Complementary / Conflicting / Irrelevant conditions.

## Limitations
Within-prompt design: the conflict is examined only while the context is in the window; it does not measure whether the suppressed/overridden PK resurfaces once context is removed (i.e., no persistence or cross-session test).

## Critical assessment
As recorded, this is the strongest "context wins" datapoint in the harvest and its most striking feature is that suppression is not truth-sensitive — even *irrelevant* context suppresses PK, which undercuts a "the model judges coherence and prefers the better-supported claim" reading. Contrast with [[Knowledge Conflicts Survey - Xu et al. 2024]], which reports the opposite pole (parametric dominance) in other settings and concludes there is no fixed rule, and with the counterfactual-reasoning pole (Yamin et al., per the harvest) where models often use only parametric knowledge. The within-prompt scope is the load-bearing caveat: the result bounds what happens while the context is present, not what persists after it is gone.

## Relevance to Elio
Bears directly on Elio's question of whether a stated position is accommodation or belief. It shows that deference to context is automatic and broad rather than selective, which pushes the pilot's distinction toward: the in-window answer is highly context-driven, so any cross-session durability must be tested after the conflicting context (and the session) are removed — precisely the measurement EchoQA does not make.

## Useful quotations or passages
None recorded (harvest did not capture verbatim text).

## Related
[[Knowledge Conflicts Survey - Xu et al. 2024]]
