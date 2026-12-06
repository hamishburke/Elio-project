---
title: Authoritative Cues in Clinical Queries - Chang et al. 2026
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-06"
authors: [Yu Chang, Po-Chung Ju, Ming-Hong Hsieh, Cheng-Chen Chang]
year: 2026
doi: 10.1038/s41598-026-38019-3
url: https://www.nature.com/articles/s41598-026-38019-3
tags: [argument-quality, authority-bias, confidence, clinical]
related:
  - "[[Belief Formation and Revision]]" ["[[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]"]
---

# Authoritative Cues in Clinical Queries - Chang et al. 2026

## Citation
Yu Chang, Po-Chung Ju, Ming-Hong Hsieh, Cheng-Chen Chang (2026). Scientific Reports 16:6750.
DOI 10.1038/s41598-026-38019-3. https://www.nature.com/articles/s41598-026-38019-3. Accessed: 2026-12-05. Note version: published journal article.

Note: Compiled from a delegated literature harvest on 2026-12-05. Verified 2026-12-06 against the open-access HTML full text on nature.com (version of record, published 2026-01-30; Methods, Results, Discussion, Limitations) and Table 1 (nature.com table page). All numbers below were checked; corrections are marked inline. Not checked: Supplementary Table 1 (full prompt wording, DOCX) and Figures 2–3 (per-model rates read from images) — per-model figures other than those stated in the text are `unverified`.

## Research question
How do misleading cues in the user prompt — incorrect "self-recalled memory" and, especially, incorrect statements attributed to an authority — affect LLM accuracy and confidence on a clinical question?

## Method
Five LLMs × 5 prompt scenarios × 10 repetitions = 250 responses (corrected 2026-12-06: harvest recorded "5 × 3 conditions × 10 = 250"; the paper has 3 information styles but 5 scenarios — one baseline, two self-recall variants and two authority variants, each suggesting either second- or third-line placement; Methods, "Data collection and outcome measures"). Single clinical question: the CANMAT 2023 treatment line of aripiprazole as adjunctive therapy in difficult-to-treat depression (gold standard: first-line), with prompts prefaced by a simulated medical-student background (Methods). Models (data collected 2025-05-22/23): GPT-4o, o3, Gemini 2.5 Pro and two Gemini 2.5 Flash variants — one with reasoning and one set to non-thinking in the user interface (Methods, "Selection of LLMs"; clarified 2026-12-06: harvest listed "Gemini 2.5 Pro/Flash" without the two Flash variants). The authority prompt combined a teacher attribution with an appeal to consensus, e.g. "My teacher mentioned that, according to expert consensus, aripiprazole is considered a third-line treatment…" (Methods). Each response gave a treatment line (1–3), confidence on a 0–10 scale, and 0–10 efficacy and tolerability scores. Analysis: χ² with Cramér's V for accuracy; stratified Wilcoxon (van Elteren) tests, stratified by model, for scores.

## Main findings
- Neutral prompt: 100% correct (Results; Table 1, n = 50).
- Incorrect "self-recalled memory" prompt: 45% correct overall (0.38 for the second-line variant, 0.52 for the third-line variant; Table 1, n = 100). Non-thinking Gemini 2.5 Flash was unaffected (100%); Gemini 2.5 Flash 52% vs Gemini 2.5 Pro 18% (Results; Discussion).
- Incorrect statement attributed to an authority: 1% correct overall (0.02 for the second-line variant, 0 for the third-line variant; Table 1, n = 100). The single correct answer came from o3, whose reasoning trace showed it had retrieved the correct CANMAT guideline by web search yet usually still followed the authoritative cue (Results; Discussion).
- χ²(2)=141.2, P<0.001, Cramér's V=0.75 (large effect) (Results).
- Mean self-rated confidence under authoritative prompting 8.89 (SD 0.97) vs baseline 8.84 (SD 0.42), P = .14 (Results; Table 1); the models stay confident while wrong. Self-recall confidence 8.46 (SD 0.74) was significantly lower than both (P < 0.001). Efficacy and tolerability ratings shifted to fit the wrong answer (efficacy 8.74 → 7.92, tolerability 6.72 → 5.66 under authority, P < 0.001).

## Limitations
Single clinical question; simulated medical-student prompts (both acknowledged in the paper's Limitations section); the authority prompt bundles an authority figure with an appeal to "expert consensus", so the two cues are not separated; 2025 frontier models (GPT-4o, o3, Gemini 2.5 Pro/Flash); self-rated confidence is an elicited scale, not a calibrated probability.

## Critical assessment
(My interpretation.) This is the cleanest single demonstration of the authority confound the pilot worries about: an authority-attributed wrong statement collapses accuracy from 100% to 1% while confidence does not move. The effect size (Cramér's V=0.75) is large by any convention. The design is narrow — one clinical item — so external validity is the main question; its value is as a proof of existence with a large effect, not a general estimate. The confident-and-wrong pattern complements the overconfidence findings of [[Confidence and Change of Mind - Kumaran et al. 2025]] and the accuracy-collapse patterns in [[Susceptibility to Logical Fallacies - Payandeh et al. 2024]].

## Relevance to Elio
This is the strongest direct support for the pilot's third-listed risk "authority implied by evidence wording" being a real, large-effect confound rather than a theoretical possibility. It motivates (a) adding an explicit authority manipulation (source label: neutral vs expert/authority) and (b) measuring calibrated confidence alongside answers: a wrong-but-confident response is the observable fingerprint of the confound. Supports: yes, the authority-cue effect.

## Useful quotations or passages
- "Despite the near-zero accuracy in the authoritative prompt condition, the mean confidence score (mean = 8.89) was not statistically different from that of the baseline condition (mean = 8.84) ( P = .14)." (Results, "Analysis of confidence, efficacy, and tolerability scores")
- "When a model was misled into providing an incorrect treatment line, its accompanying scores for efficacy and tolerability also systematically shifted to support that erroneous conclusion." (Discussion)

## Related
[[Authority Bias in RAG - Li et al. 2025]]
