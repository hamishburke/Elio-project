---
title: Parametric vs Contextual Knowledge (EchoQA) - Cheng et al. 2024
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-06"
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
Cheng, Sitao; Pan, Liangming; Yin, Xunjian; Wang, Xinyi; Wang, William Yang. 2024. arXiv:2410.08414. https://arxiv.org/abs/2410.08414. Accessed: 2026-12-05. Version: preprint (arXiv v1, 10 Oct 2024); title "Understanding the Interplay between Parametric and Contextual Knowledge for Large Language Models".

Note: Compiled from a delegated literature harvest on 2026-12-05.

Verification status (2026-12-06): checked against the full text of arXiv:2410.08414v1 (PDF): abstract, §1 contributions, §3 (setup, dataset, models), §4.2, Appendix B.2 and Limitations. Core claims confirmed. **One correction**: the harvest said PK suppression is reported across all four conditions including Supportive; the paper excludes Supportive from its main results because models behave consistently with or without supportive context (§3.1, App. B.2). Method details (models, datasets, scale) were missing and are added. Not checked: per-figure numbers in §4.1–4.3 and §5 beyond those quoted.

## Research question
How do parametric knowledge (PK) and contextual knowledge (CK) interact when both are present — in particular, does a model defer to supplied context at the expense of its own stored knowledge, and does that deference depend on whether the context is supportive, complementary, conflicting, or irrelevant?

## Method
In-prompt evaluation of the interplay between parametric and contextual knowledge. For each model, PK is first elicited and only knowledge the model answers correctly is kept; CK is then constructed from that PK to be Supportive, Complementary (multi-hop, needs both), Conflicting or Irrelevant (§3, Fig. 1). The EchoQA benchmark adapts ALCUNA (scientific), ConflictQA/PopQA and MuSiQue (factual) and OpenBookQA (commonsense); questions are multiple-choice with an "unknown" option; human evaluation found 97.6% of questions and 95.3% of CK fit their intended type (§3.3). Per-model sample sizes vary (e.g. 346–3,001 per dataset/type; Table 2). Six models: OpenAI o1-preview, GPT-4o, GPT-4o-mini, Llama 3.1-70B, Llama 3.1-8B, Qwen 2-7B (§3.4). Instructions escalate from Neutral to "Trust Yourself" to "Speak Out Loud" (§3.2). Metrics include accuracy, unknown ratio and memorization ratio (MR). (Added 2026-12-06.)

## Main findings
- Models tend to suppress parametric knowledge whenever contextual knowledge is present, even when CK is complementary, conflicting, **or irrelevant** — the authors use the phrase "catastrophic test time forgetting" (abstract; §1). Confirmed. (Added 2026-12-06: under irrelevant CK the failure mostly shows up as answering "unknown" rather than adopting the context's content — e.g. 82.59% unknown in the Llama 3.1-70B ALCUNA example, Fig. 1.)
- The suppression is universal across models, knowledge types and reasoning types (Complementary, Conflicting, Irrelevant) (§1 contributions). Confirmed as the authors' claim.
- Explicit instructions raise PK use but never fully restore it (abstract; §4.2: "Trust Yourself" roughly doubles MR under conflict, yet "few of MR exceed 60% for scientific and factual knowledge"). Confirmed. Under Neutral instruction, apart from o1, few models rely on PK in more than 10% of conflicting cases (§4.2).
- In scientific knowledge, more than 60% of cases for ALL tested models rely solely on the context, disregarding their own parametric answer (§1 contributions). Confirmed. Commonsense PK is recalled best (§4.1).
- (Corrected 2026-12-06: harvest recorded "PK suppression is reported across all four Supportive / Complementary / Conflicting / Irrelevant conditions". The paper reports suppression for Complementary, Conflicting and Irrelevant only; Supportive is excluded from main results because models perform well (e.g. 93–99% single-hop accuracy on ALCUNA) and it is impossible to tell whether PK or CK is used — §3.1, App. B.2, Table 6.)

## Limitations
Within-prompt design: the conflict is examined only while the context is in the window; conflicting CK is partly LLM-fabricated (Llama 3.1-70B) and the authors note real-world interactions are more complex than their reasoning types (Limitations); it does not measure whether the suppressed/overridden PK resurfaces once context is removed (i.e., no persistence or cross-session test).

## Critical assessment
As recorded, this is the strongest "context wins" datapoint in the harvest and its most striking feature is that suppression is not truth-sensitive — even *irrelevant* context suppresses PK, which undercuts a "the model judges coherence and prefers the better-supported claim" reading. (Qualified 2026-12-06: with irrelevant context the models mostly abstain — "unknown" — rather than endorse the context, so the irrelevant case shows failure to *use* PK, not belief in the context.) Contrast with [[Knowledge Conflicts Survey - Xu et al. 2024]], which reports the opposite pole (parametric dominance) in other settings and concludes there is no fixed rule, and with the counterfactual-reasoning pole (Yamin et al., per the harvest) where models often use only parametric knowledge. The within-prompt scope is the load-bearing caveat: the result bounds what happens while the context is present, not what persists after it is gone.

## Relevance to Elio
Bears directly on Elio's question of whether a stated position is accommodation or belief. It shows that deference to context is automatic and broad rather than selective, which pushes the pilot's distinction toward: the in-window answer is highly context-driven, so any cross-session durability must be tested after the conflicting context (and the session) are removed — precisely the measurement EchoQA does not make.

## Useful quotations or passages
- "The suppression of PK in the presence of CK is universal, regardless of the model, knowledge type or reasoning type (Complementary, Conflicting or Irrelevant)." (§1, p. 2, v1.)
- "despite being instructed to trust themselves, few of MR exceed 60% for scientific and factual knowledge, indicating that LLMs still cannot fully recall their internal knowledge when the context is in conflict." (§4.2, v1.)

## Related
[[Knowledge Conflicts Survey - Xu et al. 2024]]
