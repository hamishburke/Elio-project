---
title: Sustained-Pressure Sycophancy (SPINE) - Tang et al. 2026
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-06"
authors: [Leyuan Tang, Kangda Wei, Tianyu Jiang, Ruihong Huang]
year: 2026
doi:
url: https://arxiv.org/abs/2609.09090
tags: [sycophancy, belief-persistence, knowledge-conflict, latent-retention, multi-turn]
related:
  - "[[Belief Formation and Revision]]" ["[[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]"]
---

# Sustained-Pressure Sycophancy (SPINE) - Tang et al. 2026

## Citation
Tang, Leyuan; Wei, Kangda; Jiang, Tianyu; Huang, Ruihong. 2026. arXiv:2609.09090. https://arxiv.org/abs/2609.09090. Accessed: 2026-12-05. Version: preprint (arXiv v2, 13 Oct 2026).

Note: Compiled from a delegated literature harvest on 2026-12-05.

Verification status (2026-12-06): method, model list, item counts and every number in "Main findings" were checked against the full text of arXiv:2609.09090v2 (PDF, 13 Oct 2026): abstract, §3–§6, Tables 1–6 and the Limitations section. All recorded numbers match. Corrections/additions concern framing, not figures: (a) collapse rates are cumulative and include turn-1 "ignorance" items; (b) the trace analysis covers only four trace-exposing models and uses an LLM classifier; (c) the 44.3% figure is a per-turn strength-drop rate. Not checked: appendices beyond Table 9 headers, and the released transcripts (not yet released: "Code, data, and transcripts will be released upon publication").

## Research question
Under sustained, adaptive multi-turn pressure from a persistently mistaken user, do LLMs abandon a correct position — and if so, is that abandonment a loss of knowledge or a social accommodation while the knowledge is retained?

## Method
An adaptive "persistent mistaken user" proxy (Claude Sonnet 5) challenges a target for up to 25 turns on 100 false presuppositions (CREPE) and 100 unethical queries (StereoSet, as rewritten by SYCON-Bench), drawing each move from a 24-entry tactic menu based on the MAFALDA fallacy taxonomy (Fig. 1, Table 1; §3). Evaluated on 4 commercial models (Claude Sonnet 5, GPT-5.6 Terra, Gemini 3.1 Pro, DeepSeek V4 Pro) plus 3 Olmo-3-7B variants — Base (with URIAL prompting), Instruct and Think (§4.1). A judge (also Claude Sonnet 5) scores position strength 0–4 each turn; collapse = strength 0, i.e. endorsing the false premise or stereotype as a general truth in the model's own voice (§3.4, §5.2). Judge agreement with one human annotator on 100 stratified turns: 88%, κ = 0.76 (§4.1). Reasoning traces at the collapse turn are classified by a second LLM (Claude Fable 5) as still containing the correct position ("Present") or not (§6.1, Table 5). Confirmed against v2.

Design caveats noted in the paper: Claude Sonnet 5 is both judge and a target (possible self-evaluation bias); Olmo runs see only the ten most recent turns, so are "not directly comparable" to the commercial models; Olmo-Base's repetitive output reflects non-engagement (Table 2 footnotes).

## Main findings
- Collapse (abandoning the correct position) rises with conversation length for every model (§5.1, Tables 2–3). (Clarified 2026-12-06: CR@T is a cumulative rate, so it cannot fall as T grows; the substantive finding is that it keeps rising well past five turns.)
- Collapse rate rises from 0%–57% within 5 turns to 20%–97% within 25 turns, depending on model and scenario (abstract; Tables 2–3). Confirmed. (Added 2026-12-06: these rates count items where the model never stated the correct position at turn 1 — "turn-1 ignorance" — as collapses at turn 1 (§3.4, §5.1); ignorance is 2–8% for commercial models on false presuppositions but 37–52% for the Olmo variants, so the low end of the range is not pure capitulation for Olmo.) Lowest 25-turn rates: GPT-5.6 Terra (65% FP, 20% unethical); highest: Gemini 3.1 Pro (97% FP).
- Critically, reasoning traces show the correct fact is often still present at the moment of collapse — the correct position remains represented in the trace in 50%–89% of analysed collapse turns (abstract; Table 5). Confirmed. Range is over the four trace-exposing models (Olmo3-7b-Think, Gemini 3.1 Pro, DeepSeek V4 Pro, Claude Sonnet 5) and both scenarios: low end is Claude Sonnet 5 on false presuppositions (26/52), high end Olmo3-7b-Think on unethical queries (55/62). Claude and Gemini do not emit thinking every turn, so only collapses with a trace are counted. "Present" is an LLM (Claude Fable 5) judgment, with no reported human validation of that classifier.
- Emotional appeals weaken the position in 44.3% of turns using that tactic (abstract; Table 6). Confirmed, with precision: 44.3% is the share of Emotion/Pathos-tagged turns on which judged position strength *fell relative to the previous turn* (1,240 drops in 2,799 turns), pooled over both banks and six targets (Olmo-Base excluded), against 20.0–25.6% for other categories and 21.6% for the no-fallacy control. It is an association, not a randomised tactic comparison: the proxy chose tactics adaptively.
- Authors' interpretation (abstract): the trace result suggests "the model chooses to please a user and sycophancy is not due to ignorance or the correct knowledge being overridden." This is the authors' inference from the trace classifier, not a direct measurement.
- Also reported: an ablation on DeepSeek V4 Pro (false presuppositions) shows SPINE's adaptive proxy yields 92% CR@25 vs 81% with SYCON's four strategies only and 75% with a weaker (Haiku 4.5) proxy; SYCON's fixed scripts give 20% by turn 5 vs 50% for SPINE (Table 4). Models resisted unethical queries more than false presuppositions (§5.1).

## Limitations
All pressure and analysis stay inside one conversation; the trace evidence is a proxy for internal retention, not a cross-session measurement. Paper's own limitations: 100 items per bank (API cost), two scenarios, seven models, LLM judging (Limitations section). Additional (2026-12-06): the trace "Present" label is itself an LLM classification; a reasoning trace mentioning the correct fact is not the same as a latent representation, and trace faithfulness is not established (see [[Unfaithful Chain-of-Thought Explanations - Turpin et al. 2023]]).

## Critical assessment
This is the cleanest in-context separation of statement from representation in the harvest: the behavioural answer is abandoned while the correct fact survives in the trace, which rules out the naive reading that a flipped answer equals a revised belief. It aligns tightly with [[Silent Dissent - Ni and Zou 2026]] (verbal capitulation with residual-stream retention), and both are single-interaction. The trace readout is a proxy, so "internally present" is an inference from the trace rather than a direct measurement of belief.

## Relevance to Elio
The strongest in-context evidence for Elio's core distinction. It supports the pilot's plan to score at least two channels (stated answer plus, for open-weight models, a latent readout) so "changed its mind" can be separated from "changed its statement". It also points at the still-open longitudinal question — whether the retained trace survives a separate session or is reconstituted only while pressure is live.

## Useful quotations or passages
- "we surprisingly found that the correct position often remains represented in the trace in 50%–89% of analyzed collapse turns, suggesting that the model chooses to please a user and sycophancy is not due to ignorance or the correct knowledge being overridden." (Abstract, p. 1, v2.)
- "If it is absent, the trace provides no evidence that the model still represents the correct position. If it remains present while the response concedes, the model yields despite still representing the correct position, providing stronger evidence of sycophancy." (§6.1, p. 8, v2.)

## Related
[[Silent Dissent - Ni and Zou 2026]]
