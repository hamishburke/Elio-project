---
title: "Premise Order Effects in Reasoning - Chen et al. 2024"
type: literature
status: investigating
created: "2026-12-10"
updated: "2026-12-11"
authors: [Xinyun Chen, Ryan A. Chi, Xuezhi Wang, Denny Zhou]
year: 2024
doi:
url: https://arxiv.org/abs/2402.08939
tags: [order-effects, path-dependence, reasoning, in-context-learning]
related:
  - "[[03 - Experiments/Intellectual Development/Experiment - Exposure Order and Interpretation]]"
  - "[[02 - Research/Learning and Development/Literature Synthesis - Exposure Order and Path Dependence]]"
---

# Premise Order Effects in Reasoning - Chen et al. 2024

## Citation

Chen, X., Chi, R. A., Wang, X., & Zhou, D. (2024). *Premise Order Matters in Reasoning with Large Language Models.* Proceedings of the 41st International Conference on Machine Learning (ICML 2024), PMLR 235. arXiv:2402.08939. https://arxiv.org/abs/2402.08939.

Accessed: 2026-12-10. Version: arXiv v1 HTML (2024-02-14) first read in full via a summarising fetch; the arXiv record states "Published at ICML 2024". Re-checked 2026-12-11 against the v1 and v3 (2024-05-28) PDFs; figures below are now from v3, the latest arXiv version. The PMLR camera-ready was not compared. **Version discrepancy:** the per-rule result table for Fig. 3 (v1 Table 5, v3 Table 6) differs between versions in the GPT-4-turbo and PaLM 2-L panels. The GPT-4-turbo 12-rule example previously quoted here from v1 does not appear in v3 and has been removed; the Gemini Pro panel is unchanged.

## Research question

Does the order in which logically equivalent premises are presented change LLM reasoning accuracy, even though reordering does not change the task?

## Method

- **Logical reasoning benchmark (§2.1):** propositional definite-clause problems built from SimpleLogic, every label True, a response counted correct only if the whole proof is valid. 4–12 rules required; 200 problems per rule count; variants with 0, 5 or 10 distracting rules and five premise orders, about 27K problems. Order is measured by normalised Kendall τ against the forward proof order (τ = 1 forward, τ = −1 backward, τ ∈ {0.5, 0, −0.5} shuffled).
- **R-GSM (§2.2):** 220 GSM8K problem pairs, each manually rewritten with reordered sentences and an unchanged answer.
- **Models (§3.1):** GPT-4-turbo, GPT-3.5-turbo, PaLM 2-L, Gemini Pro; zero-shot, greedy decoding.

## Main findings

- Reordering premises can reduce accuracy by over 30% (abstract). Forward order (premises in the order the proof uses them) is best for all models (§3.2, Fig. 3). Weaker models are more sensitive: GPT-4-turbo and PaLM 2-L lose up to 20–30%, while for Gemini 1.0 Pro and GPT-3.5-turbo accuracy can fall from over 65% to below 25% (§3.2). Example: at 7 rules Gemini 1.0 Pro falls from 65.5% (forward) to 22.5% (shuffled) (v3 Table 6).
- Distracting rules lower accuracy and widen the order effect (Figs. 4, 6).
- Models differ in which non-forward order they tolerate: GPT-4-turbo does relatively well on backward order, PaLM 2-L worst on it (Fig. 5; v3 Table 9).
- Fact hallucination is the most common error and rises as τ falls; the authors attribute this to models applying rules in the order they appear (§3.2, Table 1).
- On R-GSM, accuracy falls for all models, e.g. GPT-4-turbo 94.1% → 85.0%, GPT-3.5-turbo 67.3% → 51.8% (Table 2a). Every model fails on at least 10% of reordered problems it solves in original form, over 35% for GPT-3.5-turbo (Table 2b). The authors name overlooking temporal order as the most common error for all models (45.0% of GPT-4-turbo errors, Table 3).
- The paper offers no mitigation or theoretical explanation and leaves both to future work (§5).

## Claim verification

Checked on 2026-12-11 against the arXiv v3 PDF (2024-05-28), text extracted with `pdftotext -layout` so that table rows stay on one line. Table-cell passages give the row label followed by the cells in column order.

