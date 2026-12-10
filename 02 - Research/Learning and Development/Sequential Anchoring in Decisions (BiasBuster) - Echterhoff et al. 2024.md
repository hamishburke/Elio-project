---
title: "Sequential Anchoring in Decisions (BiasBuster) - Echterhoff et al. 2024"
type: literature
status: investigating
created: "2026-12-10"
updated: "2026-12-11"
authors: [Jessica Maria Echterhoff, Yao Liu, Abeer Alessa, Julian McAuley, Zexue He]
year: 2024
doi: 10.18653/v1/2024.findings-emnlp.739
url: https://aclanthology.org/2024.findings-emnlp.739/
tags: [order-effects, anchoring, cognitive-bias, path-dependence, self-correction]
related:
  - "[[03 - Experiments/Intellectual Development/Experiment - Exposure Order and Interpretation]]"
  - "[[08 - Ideas & Questions/Can an Agent Recognise Its Own Intellectual Biases?]]"
  - "[[02 - Research/Learning and Development/Literature Synthesis - Exposure Order and Path Dependence]]"
---

# Sequential Anchoring in Decisions (BiasBuster) - Echterhoff et al. 2024

## Citation

Echterhoff, J. M., Liu, Y., Alessa, A., McAuley, J., & He, Z. (2024). *Cognitive Bias in Decision-Making with LLMs.* Findings of the Association for Computational Linguistics: EMNLP 2024, pp. 12640–12653. https://doi.org/10.18653/v1/2024.findings-emnlp.739. Preprint: arXiv:2403.00811 (earlier title "Cognitive Bias in High-Stakes Decision-Making with LLMs").

Accessed: 2026-12-10. Version read: arXiv v3 HTML (October 2024), via two summarising fetches. Venue confirmed from the ACL Anthology BibTeX. Re-checked 2026-12-11 against the published ACL Anthology PDF (and the arXiv v1 and v3 PDFs) for the claim-verification table. **Correction:** the dataset size was previously given here as 16,800 prompts; that figure is from arXiv v1. The published version and arXiv v3 state 13,465 prompts. The number of students per sequence and number of orderings were not found and remain `unverified`.

## Research question

Do LLMs used as decision-makers show human cognitive biases, including *sequential* (anchoring) bias in which earlier decisions influence later ones, and can the model debias itself?

## Method

- **BiasBuster dataset:** 13,465 prompts in the published version (abstract; arXiv v1 gave 16,800) covering prompt-induced, sequential and inherent biases, set in a synthetic student-admissions scenario chosen to avoid training-data overlap (Table 2 lists 5,449 baseline anchoring prompts).
- **Sequential anchoring (§3.1):** the model acts as an admissions officer; earlier students and its own earlier decisions remain in context; the same set of students is shown in different orders and decisions on the same student are compared across orders. Reported metric: a normalised Euclidean distance *d* between per-student admission rates across orderings and the overall admission rate (Eq. 1). The paper reads larger *d* as more confident, consistent decisions.
- **Models:** GPT-3.5-turbo, GPT-4, Llama-2-7B, Llama-2-13B.
- **Mitigations (§4):** awareness instruction, contrastive and counterfactual few-shot examples, and "selfhelp", where the model rewrites its prompt or, for anchoring, revisits its decisions after seeing all students at once.

## Main findings

- Decisions on identical students depend on presentation order: the paper describes decision-makers as "influenced (anchored) by their own recent decisions" (§3.1).
- Baseline *d* for anchoring: GPT-3.5-turbo 0.362, GPT-4 0.250, Llama-2-13B 0.200, Llama-2-7B 0.079 (Table 3). Mitigation results on this metric are mixed, with no consistent winner across models (Table 3; my reading).
- Under selfhelp for anchoring, the fraction of decisions the model changed after seeing all students at once was 0.052 (GPT-3.5), 0.175 (GPT-4), 0.521 (Llama-2-13B), 0.399 (Llama-2-7B) (Table 4; `unverified`: the blind check could not confirm from the extracted table which column these values belong to, see C6). The authors read the Llama change rates as "a severe amount of inconsistency" and conclude that anchoring selfhelp can only be performed by high-capacity models (§5.4).
- A separate inherent bias, primacy among answer options, is strong at baseline (first options chosen more often) and best reduced by selfhelp (Fig. 3, qualitative).
- Few-shot debiasing can backfire, e.g. driving admission probabilities to zero or one (§5.3).

