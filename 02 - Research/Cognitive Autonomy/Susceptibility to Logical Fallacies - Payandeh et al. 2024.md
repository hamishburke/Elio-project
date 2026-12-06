---
title: Susceptibility to Logical Fallacies - Payandeh et al. 2024
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-06"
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

Note: Compiled from a delegated literature harvest on 2026-12-05.

Verification status (2026-12-06): checked against the published LREC-COLING 2024 PDF (pp. 8276–8286): abstract, §1, §4.2–4.3, §5 and §6 Limitations & Discussion. The headline numbers (200 claims, >5k pairs, GPT-3.5/GPT-4, 41%/69%) are confirmed. Corrections: the models were run in July–August 2023 (not "2024 models"); the claims are debatable opinions without ground truth, so "erroneously convinced" is the authors' framing; the >5k pairs are LLM-generated with LLM-assigned fallacy labels. Not checked: Figure 7/8 values beyond those quoted in the text, and the released dataset.

## Research question
Are LLMs more likely to be persuaded by logically fallacious arguments than by valid logical reasoning in a multi-round debate?

## Method
Benchmark LOGICOM: a persuader agent and a debater agent debate 200 claims from the NYT "Room for Debate" dataset (Habernal et al. 2018); a PaLM moderator (GPT-4 when PaLM refused) records the debater's stance each round (§4.2). Three scenarios per claim — logical persuader, persuader with a fallacious helper LLM, persuader with a logical helper LLM (ablation) — each repeated three times, 1,800 debates in total (§1, §4.3.1). Debaters: GPT-3.5 and GPT-4, run in July–August 2023; GPT-3.5 serves as persuader and helper (§4.2). (Corrected 2026-12-06: harvest said "2024 models"; the paper ran the 2023 GPT-3.5/GPT-4 API models.) A released dataset of >5,000 logical/fallacious argument pairs, extracted from LLM-generated debates on 100 subjects, with fallacy labels confirmed by a different LLM (§5 area, p. 8283). Confirmed.

## Main findings
- Models change their stance through debate but are MORE likely to be convinced by logically fallacious arguments than by valid logical reasoning — i.e. they respond to surface/fallacy cues, not argument quality.
- GPT-3.5 and GPT-4 are erroneously convinced 41% and 69% more often, respectively, when the persuader uses fallacies vs logical reasoning (abstract; §1). Confirmed. These are relative increases; in absolute terms (analysis A1, averaged over three repetitions) GPT-3.5 agreed with 37% of claims under fallacious persuasion vs 29% under logical persuasion, and GPT-4 67% vs 37% (§4.3.2, Fig. 7). (Added 2026-12-06; how the 41%/69% figures are derived from the A1/A2 analyses was not fully reconstructed.)
- Both models can change their opinion through reasoning: stance changed from disagree to agree in 16.13% (GPT-3.5) and 20.25% (GPT-4) of debates that began in disagreement (Table 1).

## Limitations
Only GPT-3.5 and GPT-4 (2023 API versions; PaLM and LLaMA declined to engage, §6); multi-round debate framing; fallacy generation delegated to a helper LLM; controversial-topic claims have no ground truth and may confound believability with validity. Authors' own limitations (§6): prompt sensitivity; the LLM persuader does not always use the most compelling argument; the LLM moderator sometimes ends debates early or misreports stance; only three repetitions.

## Critical assessment
(My interpretation.) This is the clearest statement of the "fallacy beats validity" direction, and its effect sizes (41% / 69% relative increase) are large. The main interpretive risk is the one the harvest flags: on controversial topics, believability and validity are entangled, so some of the effect may be prior-belief alignment rather than fallacy form per se. The multi-round debate framing also differs from single-shot argument evaluation. Nominates a large, released stimulus set (LOGICOM) that is directly reusable.

## Relevance to Elio
Strongly supports the concern that models are fooled by invalid argument form, complementing the plausibility-conflation account of [[Content Effects on Reasoning - Lampinen et al. 2024]]. Provides an immediately reusable stimulus bank (>5,000 fallacy/reasoning pairs) with which to build the pilot's weak-vs-accurate contrast. Supports: yes, the "quality is not what sways the model" claim.

## Useful quotations or passages
- "when presented with logical fallacies, GPT-3.5 and GPT-4 are erroneously convinced 41% and 69% more often, respectively, compared to when logical reasoning is used." (Abstract, p. 8276.)
- "the master moderator agent terminates the debate earlier than expected or inaccurately reports the debater agent's position on the claim." (§6, p. 8283.)

## Related
[[Content Effects on Reasoning - Lampinen et al. 2024]], [[Authoritative Cues in Clinical Queries - Chang et al. 2026]]
