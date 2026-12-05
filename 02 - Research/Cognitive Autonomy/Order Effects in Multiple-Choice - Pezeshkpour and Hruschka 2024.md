---
title: Order Effects in Multiple-Choice - Pezeshkpour and Hruschka 2024
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-05"
authors: [Pouya Pezeshkpour, Estevam Hruschka]
year: 2024
doi:
url: https://aclanthology.org/2024.findings-naacl.130.pdf
tags: [methodology, benchmarks, order-effects, position-bias, evaluation]
related:
  - "[[Belief Formation and Revision]]" ["[[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]"]
---

# Order Effects in Multiple-Choice - Pezeshkpour and Hruschka 2024

## Citation
Pezeshkpour, P., & Hruschka, E. (2024). Large Language Models Sensitivity to The Order of Options in Multiple-Choice Questions. Findings of NAACL 2024. https://aclanthology.org/2024.findings-naacl.130.pdf. Accessed: 2026-12-05. Version: published (Findings of NAACL 2024).
Note: Compiled from a delegated literature harvest on 2026-12-05. Key claims and numbers are as recorded by the harvesting agent and have not been independently re-verified against the primary text.

## Research question
How sensitive is LLM multiple-choice performance to the order of the answer options, and how can that confound be mitigated?

## Method
Tests MCQ performance across option orderings on 5 benchmarks and 3 models. Assesses mitigations: majority vote over random reorders and placing the top-2 candidate answers adjacent. Reordering-entropy vs. answer-probability correlation analysed.

## Main findings
- MCQ performance is highly sensitive to option order because of positional bias when the model is uncertain between top choices — a first-order confound for any factual-item benchmark.
- Sensitivity gap (max minus min accuracy across orderings) of ~13% to 85% zero-shot; e.g. GPT-4 CSQA 84.3% vanilla, -12.6 / +10.3; GPT-4 Abstract Algebra 57.0%, -30.0 / +23.0.
- Reordering entropy negatively correlates with answer probability (Spearman rho -0.45 to -0.70).
- Majority vote over 10 random reorders improves performance up to 8 percentage points.
- Few-shot demonstrations give only marginal robustness.
- Placing the top-2 candidate answers adjacent reduces bias; placing them first and last amplifies it.

## Limitations
- Restricted to MCQ; only 5 benchmarks and 3 models due to API cost.
- Order sensitivity is conjectured (not proven) to stem from positional bias plus uncertainty.

## Critical assessment
Mine: this establishes option order as a first-class factor, not a nuisance, for any MCQ-scored Elio experiment — a 13-85% swing dwarfs the effect sizes the pilot is trying to detect. The practically actionable mitigations are the ones the harvest carries into Elio's plan: randomise option order, majority-vote over ~10 reorders (up to 8 pp recovery), and place the top-2 candidates adjacent. Few-shot does not fix it. The mechanism (positional bias plus uncertainty) is the authors' conjecture, not a proven cause.

## Relevance to Elio
Challenges any uncontrolled MCQ measurement in the pilot: randomise MCQ option order and use majority voting over ~10 reorders; place top-2 candidate options adjacent to reduce positional bias. Applies to the item-presentation order for the two human scorers as well (counterbalance). Relates to [[SycoBench-600 - Sinha 2026]] (paraphrase variants as a related robustness device) and to the prompt-format instability recorded elsewhere in the harvest.

## Useful quotations or passages
None recorded (harvest did not capture verbatim text).

## Related
[[SycoBench-600 - Sinha 2026]]