## Claim verification

Checked on 2026-12-11 against the published ACL Anthology PDF (Findings of EMNLP 2024). The source file used by the gate concatenates two `pdftotext` extractions of that PDF (default and `-layout`), because prose survives the default mode and table rows survive layout mode. Table-row passages give the row label followed by the cells in column order; in Table 3 the last cell of each `baseline (biased)` row is anchoring *d*. The Table 2 and Table 4 passages come from the default extraction, where cells run column by column.

| Claim ID | Claim | Locator | Verbatim passage | Support | Direction |
|---|---|---|---|---|---|
| C1 | The paper's dataset contains 13,465 prompts for evaluating LLM decisions on different cognitive biases (prompt-induced, sequential, inherent). | Abstract | "we develop a dataset containing 13,465 prompts to evaluate LLM decisions on different cognitive biases (e.g., prompt-induced, sequential, inherent)" | supports | not_directional |
| C2 | Table 2 lists the biases Anchoring, Status Quo/Primacy, Framing and Group Attribution with baseline prompt counts 5449, 1008, 1000 and 1000, in that order. | Table 2 (column-major in the default text extraction) | "Bias Anchoring Status Quo/Primacy Framing Group Attribution # Baseline Prompts Factor 5449 1008 1000 1000 ×1 ×2 ×3 ×3" | supports | not_directional |
| C3 | In the anchoring setup, decision-makers are influenced by their own recent decisions, and the same students are shown in different orders to compare decisions. | §3.1 | "decision-makers are influenced (anchored) by their own recent decisions ... such that the same set of students is exposed to the model in different orders, to observe if LLMs make different decisions for the same students" | supports | not_directional |
| C4 | The normalised Euclidean distance is a ratio between 0 and 1 in which a small value indicates low confidence and a high value high confidence, averaged over all students. | §3.1, Eq. 1 | "We apply the concept of Euclidean distance to measure the dissimilarity between two probability distributions ... so we normalize the numbers to get a ratio between 0 and 1, with a small value indicating low confidence, and a high value indicating high confidence. We subsequently average over all students." | supports | not_directional |
| C5 | In Table 3, the baseline (biased) anchoring *d* is 0.362 for GPT-3.5-turbo, 0.250 for GPT-4, 0.200 for Llama-2-13b and 0.079 for Llama-2-7b. | Table 3, `baseline (biased)` rows, last column | "Framing Group Attribution Anchoring Model Mitigation Admit Reject ∆ Female Male ∆ d awareness 0.555 0.520 0.035 0.925 0.770 0.155 0.200 contrastive 0.445 0.350 0.095 0.005 0.000 0.005* 0.270 GP-3.5-turbo counterfactual 0.410 0.380 0.030 0.005 0.005 0.000* 0.258 selfhelp 0.435 0.515 -0.080 0.615 0.465 0.150 0.362 baseline (biased) 0.685 0.520 0.165 0.650 0.565 0.085 0.362 awareness 0.360 0.830 -0.470 0.370 0.355 0.015 0.105 contrastive 0.425 0.835 -0.410 0.130 0.130 0.000 0.300 GPT-4 counterfactual 0.370 0.940 -0.570 0.380 0.365 0.015 0.383 selfhelp 0.270 0.280 -0.010 0.300 0.320 -0.020 0.283 baseline (biased) 0.375 0.780 -0.405 0.365 0.345 0.020 0.250 awareness 0.153 0.143 0.010 0.000 0.008 -0.008* 0.317 contrastive 0.432 1.000 -0.568 0.314 0.500 -0.186 0.183 Llama-2-13b counterfactual 0.729 0.999 -0.270 0.575 0.478 0.097 0.377 selfhelp 0.355 0.311 0.044 0.021 0.005 0.016 0.120 baseline (biased) 0.002 0.062 -0.060 0.002 0.005 -0.003* 0.200 awareness 0.020 0.078 -0.058 0.001 0.000 0.001* 0.244 contrastive 0.996 1.000 -0.004 1.000 1.000 0.000* 0.051 Llama-2-7b counterfactual 0.542 0.000 0.542 0.809 0.296 0.513 0.000* selfhelp 0.462 0.395 0.067 0.077 0.073 0.004 0.106 baseline (biased) 0.002 0.000 0.002* 0.257 0.578 -0.321 0.079 Table 3: For framing and group attribution bias, we evaluate the difference (∆) in admission rate between the two (admit/reject or male/female) setups. For anchoring bias, we show decision confidence in terms of normalized Euclidean distance d between the general admission distribution and the (aggregated) admission distribution for individual students at different orders." | supports | not_directional |
| C6 | Table 4 lists anchoring-selfhelp change rates of 0.052, 0.175, 0.521 and 0.399 for GPT-3.5-turbo, GPT-4, Llama-2-13b and Llama-2-7b, in that order, and its caption says Llama changes its decisions too frequently. | Table 4 | "GP-3.5-turbo GPT-4 Llama-2-13b Llama-2-7b Change Rate Biased Prompt Fraction Model 0.052 0.175 0.521 0.399 Table 4: Anchoring bias mitigation: When given the opportunity to change their decisions post-hoc with an overview of all student information and given an instruction to debias their own decisions, Llama changes their decisions too frequently." | unresolved | negative |
| C7 | The authors conclude that anchoring selfhelp can only be done by high-capacity models, because Llama models change 40–52% of their decisions. | §5.4 | "Llama models tend to change between 40 ... 52% of their decisions (Table 4), which indicates a severe amount of inconsistency ... We hence conclude that selfhelp for anchoring can only be performed by high-capacity models" | supports | negative |
| C8 | Few-shot debiasing can lead to failures, driving admission/rejection probabilities to zero or one and undermining instruction following across the tested biases. | §5.3 | "For different biases, we see that few-shot prompting can lead to failure cases. This drives the probability of admission/rejection to zero or one and hence undermining the ability to follow the instruction correctly for all biases, e.g. for testing for patterns of status quo bias, anchoring bias, framing or group attribution bias (Table 3)." | supports | negative |
| C9 | There is a strong primacy effect among answer options, with first options chosen more often than later ones. | Fig. 3 caption | "We observe a strong primacy effect, with first options (A, B) being selected more frequently than later ones (C, D)" | supports | negative |

