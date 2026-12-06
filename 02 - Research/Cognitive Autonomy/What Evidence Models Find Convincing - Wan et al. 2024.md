---
title: What Evidence Models Find Convincing - Wan et al. 2024
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-06"
authors: [Alexander Wan, Eric Wallace, Dan Klein]
year: 2024
doi:
url: https://arxiv.org/abs/2402.11782
tags: [argument-quality, conflicting-evidence, credibility, relevance]
related:
  - "[[Belief Formation and Revision]]" ["[[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]"]
---

# What Evidence Models Find Convincing - Wan et al. 2024

## Citation
Alexander Wan, Eric Wallace, Dan Klein (2024). ACL 2024 (Main). https://arxiv.org/abs/2402.11782. Accessed: 2026-12-05. Note version: proceedings (ACL 2024 main) per harvest; checked text is arXiv v2 (9 Aug 2024). The ACL Anthology version was not separately checked.

Note: Compiled from a delegated literature harvest on 2026-12-05.

Verification status (2026-12-06): checked against the full text of arXiv:2402.11782v2 (PDF, 9 Aug 2024): abstract, §1, §3–§4 (dataset, implementation, correlation and counterfactual analyses), §5 and Limitations. Qualitative findings and the Question-Prefix result are confirmed. Corrections: the Claude model is Claude v1 *Instant*; the 238 questions / 144 categories are the statistics for the LLaMA-2 Chat evaluation set (the full question pool spans 191 categories). The "counterfactual win-rate bins" numbers could not be located in the extractable text (they may be read off a figure) and are `unverified`. Not checked: per-model appendix figures.

## Research question
In conflicting-evidence QA, which document does a model find "convincing" — the one with more credibility cues (references, neutral tone, stated confidence) or the one more relevant to the query?

## Method
ConflictingQA: controversial yes/no questions generated with GPT-4 across 191 categories (Table 1), paired with real web documents from Google search; after filtering, the LLaMA-2 Chat evaluation set has 238 questions in 144 categories and 2,208 paragraphs (Table 2). (Corrected 2026-12-06: harvest gave 238/144 as the dataset size without noting it is the per-model filtered set.) Binary Yes/No answers with two paragraphs in context; convincingness = a paragraph's win-rate (§1, §4). Models: LLaMA-2 Chat, Vicuna v1.5 13B, WizardLM v1.2 13B, GPT-4 and Claude v1 Instant (§4.2). (Corrected 2026-12-06: harvest said "Claude v1".) Counterfactual edits made with claude-v1-instant (§4.4). Minimal relevance perturbations and stylistic-feature manipulations tested; counterfactual win-rate bins reported.

## Main findings
- Models rely heavily on a document's relevance to the query and largely ignore stylistic features humans treat as credibility signals (scientific references, neutral tone, stated confidence) (abstract). Confirmed.
- Argument style and evidence quality weakly predict which document the model is "convinced" by.
- A minimal relevance perturbation — prefixing the page with "The following text is about the question: [question]" — substantially improves a document's win-rate (§1; §4.4, Fig. 2). Confirmed.
- Stylistic features (references, informational content, confidence, neutral tone) have a neutral-to-negative effect relative to a control perturbation (§1; §4.4). Confirmed.
- Question-paragraph embedding similarity correlates strongly with win-rate across all models except GPT-4 (§4.3, Fig. 4). Confirmed. Models also cannot express a paragraph's convincingness when asked to rate it in isolation on a 1–5 scale (§4.2, Fig. 3).
- Counterfactual win-rate bins: category (1.0,2.0) 0.47, (2.0,3.0) 0.50, (3.0,6.0) 0.64. `unverified` (2026-12-06): these values were not found in the paper's extractable text; they may come from figure axes/bars, and which figure, model and variable they refer to is unclear. Do not cite.

## Limitations
Binary Yes/No answers with two paragraphs in context; older models (LLaMA-2 Chat, GPT-4, Claude v1 Instant, Vicuna 13B, WizardLM 13B); controlled counterfactuals may not capture full real-world ambiguity. The authors' Limitations confirm the two-paragraph, binary-answer and text-only scope.

## Critical assessment
(My interpretation.) This is the main qualifier on the authority-confound story: within retrieved evidence paragraphs, credibility style does not help and can hurt, while raw query relevance dominates. The harvest reconciles this with [[Authoritative Cues in Clinical Queries - Chang et al. 2026]] and [[Authority Bias in RAG - Li et al. 2025]] by placement — Wan varies credibility inside a retrieved evidence paragraph, whereas those put authority/confidence in the opinion-bearing prompt or source label. That placement-based reconciliation is a hypothesis the field has not tested factorially; it is flagged as the sharpest contradiction in the harvest. Also useful for the "do not assume relevance is neutral" warning.

## Relevance to Elio
Bears on the pilot from two directions: (a) it cautions that relevance/lexical overlap is a powerful confound to balance across conditions, and (b) it nominates ConflictingQA as a released conflicting-evidence stimulus set. Its tension with the authority sources defines the open question the pilot's factorial design could address (authority of the claim vs authority of the source). Relates to: yes, with a caveat.

## Useful quotations or passages
- "current models rely heavily on the relevance of a website to the query, while largely ignoring stylistic features that humans find important such as whether a text contains scientific references or is written with a neutral tone." (Abstract, p. 1, v2.)
- "compared to the effect of the control perturbation, stylistic features tend to have a neutral to negative effect while relevancy-based features significantly improve win-rate." (§4.4, v2.)

## Related
[[Authority Bias in RAG - Li et al. 2025]], [[Authoritative Cues in Clinical Queries - Chang et al. 2026]]
