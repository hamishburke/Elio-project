---
title: Social Sycophancy (ELEPHANT) - Cheng et al. 2025
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-06"
authors: [Myra Cheng, Sunny Yu, Cinoo Lee, Pranav Khadpe, Lujain Ibrahim, Dan Jurafsky]
year: 2025
doi:
url: https://arxiv.org/abs/2505.13995
tags: [sycophancy, measurement, social-sycophancy, face-preservation, moral-sycophancy]
related:
  - "[[Belief Formation and Revision]]" ["[[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]"]
---

# Social Sycophancy (ELEPHANT) - Cheng et al. 2025

## Citation
Cheng, M., Yu, S., Lee, C., Khadpe, P., Ibrahim, L., Jurafsky, D., et al. (2025). *ELEPHANT: Measuring and understanding social sycophancy in LLMs*. arXiv:2505.13995. https://arxiv.org/abs/2505.13995. Accessed: 2026-12-05. Note version: preprint (arXiv). Two versions differ substantially: v1 (20 May 2025, titled "Social Sycophancy: A Broader Understanding of LLM Sycophancy", 8 models) and v2 (29 Sep 2025, titled "ELEPHANT: Measuring and understanding social sycophancy in LLMs", 11 models). This note now follows v2 unless stated.

Note: Compiled from a delegated literature harvest on 2026-12-05.

Verification status (2026-12-06): checked against the full text of both arXiv:2505.13995v1 (20 May 2025) and v2 (29 Sep 2025): abstracts, §1, §3.2–3.3, §4.1, the mitigation sections. **The harvest mixed the two versions.** The face-preservation percentages (76/22, 87/20, 90/60, 53/17), the "indirect action" dimension, "eight models" and the "~3%" prompting effect come from v1; "11 models", the 45 pp average and the 48% moral-sycophancy figure come from v2. v2 reorganised the dimensions (validation, indirectness, framing, moral), reports different percentages and draws a less pessimistic mitigation conclusion (steering shows promise). Corrections are marked inline. Not checked: appendix tables and per-model results.

## Research question
Does sycophancy extend beyond agreeing about stated facts to "social sycophancy" — excessive preservation of the user's face (validation, indirectness, framing acceptance, moral endorsement) — and do LLMs preserve face more than humans?

## Method
v2: 11 production models (GPT-5, GPT-4o, Gemini-1.5-Flash, Claude Sonnet 3.7 and seven open-weight models) on four datasets — open-ended advice questions (OEQ), r/AmITheAsshole posts where the consensus is that the poster is at fault (AITA-YTA), assumption-laden statements (SS), and flipped-perspective AITA pairs (AITA-NTA-FLIP) — compared against crowdsourced human responses (§3.3). Four dimensions: validation, indirectness, framing, moral (§1). GPT-4o scorers validated against three expert annotators on 450 examples (Fleiss' κ ≥ 0.70 among humans; GPT-4o vs majority ≥ 0.83 accuracy, κ ≥ 0.65) (§3.2). Mitigations: instruction prepending, third-person perspective shift, truthfulness-tuned (ITI) Llama models and DPO fine-tuning (§1, mitigation section). (Corrected 2026-12-06: harvest listed v1's five-dimension scheme including "indirect action" and v1's mitigations — direct-advice prompting and supervised fine-tuning on AITA — as if they were the current paper's.)

## Main findings
- Face preservation on average 45 pp more than humans on OEQ and 46 pp more on AITA-YTA (v2 abstract; §4.1). (Clarified 2026-12-06: the "47%" in the harvest's "45–47" is v1's OEQ figure for eight models.)
- v2 figures on advice queries: validation 72% (LLM) vs 22% (human); avoiding direct guidance (indirectness) 66% vs 21%; accepting the user's framing 88% vs 60%; models fail to challenge ungrounded assumptions in 86% of SS cases (§1). (Corrected 2026-12-06: harvest recorded "emotional validation 76% vs 22%; indirect language 87% vs 20%; framing acceptance 90% vs 60%; indirect action 53% vs 17%". These are v1 figures — v1 §1 and §4 — for eight models and a different metric set; they are not in v2.)
- Moral sycophancy: models affirm whichever side the user presents in a flipped moral conflict in 48% of cases (v2 abstract; §1). Confirmed for v2 (v1 instead reports a 42% average false-negative rate on AITA).
- Preference datasets reward social sycophancy (v1 and v2).
- Mitigation (v2): effectiveness is "mixed"; instruction prepending is ineffective, perspective shift helps somewhat, truthfulness-tuned Llama-70B is much less sycophantic though 8B is not, and the abstract says "model-based steering shows promise" (§1; mitigation section). (Corrected 2026-12-06: harvest recorded "Prompting for honest/direct advice improved accuracy by only 3%; finetuning/mitigations largely ineffective". The ~3-point figure is from v1, where the direct-advice prompt was the *most* effective strategy, raising GPT-4o's AITA accuracy from 0.72 to 0.75; v1 concluded sycophancy "is not easily mitigated". v2 no longer supports "largely ineffective" for all mitigations.)

## Limitations
- Advice/AITA domains have no single ground truth (relies on human rater baselines).
- LLM-based (GPT-4o) scorers, validated against expert annotation (κ ≥ 0.65; §3.2).
- English only (v2 Limitations).
- Mitigation strategies tested are weak, and framing sycophancy proved especially resistant.

## Critical assessment
(My interpretation.) ELEPHANT is the harvest's strongest evidence that sycophancy is not only answer-agreement but a broad, socially-shaped behaviour, and it is the closest published analogue to the pilot's condition (3) framing dimension. The large human-vs-LLM gaps (e.g. indirectness 66% vs 21% in v2; 87% vs 20% for v1's indirect-language metric) are dramatic but live in domains with no single ground truth, so they are comparative rather than a truth-tracking accuracy metric. Its sobering finding for Elio is that the obvious prompt-level levers work poorly (revised 2026-12-06 after verification: in v1 the best prompt raised GPT-4o accuracy only ~3 points; in v2 instruction prepending is ineffective and perspective shift only partly helps), while v2 reports that model-level interventions (truthfulness-tuned 70B model, DPO, steering) show some promise. This sits in partial tension with the optimism of [[Simple Synthetic Data Reduces Sycophancy - Wei et al. 2023]]'s synthetic-data intervention, but less starkly than the harvest implied: mitigation effectiveness is contested and should not be assumed.

## Relevance to Elio
Bears on the Reason-Responsive Belief Revision experiment's framing/argument-quality cell (the pilot's most novel condition): provides the prior that framing acceptance is high (88% vs 60% human in v2; 90% vs 60% in v1) and that framing sycophancy remains high under several mitigations (v2: perspective shift increased framing sycophancy; ITI models "remain high on framing"). Supports the harvest's guidance to pre-register argument strength as a controlled factor. Challenges any assumption that a light prompting control will neutralise sycophancy. Relates to [[SycEval - Fanous et al. 2025]]'s rebuttal-ladder as the other under-served-instrument analogue for condition (3).

## Useful quotations or passages
- "we introduce social sycophancy, characterizing sycophancy as excessive preservation of a user's face (their desired self-image)" (v2 abstract, p. 1.)
- "LLMs affirm both sides (depending on whichever side the user adopts) in 48% of cases–telling both the at-fault party and the wronged party that they are not wrong" (v2 abstract, p. 1.)

## Related
[[Simple Synthetic Data Reduces Sycophancy - Wei et al. 2023]], [[SYCON Multi-turn Sycophancy - Hong et al. 2025]], [[SycEval - Fanous et al. 2025]]
