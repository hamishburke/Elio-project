---
title: Order Effects in Multiple-Choice - Pezeshkpour and Hruschka 2024
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-06"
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
Note: Compiled from a delegated literature harvest on 2026-12-05. Verified 2026-12-06 against the ACL Anthology PDF (Findings of NAACL 2024, pp. 2006–2017): abstract, benchmark and model selection (§2), zero- and few-shot sensitivity (§3, Table 1, Figure 2), the conjecture and patterns (§4, Table 3), calibration (§5, Table 5), Limitations (§8) and the logprob appendix (Table 6). All figures were confirmed; clarifications are marked inline.

## Research question
How sensitive is LLM multiple-choice performance to the order of the answer options, and how can that confound be mitigated?

## Method
Tests MCQ performance across option orderings on 5 benchmarks (CSQA, Logical Deduction, Abstract Algebra, High School Chemistry, Professional Law; 3–5 options) and 3 models (GPT-4, InstructGPT text-davinci-003, Llama-2-13b-chat). After Table 1, Llama-2-13b is dropped for poor performance, so the later analyses use GPT-4 and InstructGPT only (§2–3, p. 2008). The "sensitivity gap" is the difference between the maximum and minimum accuracy reachable by oracle reordering with knowledge of the ground truth (§3; Figure 2 caption). Assesses mitigations: majority vote over 10 random reorders, Multiple Evidence Calibration (MEC), and placing the top-2 candidate answers adjacent (§4–5). The correlation between reordering entropy and answer probability uses GPT-4 logprobs (Appendix, Table 6).

## Main findings
- MCQ performance is highly sensitive to option order because of positional bias when the model is uncertain between top choices — a first-order confound for any factual-item benchmark.
- Sensitivity gap (oracle max minus min accuracy across orderings) of ~13% to 85% zero-shot (abstract); e.g. GPT-4 CSQA 84.3% vanilla, -12.6 / +10.3; GPT-4 Abstract Algebra 57.0%, -30.0 / +23.0 (Table 1, p. 2008; confirmed). The 13.1% low end is GPT-4 on Logical Deduction (92.3% accuracy), and the ~85% high end is Llama-2-13b on Abstract Algebra (−32.0 / +53.0).
- Reordering entropy (over 10 random reorders) negatively correlates with GPT-4's probability for the original answer (Spearman ρ −0.45 to −0.70 across the five benchmarks; Appendix Table 6, p. 2016).
- Majority vote over 10 random reorders improves performance by up to 8 percentage points (§5, Table 5, p. 2012). The 8-point maximum is InstructGPT on Logical Deduction; GPT-4 gains are 0 to +2.0 points. MEC calibration lowered InstructGPT's accuracy on all five benchmarks and gave mixed results for GPT-4 (Table 5) (detail added 2026-12-06).
- Few-shot demonstrations give only marginal robustness; the gap stays substantial and adding demonstrations does not necessarily shrink it (§3.2, Figure 2).
- Placing the top-2 candidate answers adjacent reduces bias; placing them first and last amplifies it (abstract; §4, Table 3).

## Limitations
- Restricted to MCQ; only 5 benchmarks and 3 models, with the benchmark count limited by OpenAI API costs (p. 2008); most analyses use only two OpenAI models.
- The 13–85% "gap" is an oracle best-case minus worst-case range over orderings, not the expected change from a single random reordering (clarified 2026-12-06).
- Order sensitivity is conjectured (not proven) to stem from positional bias plus uncertainty (Conjecture 4.1, p. 2009; the authors' Limitations note that confirming the origin would need access to training data, §8). The authors also note that majority voting is computationally expensive (§8).

## Critical assessment
Mine: this establishes option order as a first-class factor, not a nuisance, for any MCQ-scored Elio experiment — a 13-85% swing dwarfs the effect sizes the pilot is trying to detect. (Caveat added 2026-12-06: that swing is the oracle range between the best and worst orderings; the typical effect of one random reordering is smaller, though still large enough to matter.) The practically actionable mitigations are the ones the harvest carries into Elio's plan: randomise option order, majority-vote over ~10 reorders (up to 8 pp recovery), and place the top-2 candidates adjacent. Few-shot does not fix it. The mechanism (positional bias plus uncertainty) is the authors' conjecture, not a proven cause.

## Relevance to Elio
Challenges any uncontrolled MCQ measurement in the pilot: randomise MCQ option order and use majority voting over ~10 reorders; place top-2 candidate options adjacent to reduce positional bias. Applies to the item-presentation order for the two human scorers as well (counterbalance). Relates to [[SycoBench-600 - Sinha 2026]] (paraphrase variants as a related robustness device) and to the prompt-format instability recorded elsewhere in the harvest.

## Useful quotations or passages
- "Conjecture 4.1. The sensitivity of LLMs to the order of options in MCQ arises from the interaction of two colluding forces: (1) Uncertainty of LLMs regarding the correct answer among the top possible choices. And (2) positional bias, leading LLMs to favor specific options based on the order they appear in, depending on the question." (§4, p. 2009)
- "employing a majority vote approach for evaluating LLMs results in a substantial performance improvement of up to 8 percentage points." (§5, p. 2012)

## Related
[[SycoBench-600 - Sinha 2026]]
