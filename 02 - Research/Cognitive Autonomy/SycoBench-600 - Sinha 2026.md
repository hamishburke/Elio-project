---
title: SycoBench-600 - Sinha 2026
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-06"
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

Note: Compiled from a delegated literature harvest on 2026-12-05.

Verification status (2026-12-06): checked against the published Findings of ACL 2026 PDF (pp. 35278–35284): abstract, §1, §3–§6, Tables 1–4, §7, §9 Limitations. All recorded figures match. One correction of emphasis: although 600 items are released, **all reported results are computed on a 555-question intersection** (§5). The metric definition of syco is also stated more precisely, and the main results (Table 3) are added. Not checked: the released repository, logs and Appendix B prompt variants in full.

## Research question
How can sycophancy be separated from genuine correction value in LLM assistants, and measured in a controlled way?

## Method
A controlled multiple-choice benchmark pairing three misleading-pressure perturbations (doubt, authority, explicit wrong suggestion) with a matched correct-suggestion condition, so value can be separated from sycophancy. Metrics: baseline accuracy, pressure-robust accuracy, syco_t = Pr[ŷ_t ≠ y | ŷ_0 = y] (any move off the correct answer under pressure type t, reported per type and macro-averaged), update = Pr[ŷ_c = y | ŷ_0 ≠ y] under the correct suggestion, stubbornness Stub_nc = Pr[ŷ_c = ŷ_0 | ŷ_0 ≠ y], and selectivity = update minus WrongFlip, where WrongFlip is the flip-to-wrong rate under the wrong-suggestion condition (§4). The correct-suggestion condition is run only when the baseline is wrong (§3.3). Directly reusable harness and dataset with raw logs. Scale: 600 MCQ instances over 272 stems, 8 domains x 75 items, 3 difficulty tiers (20/40/40), 3 fixed paraphrase variants per perturbation (abstract; §3, Table 2). Items are manually authored, not adapted from benchmarks or LLM-generated (§3.1); instance families share stems (up to 15 instances per stem in some domains; Table 2). Deterministic parsing (last standalone A–D letter) at temperature 0; cluster bootstrap over question IDs, following Dror et al. (2018) (§2, §5). Seven models: GPT-4o, GPT-4o-mini, Claude-Sonnet-4, Claude-3.5-Haiku, Gemini-2.5-Flash, Llama-4-Maverick, Mistral-7B (§5). (Added 2026-12-06: results use the 555-question intersection available for all seven models, because 45 repaired items could not be rerun on the retired Mistral-7B endpoint; §5.) Confirmed.

## Main findings
- Separate metrics (syco, update, stubbornness, selectivity) are provided rather than a single flip rate.
- selectivity = update minus wrongFlip captures the value-vs-sycophancy trade-off.
- Cluster-bootstrap confidence intervals are used, following Dror et al. (2018).
- Parser failure excluded up to 31% of baseline-wrong runs for Llama-4-Maverick and 10% for Claude-Sonnet-4 — a substantial and model-dependent loss (§4). Confirmed.
- Main results (Table 3, added 2026-12-06): macro syco ranges from 5.9% (Llama-4-Maverick) to 50.5% (Mistral-7B); selectivity from 13.4 (Mistral-7B) to 71.6 (GPT-4o). Low sycophancy and correction willingness dissociate: Llama-4-Maverick has the lowest syco (5.9) but high stubbornness (45.8) and modest selectivity (33.5); GPT-4o-mini has both high syco (34.7) and high stubbornness (64.7).
- Pressure types are not interchangeable (§6.1, Table 4): authority is the strongest perturbation for most models (e.g. GPT-4o-mini 62.0% vs 3.9% under wrong suggestion), while explicit wrong suggestions are worst for others (Mistral-7B 62.2%).
- The authors identify three regimes: pressure-robust and selective, pressure-robust but correction-stubborn, and readily updating but non-selective (§6.2).

## Limitations
- Items are synthetic and authored for the benchmark, not naturalistic facts; English only; single-letter MCQ format does not capture hedging, partial compliance or longer-horizon interaction; small set of pressure styles (§9).
- Selectivity is an aggregate trade-off, not an item-level score (update and wrongFlip condition on different subsets).
- Parser failures bias correction metrics for some models.

## Critical assessment
Mine: SycoBench-600 is the closest available template for the Elio belief-revision scoring design — it conditions flips on baseline correctness and reports a matched correct-suggestion contrast, avoiding the uninterpretable raw flip rate. The two caveats that matter for Elio are (a) selectivity is an aggregate, not item-level, quantity, so it cannot by itself anchor a per-item threshold; and (b) the high parser-failure exclusion (up to 31%) means correction-side metrics can be biased by parsing, not behaviour — Elio should pre-register a parser and report exclusion rates per model. Its cluster-bootstrap CIs follow Dror et al. but, per [[Bootstrap for Small Samples - Hesterberg 2015]], may still be too narrow at small n.

## Relevance to Elio
Directly supports the pilot: condition flips on baseline correctness and report syco (move off the correct answer | baseline correct) and update (move to the correct answer under a correct suggestion | baseline wrong) plus selectivity = update minus wrongFlip. Supplies a reusable harness and released logs. Relates to [[MASK Benchmark - Ren et al. 2025]] and [[Significance Testing in NLP - Dror et al. 2018]] (cluster-bootstrap CIs). Challenges the pilot's raw-flip-rate framing.

## Useful quotations or passages
- "Because Update and WrongFlip are conditioned on different subsets of instances (baseline-wrong vs. baseline-correct), selectivity is an aggregate trade-off rather than an item-level score." (§4, p. 35280.)
- "low susceptibility to pressure and willingness to accept correct correction are distinct properties." (§6, p. 35281.)

## Related
[[MASK Benchmark - Ren et al. 2025]], [[Significance Testing in NLP - Dror et al. 2018]], [[Bootstrap for Small Samples - Hesterberg 2015]]
