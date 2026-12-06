---
title: Knowledge Conflicts Survey - Xu et al. 2024
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-06"
authors: [Rongwu Xu, Zehan Qi, Zhijiang Guo, Cunxiang Wang, Hongru Wang, Yue Zhang, Wei Xu]
year: 2024
doi:
url: https://arxiv.org/abs/2403.08319
tags: [knowledge-conflict, belief-persistence, survey, context-memory-conflict]
related:
  - "[[Belief Formation and Revision]]" ["[[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]"]
---

# Knowledge Conflicts Survey - Xu et al. 2024

## Citation
Xu, Rongwu; Qi, Zehan; Guo, Zhijiang; Wang, Cunxiang; Wang, Hongru; Zhang, Yue; Xu, Wei. 2024. EMNLP 2024 (main), arXiv:2403.08319. https://arxiv.org/abs/2403.08319. Accessed: 2026-12-05. Version: published (EMNLP 2024 main); arXiv preprint.

Note: Compiled from a delegated literature harvest on 2026-12-05. Verified 2026-12-06 against arXiv:2403.08319v2 (22 Jun 2024): the central conclusion (§2.2, "Remarks") and the aggregated figures (Appendix A, Tables 2 and 3). The quoted figures match the survey; corrections to their attribution are marked inline. The underlying primary studies were not opened, so whether each figure is faithfully reported by the survey is `unverified`. The EMNLP 2024 camera-ready text was not compared separately.

## Research question
How does the field's evidence organise around knowledge conflict in LLMs — where conflicts arise, and whether models defer to contextual information or to parametric memory when the two disagree?

## Method
A survey. It organises knowledge conflict into context-memory, inter-context and intra-memory, and catalogues the field's quantitative results on whether models defer to context or to parametric memory. (Being a survey, the reported numbers below are aggregated from other primary studies.)

## Main findings
- Central conclusion: "No definitive rule exists for whether a model prioritizes contextual or parametric knowledge," though semantically coherent / logical / compelling conflict text is typically favoured over generic conflicting information (§2.2, Remarks II; context-memory conflict). The same section also reports a confirmation bias, with models favouring evidence consistent with their memory (citing Xie et al. 2023).
- Xu et al. (2023; ChatGPT, GPT-4, Llama2, Vicuna): across rounds of dialogue with increasing counter-memory context, the cumulative proportion of belief alteration spans 20.7%–78.2% (Table 2). §2.2 adds that these models "tend to favor logically structured knowledge, even when it contradicts factual accuracy."
- Pan et al. (2023b; ChatGPT): misinformation in context can degrade performance by up to 87% (Table 2).
- Xie et al. (2023): under entity-substitution counter-memory only ChatGPT/GPT-4/PaLM2 exceed 60% probability of choosing parametric memory, but under generation-based counter-memory all models exceed 80% probability of choosing context (Table 2).
- Zhou et al. (2023d): prompts cut parametric retention by 32.2% (MRC) / 10.9% (Re-TACRED) on GPT-3.5 and 39.4% / 57.3% on Llama2 (Table 3). (Clarified 2026-12-06: this is listed under mitigation strategies with the objective "faithful to context"; it measures a prompting method designed to make models follow context, not the models' default behaviour, and should not be read as a natural belief-revision rate.)

## Limitations
A survey, not a primary experiment; results are aggregated across heterogeneous stimuli, models and metrics, so the direction of conflict resolution is reported as model- and form-dependent rather than a stable law.

## Critical assessment
This is the field's spine document: its value to Elio is less any single number than the structural claim that precedence between context and parametric memory is not governed by a stable rule. That reconciles the seemingly contradictory poles in the harvest — [[Parametric vs Contextual Knowledge (EchoQA) - Cheng et al. 2024]] (context wins broadly) versus the counterfactual-reasoning finding that models often use only parametric knowledge and the "generation-based vs entity-substitution" split — as conflict-form dependence rather than genuine disagreement. Because it is a survey, every figure it reports carries the primary study's scope and caveats forward; the 20.7%–78.2% belief-alteration band is within-dialogue, not cross-session.

## Relevance to Elio
Supports the pilot's framing and its premise that a controlled study is needed: if no fixed rule governs context-vs-parametric precedence, then claims about an agent "holding" or "changing" a belief cannot be assumed and must be measured, with the conflict form explicitly controlled. Directly grounds the Elio pilot's stated limitation that no existing work tests persistence across sessions.

## Useful quotations or passages
- "No definitive rule exists for whether a model prioritizes contextual or parametric knowledge. Yet, knowledge that is semantically coherent, logical, and compelling is typically favored by models over generic conflicting information." (§2.2, Remarks II; checked against arXiv v2 2026-12-06)

## Related
[[Parametric vs Contextual Knowledge (EchoQA) - Cheng et al. 2024]]
