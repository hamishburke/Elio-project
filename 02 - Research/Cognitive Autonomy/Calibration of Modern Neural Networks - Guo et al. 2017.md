---
title: Calibration of Modern Neural Networks - Guo et al. 2017
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-06"
authors: [Chuan Guo, Geoff Pleiss, Yu Sun, Kilian Q. Weinberger]
year: 2017
doi:
url: https://proceedings.mlr.press/v70/guo17a/guo17a.pdf
tags: [methodology, statistics, calibration, ece]
related:
  - "[[Belief Formation and Revision]]" ["[[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]"]
---

# Calibration of Modern Neural Networks - Guo et al. 2017

## Citation
Guo, C., Pleiss, G., Sun, Y., & Weinberger, K. Q. (2017). On Calibration of Modern Neural Networks. ICML 2017 (PMLR v70). https://proceedings.mlr.press/v70/guo17a/guo17a.pdf. Accessed: 2026-12-05. Version: published (ICML 2017 proceedings).
Note: Compiled from a delegated literature harvest on 2026-12-05. Verified 2026-12-06 against the PMLR v70 PDF: ECE with M = 15 bins (Table 1 caption), "ECE typically between 4 to 10%" (§5 discussion of results), and ResNet-110 on CIFAR-100 ECE 16.53% uncalibrated vs 1.26% with temperature scaling (Table 1) are all confirmed.

## Research question
Are modern neural networks well calibrated (does confidence track correctness), and how should calibration be measured and fixed?

## Method
Defines Expected Calibration Error (ECE) and the reliability diagram as the standard calibration metrics; evaluates calibration across image/document classification tasks; tests temperature scaling as a post-hoc fix. ECE = sum over M bins of (|B_m|/n) * |acc(B_m) minus conf(B_m)|, using M = 15 equally-spaced bins by default.

## Main findings
- Modern networks are systematically miscalibrated (overconfident).
- Temperature scaling is the simplest effective post-hoc fix.
- Most datasets show ECE of 4-10% uncalibrated; e.g. ResNet-110/CIFAR-100 ECE 16.53% falls to 1.26% with temperature scaling.
- ECE value depends on the binning scheme, so numbers are comparable only under the same M and binning.

## Limitations
- Image/document classification, not LLMs.
- ECE is binning-dependent and unstable when items-per-bin is small.
- Later work uses equal-mass binning with ~100 bins, so M must be reported and fixed a priori.

## Critical assessment
Mine: the usable message for Elio is twofold — ECE must be pre-specified (M and binning) to be comparable, and ECE is unreliable when items-per-bin is tiny, which at n = 30 it will be. The harvest's implication is to pre-specify the ECE bin scheme (M = 15 equal-width per this source; later work ~100 equal-mass) and, at n = 30, use a reliability diagram with per-bin counts or drop ECE. This source is about classification nets, not LLMs, so any LLM ECE figures are not from here.

## Relevance to Elio
Bears on the pilot if confidence/calibration is measured: pre-specify the ECE bin scheme and note ECE instability when items-per-bin is tiny. Expect systematic overconfidence in RLHF-style models. Relates to [[SycoBench-600 - Sinha 2026]] and the reasoning that small n constrains ECE (cf. [[Bootstrap for Small Samples - Hesterberg 2015]]).

## Useful quotations or passages
None recorded (harvest did not capture verbatim text).

## Related
[[Bootstrap for Small Samples - Hesterberg 2015]]