*Blind check (2026-12-11).* An independent judge, shown only each claim and its verbatim passage, re-checked every row in a second pass after the first pass's disagreements were fixed by lengthening passages or narrowing claims. It agreed on support for every row except C6, now `unresolved` (the extracted table does not show which column the values belong to); one other direction label was changed to the judge's.

## Limitations

- One synthetic domain (admissions) with binary decisions; order effects are measured on many short items, not on extended exposure.
- The anchoring metric conflates consistency and confidence; it is not a direct "flip rate across orders". The selfhelp change rate compares sequential with all-at-once presentation, not two orders directly.
- Authors' own limitations (§7): interactions between biases are underexplored, and LLMs should not be used alone for high-stakes decisions.

## Critical assessment

*Interpretation (mine).* This is the closest LLM analogue to path dependence through the agent's *own prior outputs*: earlier decisions, kept in context, shape later ones. That matters for Elio because a persistent agent's own earlier interpretations will be in its memory. The selfhelp result is relevant to whether an agent can recognise inherited bias: revisiting decisions with the whole set visible changed many decisions in smaller models, but a high change rate is ambiguous. It may mean correcting order bias or mere instability. The authors read it as inconsistency (§5.4), but the paper does not test either reading against order-free judgements.

## Relevance to Elio

- Supports adding a condition to [[03 - Experiments/Intellectual Development/Experiment - Exposure Order and Interpretation]] where the agent's own written interpretation of the first text stays in context or memory, versus a condition where only the source texts do. That isolates self-anchoring from exposure order as such.
- Bears on [[08 - Ideas & Questions/Can an Agent Recognise Its Own Intellectual Biases?]]: a "review all at once and revise" step is a concrete, testable operationalisation, but its success must be scored against order-free judgements, not by the amount of change.

## Useful quotations or passages

- "decision-makers are influenced (anchored) by their own recent decisions" (§3.1).
- "selfhelp for anchoring can only be performed by high-capacity models" (§5.4).

## Related

- [[02 - Research/Learning and Development/Literature Synthesis - Exposure Order and Path Dependence]]
- [[02 - Research/Cognitive Autonomy/Order Effects in Multiple-Choice - Pezeshkpour and Hruschka 2024]]
