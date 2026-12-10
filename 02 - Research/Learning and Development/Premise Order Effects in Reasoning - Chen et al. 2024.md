---
title: "Premise Order Effects in Reasoning - Chen et al. 2024"
type: literature
status: investigating
created: "2026-12-10"
updated: "2026-12-10"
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

Accessed: 2026-12-10. Version: arXiv v1 HTML (2024-02-14) read in full via a summarising fetch; the arXiv record states "Published at ICML 2024". The PMLR camera-ready was not compared with v1, so figures below are from v1.

## Research question

Does the order in which logically equivalent premises are presented change LLM reasoning accuracy, even though reordering does not change the task?

## Method

- **Logical reasoning benchmark (§2.1):** propositional definite-clause problems built from SimpleLogic, every label True, a response counted correct only if the whole proof is valid. 4–12 rules required; 200 problems per rule count; variants with 0, 5 or 10 distracting rules and five premise orders, about 27K problems. Order is measured by normalised Kendall τ against the forward proof order (τ = 1 forward, τ = −1 backward, τ ∈ {0.5, 0, −0.5} shuffled).
- **R-GSM (§2.2):** 220 GSM8K problem pairs, each manually rewritten with reordered sentences and an unchanged answer.
- **Models (§3.1):** GPT-4-turbo, GPT-3.5-turbo, PaLM 2-L, Gemini Pro; zero-shot, greedy decoding.

## Main findings

- Reordering premises can reduce accuracy by over 30% (abstract). Forward order (premises in the order the proof uses them) is best for all models (§3.2, Fig. 3). Example: at 7 rules Gemini Pro falls from 65.5% (forward) to 22.5% (shuffled); at 12 rules GPT-4-turbo falls from 98.0% to 84.2% (Table 5 as reported by the fetch).
- Distracting rules lower accuracy and widen the order effect (Figs. 4, 6).
- Models differ in which non-forward order they tolerate: GPT-4-turbo does relatively well on backward order, PaLM 2-L worst on it (Fig. 5, Table 8).
- Fact hallucination is the most common error and rises as τ falls; the authors attribute this to models applying rules in the order they appear (§3.2, Table 1).
- On R-GSM, accuracy falls for all models, e.g. GPT-4-turbo 94.1% → 85.0%, GPT-3.5-turbo 67.3% → 51.8% (Table 2). The leading failure is overlooking temporal order (45.0% of GPT-4-turbo errors, Table 3).
- The paper offers no mitigation or theoretical explanation (§5).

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