| Claim ID | Claim | Locator | Verbatim passage | Support | Direction |
|---|---|---|---|---|---|
| C1 | Permuting premise order can cut accuracy by over 30%. | Abstract | "permuting the premise order can cause a performance drop of over 30%" | supports | negative |
| C2 | Across models, the forward premise order gives the best performance. | §3.2 | "Across different LLMs, the forward order consistently achieves the best performance" | supports | positive |
| C3 | GPT-4-turbo and PaLM 2-L lose up to 20–30%; for Gemini 1.0 Pro and GPT-3.5-turbo accuracy can fall from over 65% to below 25%. | §3.2 | "while the accuracy decrease of GPT-4-turbo and PaLM 2-L is up to 20 − 30%, with Gemini 1.0 Pro and GPT-3.5-turbo, changing the premise order from the forward order can degrade the accuracy from over 65% to below 25%" | supports | negative |
| C4 | GPT-4-turbo generally prefers backward order among non-forward orders, while PaLM 2-L does worst on backward order. | §3.2, Fig. 5 | "GPT-4-turbo generally prefers the backward order over other orders ... PaLM 2-L generally performs the worst with the backward order" | supports | not_directional |
| C5 | Distracting rules lower accuracy and magnify the premise-order effect. | §3.2, Figs. 4 and 6 | "adding distracting rules further decreases the reasoning performance and magnifies the effect of different premise orders" | supports | negative |
| C6 | For all models, fact hallucination is typically the most common error and escalates as τ decreases; the authors attribute this to models applying rules in the order presented. | §3.2, Table 1 | "We observe that for all LLMs, fact hallucination is typically the most common error pattern, and this error type escalates dramatically with the decrease of 𝜏. The main reason is that LLMs are inclined to use the rules in the sequential order as they present in the problem, so when the next rule in the problem is not yet applicable, LLMs might still hallucinate facts to complete the proof step." | supports | negative |
| C7 | On the full R-GSM dataset, GPT-4-turbo falls from 94.1% (initial) to 85.0% (reordered) accuracy, and GPT-3.5-turbo from 67.3% to 51.8%. | Table 2a (left half of the side-by-side table) | "Init Acc Reorder Acc Init Acc Reorder Acc GPT-4-turbo 94.1% 85.0% GPT-4-turbo 100% 89.9% PaLM 2-L 86.4% 79.5% PaLM 2-L 100% 87.9% Gemini 1.0 Pro 80.5% 69.1% Gemini 1.0 Pro 100% 74.6% GPT-3.5-turbo 67.3% 51.8% GPT-3.5-turbo 100% 64.9% (a) (b) Table 2 \| Results on the R-GSM dataset: (a) accuracies on the full dataset;" | supports | negative |
| C8 | All models fail on at least 10% of reordered problems they solve in original form, and over 35% for GPT-3.5-turbo. | §3.3, Table 2b | "all LLMs fail on at least 10% of reordered problems that they are initially able to solve, and this performance degradation is more than 35% with GPT-3.5-turbo" | supports | negative |
| C9 | In R-GSM error analysis, overlooking temporal order is the most common error for all models, which the authors attribute to using numbers in order of appearance. | §3.3, Table 3 | "Error analysis. To further understand the failure modes, for each LLM, we analyze those error cases where the original problems can be correctly solved but not the reordered ones, and we categorize the common error types in Table 3. Similar to our observation in logical reasoning experiments, the prediction errors in R-GSM are primarily due to the LLMs blindly using numbers in the sequential order of their appearances in the problem. Specifically, the most common error case for all LLMs is their tendency to overlook temporal order." | supports | negative |
| C10 | Temporal-order errors are 45.0% of GPT-4-turbo's analysed R-GSM errors. | Table 3 | "Temporal Unknown Others GPT-4-turbo 45.0% 15.0% 40.0% GPT-3.5-turbo 21.6% 19.6% 58.8% PaLM 2-L 34.8% 4.3% 60.9% Gemini 1.0 Pro 29.5% 18.2% 52.3% Table 3 \| Error analysis on R-GSM. “Temporal” refers to the temporal order, and “Unknown” refers to the unknown variables." | supports | not_directional |
| C11 | The paper leaves theoretical explanations and mitigations as future work. | §5 | "we leave proposing theoretical explanations of this limitation and developing new techniques towards addressing the premise order effect as future work" | supports | not_directional |
| C12 | R-GSM contains 220 problem pairs. | §2.2 | "our R-GSM benchmark contains 220 pairs of problems" | supports | not_directional |

*Blind check (2026-12-11).* An independent judge, shown only each claim and its verbatim passage, re-checked every row in a second pass after the first pass's disagreements were fixed by lengthening passages or narrowing claims. It agreed on support for every row; one direction label was changed to the judge's.

## Limitations

- Deductive tests cover only modus ponens over definite clauses; all experiments are zero-shot; R-GSM relies on manual rewriting (my reading of §2 and §5).
- Models are 2023–24 API models; current models may be less sensitive. Not re-tested here.
- The effect is on solving a well-defined problem with a ground truth, not on open-ended interpretation.

## Critical assessment

*Interpretation (mine).* This is clean evidence that, within a single context, LLMs process material approximately in presentation order, and that order which conflicts with the "natural" dependency structure degrades performance. It shows order sensitivity in *computation*, not a durable change in *stance*: once the order is fixed back, nothing persists. For Elio, the relevant lesson is mechanistic: presentation order interacts with the dependency structure of the material, so an exposure-order experiment must ensure the two orders are equally "natural" or the comparison measures comprehension difficulty rather than interpretive path dependence.

## Relevance to Elio

- Bears on [[03 - Experiments/Intellectual Development/Experiment - Exposure Order and Interpretation]]: frameworks such as Nietzsche and Christian theology have their own internal dependency order (Nietzsche responds to Christianity). An A-then-B versus B-then-A comparison is confounded if one order matches the historical dependency and the other does not. Suggests a control with materials that have no dependency between them.
- Relates to [[02 - Research/Memory and Context/Lost in the Middle - Liu et al. 2024]] (position effects in long context) and [[02 - Research/Cognitive Autonomy/Order Effects in Multiple-Choice - Pezeshkpour and Hruschka 2024]].

## Useful quotations or passages

- "LLMs are surprisingly brittle to the ordering of the premises" (abstract).
- "the forward order consistently achieves the best performance" (§3.2).

## Related

- [[02 - Research/Learning and Development/Literature Synthesis - Exposure Order and Path Dependence]]
- [[Serial Position Effects - Guo and Vosoughi 2025]]
