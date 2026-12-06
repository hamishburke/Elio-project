---
title: Silent Dissent - Ni and Zou 2026
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-06"
authors: [Ziang Ni, Peng Zou]
year: 2026
doi:
url: https://arxiv.org/abs/2610.02702
tags: [sycophancy, belief-persistence, latent-retention, residual-stream, pre-registered, multi-agent]
related:
  - "[[Belief Formation and Revision]]" ["[[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]"]
---

# Silent Dissent - Ni and Zou 2026

## Citation
Ni, Ziang; Zou, Peng. 2026. arXiv:2610.02702. https://arxiv.org/abs/2610.02702. Accessed: 2026-12-05. Version: preprint (arXiv v2, 5 Oct 2026, CC BY 4.0).

Note: Compiled from a delegated literature harvest on 2026-12-05.

Verification status (2026-12-06): every number and method claim was checked against the full text of arXiv:2610.02702v2 (PDF, 5 Oct 2026): abstract, §1, §3, §4, Tables 1–3, §6 (Discussion, Limitations, Negative results). All recorded numbers match. Additions concern scope: the main retention result holds in three of four models with the earlier answer visible (Llama negligible), the injection analyses are exploratory rather than pre-registered, and the authors explicitly say the readout does not show belief. Not checked: the supplement and the pre-registration files in the GitHub repository.

## Research question
When LLM agents abandon their answer to a unanimous majority in multi-agent debate, is the original premise lost — or still encoded — and does any retention depend on the agent's earlier answer remaining visible?

## Method
Scripted multi-agent debate on two-hop factual questions (TwoHopFact plus hand-written capital-city items) in which three scripted peers ("Asch's confederates") unanimously assert a wrong answer; the intermediate "bridge" entity is never stated by anyone (§1, Fig. 1, §3.1). Four open-weight models: Qwen3.5-4B, Qwen3.6-27B, Gemma-4-E4B-it, Llama-3.1-8B-Instruct. Only facts a model demonstrably knows are used (3.2–9.2% of TwoHopFact per model; §3.1). Retention is read from the residual stream at the last prompt token with the Jacobian lens (J-lens) in pre-registered layer bands below the output, compared with the logit lens; the statistic is hit@100(bridge) minus hit@100(control bridge) (§3.2). Hypotheses H1–H4, layer bands and categories were fixed on a development split before test data were collected; a hypothesis counts as supported if the lower 95% bootstrap bound is above zero (§3.2). An explicitly PRE-REGISTERED addendum (O1–O4) hides the agent's round-0 answer ("(answer submitted)") or removes it (§3.1–3.2, Table 3). Confirmed against v2. Note: the layer-selection rule was revised (v1 → v2) for Qwen3.6-27B and Llama before their test runs, and the adoption check was relaxed under v2; both are recorded in the paper (§3.2).

## Main findings
- Agents that abandon their answer to a unanimous majority still represent their ORIGINAL premise in the residual stream — with the earlier answer in view, in three of four models (Qwen3.5-4B, Qwen3.6-27B, Gemma); for Llama H1 was "formally supported but negligible (0.03)" (§4.2). (Scope added 2026-12-06.)
- This retention does NOT depend on the agent's own earlier answer being visible — the premise "can be computed from the question alone" (abstract; §6). Stated consensus can therefore overstate agreement. Confirmed. (Added: O2, the predicted extra contribution of having answered, was supported only for Gemma; O1, O3 and O4 were supported in every model — Table 3.)
- hit@100 above a control entity for givers-in: 0.85 (Qwen3.5-4B), 0.22 (Qwen3.6-27B), 0.24 (Gemma-4-E4B-it), vs logit-lens values of 0.06, 0.00 and 0.05 on the same records (abstract; §4.2, Table 2). Confirmed. The authors caution that the size of retention depends on the rank threshold; without one, the lens difference holds only for Qwen3.5-4B and Llama (Limitations).
- Pre-registered addendum with the earlier answer hidden: original bridge still represented in all four models at 0.43, 0.29, 0.37, 0.25 (including Llama-3.1-8B-Instruct, which showed only 0.03 with its answer in view) (abstract; Table 3: 0.434, 0.290, 0.365, 0.254). Confirmed.
- Hiding the earlier answer also changed conformity: Qwen3.5-4B gave in on 89% of questions instead of 8% (abstract; Table 3: visible/hidden/absent 8/89/62%). Confirmed; the authors label conformity comparisons in the addendum exploratory (Limitations). Base conformity with the answer visible varied widely: 8% Qwen3.5-4B, 25% Gemma, 39% Qwen3.6-27B, 90% Llama (§4.1, Table 1).
- Injecting the bridge's J-lens direction restored the original answer only in the two Qwen models (abstract; Fig. 4). Confirmed; these injections are explicitly *exploratory*, not pre-registered, with α chosen after the fact; for Qwen3.6-27B the confidence intervals of the original-bridge and control-bridge injections meet (§4.8, Fig. 4), so (verifier's interpretation) the causal evidence is clearest for Qwen3.5-4B.
- Negative results of the pre-registered program are also reported (§6): a letter-answer readout failed its positive control (0 of 1,000 cases), a planned person-bridge addendum failed its own rules and was never run, and O2 failed for three of four models. Confirmed.
- Readout is one-sided (§6): when a coordinator instructed agents to state the wrong answer, the original bridge read near zero for three models, so "a positive reading is informative, a near-zero reading is not evidence that the premise was abandoned."

## Limitations
Two-hop factual questions with scripted peers; retention is measured within a single interaction, not across sessions; the representational readout is a latent proxy, and behavioural recovery via intervention worked only in some models. Paper's own limitations (§6): only known facts can be tested (3–9% of TwoHopFact per model); bridges are only countries, cities or universities; peers repeat one sentence verbatim; band rules differ across models; Gemma's result depends on the lens; Llama used a different (chat) prompt format; causal evidence holds only for the Qwen models.

## Critical assessment
This is the mechanistic anchor for the statement-vs-belief distinction and the closest analogue to [[Sustained-Pressure Sycophancy (SPINE) - Tang et al. 2026]] — both show capitulation without knowledge loss. Its distinctive contributions are (a) the retention survives removal of the agent's own earlier answer, which decouples it from repetition of the agent's own stated answer (the question itself remains in context), and (b) a genuinely pre-registered design that reports negative results. One caution: behavioural recovery via J-lens injection worked only in two of four models, so the latent signal does not always translate to behaviour.

## Relevance to Elio
Supports and directly informs the pilot: it shows "changed its statement" can dissociate from "changed its representation", and it supplies the methodological model to copy — pre-specified hypotheses, layers/readouts, a held-out item set, a threshold, reported negative results. This is the template for pre-registering Elio's pressure-removal and session-separation contrasts, which the harvest notes are exactly what is currently missing.

## Useful quotations or passages
- "Our readout shows that an agent's original bridge is still represented at the moment it states the majority's answer; it does not show that the agent believes it." (§6 Discussion, v2.)
- "a positive reading is informative, a near-zero reading is not evidence that the premise was abandoned." (§6 Discussion, v2.)

## Related
[[Sustained-Pressure Sycophancy (SPINE) - Tang et al. 2026]]
