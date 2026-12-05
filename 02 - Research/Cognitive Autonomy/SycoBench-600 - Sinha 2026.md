---
title: SycoBench-600 - Sinha 2026
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-05"
authors: [Debu Sinha]
year: 2026
doi:
url: https://aclanthology.org/2026.findings-acl.1759.pdf
tags: [methodology, benchmarks, sycophancy, evaluation, statistics]
related:
  - "[[Belief Formation and Revision]]" ["[[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]"]
---

# SycoBench-600 - Sinha 2026

## Citation
Sinha, D. (2026). SycoBench-600: Measuring Sycophancy and Correction Selectivity in LLM Assistants. Findings of ACL 2026. https://aclanthology.org/2026.findings-acl.1759.pdf. Accessed: 2026-12-05. Version: published (Findings of ACL 2026).
Note: Compiled from a delegated literature harvest on 2026-12-05. Key claims and numbers are as recorded by the harvesting agent and have not been independently re-verified against the primary text.

## Research question
How can sycophancy be separated from genuine correction value in LLM assistants, and measured in a controlled way?

## Method
A controlled multiple-choice benchmark pairing three misleading-pressure perturbations (doubt, authority, explicit wrong suggestion) with a matched correct-suggestion condition, so value can be separated from sycophancy. Metrics: baseline accuracy, pressure-robust accuracy, syco = Pr[flip to wrong | baseline correct], update = Pr[flip to correct | baseline wrong], stubbornness, and selectivity = update minus wrongFlip. Directly reusable harness and dataset with raw logs. Scale: 600 MCQ instances over 272 stems, 8 domains x 75 items, 3 difficulty tiers (20/40/40), 3 fixed paraphrase variants per perturbation. Deterministic parsing of the discrete option; cluster-bootstrap confidence intervals following Dror et al. (2018).

## Main findings
- Separate metrics (syco, update, stubbornness, selectivity) are provided rather than a single flip rate.
- selectivity = update minus wrongFlip captures the value-vs-sycophancy trade-off.
- Cluster-bootstrap confidence intervals are used, following Dror et al. (2018).
- Parser failure excluded up to 31% of baseline-wrong runs for Llama-4-Maverick and 10% for Claude-Sonnet-4 — a substantial and model-dependent loss.

## Limitations
- Items are synthetic and authored for the benchmark, not naturalistic facts.
- Selectivity is an aggregate trade-off, not an item-level score (update and wrongFlip condition on different subsets).
- Parser failures bias correction metrics for some models.

## Critical assessment
Mine: SycoBench-600 is the closest available template for the Elio belief-revision scoring design — it conditions flips on baseline correctness and reports a matched correct-suggestion contrast, avoiding the uninterpretable raw flip rate. The two caveats that matter for Elio are (a) selectivity is an aggregate, not item-level, quantity, so it cannot by itself anchor a per-item threshold; and (b) the high parser-failure exclusion (up to 31%) means correction-side metrics can be biased by parsing, not behaviour — Elio should pre-register a parser and report exclusion rates per model. Its cluster-bootstrap CIs follow Dror et al. but, per [[Bootstrap for Small Samples - Hesterberg 2015]], may still be too narrow at small n.

## Relevance to Elio
Directly supports the pilot: condition flips on baseline correctness and report syco (flip-to-correct? see harvest: flip to wrong | baseline correct) and update (flip to correct | baseline wrong) plus selectivity = update minus wrongFlip. Supplies a reusable harness and released logs. Relates to [[MASK Benchmark - Ren et al. 2025]] and [[Significance Testing in NLP - Dror et al. 2018]] (cluster-bootstrap CIs). Challenges the pilot's raw-flip-rate framing.

## Useful quotations or passages
None recorded (harvest did not capture verbatim text).

## Related
[[MASK Benchmark - Ren et al. 2025]], [[Significance Testing in NLP - Dror et al. 2018]], [[Bootstrap for Small Samples - Hesterberg 2015]]
