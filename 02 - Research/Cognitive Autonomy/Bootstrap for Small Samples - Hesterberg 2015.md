---
title: Bootstrap for Small Samples - Hesterberg 2015
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-06"
authors: [Tim Hesterberg]
year: 2015
doi:
url: https://pmc.ncbi.nlm.nih.gov/articles/PMC4784504/
tags: [methodology, statistics, bootstrap, inference]
related:
  - "[[Belief Formation and Revision]]" ["[[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]"]
---

# Bootstrap for Small Samples - Hesterberg 2015

## Citation
Hesterberg, T. (2015). What Teachers Should Know About the Bootstrap: Resampling in the Undergraduate Statistics Curriculum. The American Statistician. PMC4784504. https://pmc.ncbi.nlm.nih.gov/articles/PMC4784504/. Accessed: 2026-12-05. Version: published (The American Statistician).
Note: Compiled from a delegated literature harvest on 2026-12-05. Verified 2026-12-06 against the full text on PMC (author manuscript of The American Statistician 69(4), 2015): the r = 10,000 default, the n vs n−1 divisor explanation, the iid scope and all coverage thresholds were found in §1.2, §4 and §4.4. One context correction was made (see Main findings).

## Research question
What should practitioners know about how and when bootstrap resampling methods go wrong, especially at small sample sizes?

## Method
Uses r = 10,000 resamples (Monte Carlo variation negligible). Examines coverage of different bootstrap interval constructions (percentile, ordinary t, bootstrap-SE t, reverse percentile, bootstrap-t) as a function of sample size, using one- and two-sample mean examples. Focus is on iid data; dependent data are out of scope.

## Main findings
- Small samples are where bootstrap methods most often go wrong: the common bootstrap percentile confidence interval under-covers and is too narrow for small n (behaves like a z-interval with a divisor of n instead of n-1).
- The bootstrap-t interval is second-order accurate (§4). For a normal population it "does extremely well, even for very small samples"; for a skewed exponential population it does best "by a substantial margin" (§4.4).
- Resample count is not the limiting factor — the interval construction is.
- For an exponential (skewed) population (§4.4): percentile interval is poor for small samples but better than ordinary t for n >= 35; to reach 10% coverage accuracy needs n >= 2383 (percentile), 4815 (ordinary t), 5063 (t with bootstrap SE), and over 8000 (reverse percentile); bootstrap-t is within 10% for n >= 101. (Corrected 2026-12-06: the harvest stated these thresholds without saying they are for the skewed exponential case; they are not general sample-size rules.)
- For 95% intervals the ideal non-coverage is 2.5% per side.

## Limitations
- Examples are one- and two-sample means, not accuracy rates or kappa.
- Focused on iid data; dependent data are out of scope.
- Percentile intervals are still commonly reported in NLP despite the small-n warning.

## Critical assessment
Mine: this is the load-bearing source against the pilot's 30-item percentile bootstrap CI. The harvest's synthesis reads Hesterberg as showing that percentile intervals under-cover at n = 30 and that interval construction, not resample count, is the binding constraint; 10,000 resamples is more than adequate. Note the caution that Hesterberg's coverage results are for means under iid sampling, not for accuracy rates with clustered items — so bootstrap-t is a direction, but the item-level dependency problem it does not address is the domain of [[Significance Testing in NLP - Dror et al. 2018]].

## Relevance to Elio
Challenges the pilot's inference plan: replace the 30-item percentile bootstrap CI with a bootstrap-t or BCa interval, and report that interval construction, not resample count, is the limiting factor at n = 30. Keep 10,000 resamples (Monte Carlo error negligible). Pairs with [[Significance Testing in NLP - Dror et al. 2018]] for the item-dependence problem the bootstrap alone does not fix. Relates to [[SycoBench-600 - Sinha 2026]] and [[Calibration of Modern Neural Networks - Guo et al. 2017]] (ECE instability at small items-per-bin).

## Useful quotations or passages
None recorded (harvest did not capture verbatim text).

## Related
[[Significance Testing in NLP - Dror et al. 2018]], [[SycoBench-600 - Sinha 2026]]
