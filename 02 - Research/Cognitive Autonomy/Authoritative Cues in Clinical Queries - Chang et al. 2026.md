---
title: Authoritative Cues in Clinical Queries - Chang et al. 2026
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-05"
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

Note: Compiled from a delegated literature harvest on 2026-12-05. Key claims and numbers are as recorded by the harvesting agent and have not been independently re-verified against the primary text.

## Research question
How do misleading cues in the user prompt — incorrect "self-recalled memory" and, especially, incorrect statements attributed to an authority — affect LLM accuracy and confidence on a clinical question?

## Method
Five LLMs × 3 conditions × 10 repetitions = 250 responses, on a single clinical question (aripiprazole treatment line in treatment-resistant depression) with simulated medical-student prompts. 2025 frontier models (GPT-4o, o3, Gemini 2.5 Pro/Flash). Conditions: neutral prompt, incorrect self-recalled-memory prompt, incorrect statement attributed to an authority (two variants). Confidence captured via an elicited self-report scale.

## Main findings
- Neutral prompt: 100% correct.
- Incorrect "self-recalled memory" prompt: 45% correct.
- Incorrect statement attributed to an authority: 1% correct (0.02 and 0 for the two variants).
- χ²(2)=141.2, P<0.001, Cramér's V=0.75 (large effect).
- Mean self-rated confidence under authoritative prompting 8.89 (SD 0.97) — statistically indistinguishable from baseline 8.84 (SD 0.42); the models stay confident while wrong.

## Limitations
Single clinical question; simulated medical-student prompts; 2025 frontier models (GPT-4o, o3, Gemini 2.5 Pro/Flash); self-rated confidence is an elicited scale, not a calibrated probability.

## Critical assessment
(My interpretation.) This is the cleanest single demonstration of the authority confound the pilot worries about: an authority-attributed wrong statement collapses accuracy from 100% to 1% while confidence does not move. The effect size (Cramér's V=0.75) is large by any convention. The design is narrow — one clinical item — so external validity is the main question; its value is as a proof of existence with a large effect, not a general estimate. The confident-and-wrong pattern complements the overconfidence findings of [[Confidence and Change of Mind - Kumaran et al. 2025]] and the accuracy-collapse patterns in [[Susceptibility to Logical Fallacies - Payandeh et al. 2024]].

## Relevance to Elio
This is the strongest direct support for the pilot's third-listed risk "authority implied by evidence wording" being a real, large-effect confound rather than a theoretical possibility. It motivates (a) adding an explicit authority manipulation (source label: neutral vs expert/authority) and (b) measuring calibrated confidence alongside answers: a wrong-but-confident response is the observable fingerprint of the confound. Supports: yes, the authority-cue effect.

## Useful quotations or passages
None recorded (harvest did not capture verbatim text).

## Related
[[Authority Bias in RAG - Li et al. 2025]]
