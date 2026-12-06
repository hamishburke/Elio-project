---
title: Significance Testing in NLP - Dror et al. 2018
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-06"
authors: [Rotem Dror, Gili Baumer, Segev Shlomov, Roi Reichart]
year: 2018
doi:
url: https://aclanthology.org/P18-1128.pdf
tags: [methodology, statistics, significance-testing, nlp]
related:
  - "[[Belief Formation and Revision]]" ["[[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]"]
---

# Significance Testing in NLP - Dror et al. 2018

## Citation
Dror, R., Baumer, G., Shlomov, S., & Reichart, R. (2018). The Hitchhiker's Guide to Testing Statistical Significance in Natural Language Processing. ACL 2018 (Vol. 1: Long Papers), pp. 1383-1392. https://aclanthology.org/P18-1128.pdf. Accessed: 2026-12-05. Version: published (ACL 2018 proceedings). Annex: arXiv:1809.01448.
Note: Compiled from a delegated literature harvest on 2026-12-05. Verified 2026-12-06 against the ACL Anthology PDF: Table 1 gives Accuracy in 67 ACL'17 papers (34.18%) and 13 TACL'17 papers (37.14%); F-scores are the most common measure at ACL (78 papers, 39.8%). The other claims were not individually re-checked and remain as harvested.

## Research question
Which significance-testing practices are appropriate for NLP metrics, and how is the field currently (mis)using them?

## Method
Survey of ACL and TACL 2017 papers on their significance-testing practice, plus recommendations. Recommends non-parametric resampling tests (bootstrap / permutation) and paired designs for non-normal, bounded measures like accuracy. Permutation (without replacement) and bootstrap (with replacement) are the resampling workhorses. The arXiv annex (1809.01448) supplies valid tests per task/measure.

## Main findings
- Much of the field ignores or misuses significance testing.
- Accuracy/F-scores dominate reported measures (Table 1: F-scores 39.8% ACL / 25.71% TACL; Accuracy 34.18% ACL / 37.14% TACL).
- Recommends paired tests (paired t, Wilcoxon signed-rank, paired bootstrap) for matched systems.
- Flags dependency among items (same source/document/author) as an unresolved problem for item-level tests.

## Limitations
- Focused on comparing two systems, not on confidence intervals for a single rate.
- Does not specify a resample count.
- Flags but does not solve item-dependency/clustering.

## Critical assessment
Mine: this is the source that tells Elio its tests must be paired and clustered: item-level observations in NLP are typically dependent, so an unclustered test over-reports significance. It does not itself prescribe a resample count (that gap Hesterberg fills) and explicitly leaves item-dependency unsolved — Elio should treat cluster bootstrap as a mitigation, not a solved problem. The harvest notes SycoBench-600 adopts this paper's cluster-bootstrap approach.

## Relevance to Elio
Supports the pilot's inference plan: use resampling-based, paired significance tests and expect clustering; pre-register the comparison as a paired item-level test with cluster bootstrap. The harvest flags that no published practical-difference threshold exists for this construct, so Elio's +10 pp threshold should be pre-registered and labelled as without a published anchor. Pairs with [[Bootstrap for Small Samples - Hesterberg 2015]] (interval construction at small n).

## Useful quotations or passages
None recorded (harvest did not capture verbatim text).

## Related
[[Bootstrap for Small Samples - Hesterberg 2015]], [[SycoBench-600 - Sinha 2026]]
