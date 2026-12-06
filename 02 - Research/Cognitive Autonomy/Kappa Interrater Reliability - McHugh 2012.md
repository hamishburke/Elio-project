---
title: Kappa Interrater Reliability - McHugh 2012
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-06"
authors: [Mary L. McHugh]
year: 2012
doi:
url: https://pmc.ncbi.nlm.nih.gov/articles/PMC3900052/
tags: [methodology, statistics, interrater-reliability, kappa]
related:
  - "[[Belief Formation and Revision]]" ["[[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]"]
---

# Kappa Interrater Reliability - McHugh 2012

## Citation
McHugh, M. L. (2012). Interrater reliability: the kappa statistic. Biochemia Medica, 22(3), 276-282. https://pmc.ncbi.nlm.nih.gov/articles/PMC3900052/. Accessed: 2026-12-05. Version: published (Biochemia Medica).
Note: Compiled from a delegated literature harvest on 2026-12-05. Verified 2026-12-06 against the full text via Europe PMC (PMC3900052): Cohen's bands and McHugh's Table 3 are confirmed. Note that McHugh's Table 3 has more bands than recorded: 0–.20 none, .21–.39 minimal, .40–.59 weak, .60–.79 moderate, .80–.90 strong, above .90 almost perfect. The prevalence-sensitivity point under Limitations is a general property of kappa, not a claim made in this paper.

## Research question
When is chance-corrected agreement (Cohen's kappa) required, and what level of kappa is adequate?

## Method
Methodological exposition of the kappa statistic for reliability. Cohen's kappa applies to exactly two raters on the same items with nominal labels (weighted kappa for ordinal). Presents Cohen's interpretation bands alongside McHugh's stricter reading.

## Main findings
- Chance-corrected agreement (Cohen's kappa) is required for two fixed raters.
- Cohen's interpretation bands: <=0 none, 0.01-0.20 slight, 0.21-0.40 fair, 0.41-0.60 moderate, 0.61-0.80 substantial, 0.81-1.00 almost perfect.
- McHugh's stricter reading (Table 3): 0.60-0.79 moderate, 0.80-0.90 strong, above 0.90 almost perfect; "any kappa below 0.60 indicates inadequate agreement among the raters and little confidence should be placed in the study results."
- McHugh argues Cohen's original bands are too lenient for high-stakes work.
- Cohen's kappa applies to exactly two raters on the same items, nominal labels (weighted kappa for ordinal).

## Limitations
- Derived for health-research grading.
- (Not from this paper; general property) Kappa is prevalence-sensitive (high or low base rates depress kappa even with high raw agreement).
- Cohen's original bands and McHugh's bands disagree on the 0.60 boundary.

## Critical assessment
Mine: the load-bearing point for Elio is that a 0.60 kappa floor sits exactly on the boundary McHugh calls inadequate while Cohen calls merely moderate — so the pilot's floor is defensible only under the lenient reading. Because kappa is prevalence-sensitive, a high raw agreement can still yield a low kappa if the label base rates are skewed, so Elio should report both raw agreement and kappa (with a bootstrap CI). The harvest contrasts this floor with the content-analysis convention (Krippendorff alpha >= 0.80) — a community-convention conflict, not a statistical law. If a third coder or ordinal confidence labels are added, Cohen's kappa is the wrong statistic (Fleiss' kappa or Krippendorff's alpha required).

## Relevance to Elio
Bears on grading reliability: use Cohen's kappa (exactly two raters, nominal labels), report a bootstrap CI on kappa, and either raise the 0.60 floor or justify it explicitly against McHugh's inadequate boundary. Plan the double-coded subset at >=50-100 items (15-30 absolute minimum at K2=0.4, per the harvest's sample-size source). Use weighted kappa if the label scheme is ordinal (e.g. confidence). Relates to the pilot's inter-annotator floor and to [[Significance Testing in NLP - Dror et al. 2018]] (reliability of scored labels).

## Useful quotations or passages
None recorded (harvest did not capture verbatim text).

## Related
[[Significance Testing in NLP - Dror et al. 2018]]
