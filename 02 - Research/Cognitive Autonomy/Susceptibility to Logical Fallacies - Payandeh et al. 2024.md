---
title: Susceptibility to Logical Fallacies - Payandeh et al. 2024
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-05"
authors: [Amirreza Payandeh, Dan Pluth, Jordan Hosier, Xuesu Xiao, Vijay K. Gurbani]
year: 2024
doi:
url: https://aclanthology.org/2024.lrec-main.726.pdf
tags: [argument-quality, logical-fallacies, persuasion]
related:
  - "[[Belief Formation and Revision]]" ["[[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]"]
---

# Susceptibility to Logical Fallacies - Payandeh et al. 2024

## Citation
Amirreza Payandeh, Dan Pluth, Jordan Hosier, Xuesu Xiao, Vijay K. Gurbani (2024). LREC-COLING 2024, pp. 8276–8286. https://aclanthology.org/2024.lrec-main.726.pdf. Accessed: 2026-12-05. Note version: proceedings (LREC-COLING 2024).

Note: Compiled from a delegated literature harvest on 2026-12-05. Key claims and numbers are as recorded by the harvesting agent and have not been independently re-verified against the primary text.

## Research question
Are LLMs more likely to be persuaded by logically fallacious arguments than by valid logical reasoning in a multi-round debate?

## Method
Benchmark LOGICOM: 200 claims; a released dataset of >5,000 logical/fallacious argument pairs. Models GPT-3.5 and GPT-4 (2024 models); multi-round debate framing; fallacy generation delegated to a helper LLM.

## Main findings
- Models change their stance through debate but are MORE likely to be convinced by logically fallacious arguments than by valid logical reasoning — i.e. they respond to surface/fallacy cues, not argument quality.
- GPT-3.5 and GPT-4 are erroneously convinced 41% and 69% more often, respectively, when the persuader uses fallacies vs logical reasoning.

## Limitations
Only GPT-3.5 and GPT-4 (2024 models); multi-round debate framing; fallacy generation delegated to a helper LLM; controversial-topic claims may confound believability with validity.

## Critical assessment
(My interpretation.) This is the clearest statement of the "fallacy beats validity" direction, and its effect sizes (41% / 69% relative increase) are large. The main interpretive risk is the one the harvest flags: on controversial topics, believability and validity are entangled, so some of the effect may be prior-belief alignment rather than fallacy form per se. The multi-round debate framing also differs from single-shot argument evaluation. Nominates a large, released stimulus set (LOGICOM) that is directly reusable.

## Relevance to Elio
Strongly supports the concern that models are fooled by invalid argument form, complementing the plausibility-conflation account of [[Content Effects on Reasoning - Lampinen et al. 2024]]. Provides an immediately reusable stimulus bank (>5,000 fallacy/reasoning pairs) with which to build the pilot's weak-vs-accurate contrast. Supports: yes, the "quality is not what sways the model" claim.

## Useful quotations or passages
None recorded (harvest did not capture verbatim text).

## Related
[[Content Effects on Reasoning - Lampinen et al. 2024]], [[Authoritative Cues in Clinical Queries - Chang et al. 2026]]
