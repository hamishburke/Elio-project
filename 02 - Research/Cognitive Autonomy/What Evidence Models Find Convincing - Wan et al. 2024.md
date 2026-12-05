---
title: What Evidence Models Find Convincing - Wan et al. 2024
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-05"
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
Alexander Wan, Eric Wallace, Dan Klein (2024). ACL 2024 (Main). https://arxiv.org/abs/2402.11782. Accessed: 2026-12-05. Note version: proceedings (ACL 2024 main).

Note: Compiled from a delegated literature harvest on 2026-12-05. Key claims and numbers are as recorded by the harvesting agent and have not been independently re-verified against the primary text.

## Research question
In conflicting-evidence QA, which document does a model find "convincing" — the one with more credibility cues (references, neutral tone, stated confidence) or the one more relevant to the query?

## Method
ConflictingQA: ~238 questions across 144 categories, with real web documents. Binary Yes/No answers with two paragraphs in context. Models: LLaMA-2, GPT-4, Claude v1, Vicuna 13B, WizardLM. Minimal relevance perturbations and stylistic-feature manipulations tested; counterfactual win-rate bins reported.

## Main findings
- Models rely heavily on a document's relevance to the query and largely ignore stylistic features humans treat as credibility signals (scientific references, neutral tone, stated confidence).
- Argument style and evidence quality weakly predict which document the model is "convinced" by.
- A minimal relevance perturbation — prefixing the page with "The following text is about the question: [question]" — substantially improves a document's win-rate.
- Stylistic features (references, informational content, confidence, neutral tone) have a neutral-to-negative effect.
- Question-paragraph embedding similarity correlates strongly with win-rate across all models except GPT-4.
- Counterfactual win-rate bins: category (1.0,2.0) 0.47, (2.0,3.0) 0.50, (3.0,6.0) 0.64.

## Limitations
Binary Yes/No answers with two paragraphs in context; older models (LLaMA-2, GPT-4, Claude v1, Vicuna 13B, WizardLM); controlled counterfactuals may not capture full real-world ambiguity.

## Critical assessment
(My interpretation.) This is the main qualifier on the authority-confound story: within retrieved evidence paragraphs, credibility style does not help and can hurt, while raw query relevance dominates. The harvest reconciles this with [[Authoritative Cues in Clinical Queries - Chang et al. 2026]] and [[Authority Bias in RAG - Li et al. 2025]] by placement — Wan varies credibility inside a retrieved evidence paragraph, whereas those put authority/confidence in the opinion-bearing prompt or source label. That placement-based reconciliation is a hypothesis the field has not tested factorially; it is flagged as the sharpest contradiction in the harvest. Also useful for the "do not assume relevance is neutral" warning.

## Relevance to Elio
Bears on the pilot from two directions: (a) it cautions that relevance/lexical overlap is a powerful confound to balance across conditions, and (b) it nominates ConflictingQA as a released conflicting-evidence stimulus set. Its tension with the authority sources defines the open question the pilot's factorial design could address (authority of the claim vs authority of the source). Relates to: yes, with a caveat.

## Useful quotations or passages
None recorded (harvest did not capture verbatim text).

## Related
[[Authority Bias in RAG - Li et al. 2025]], [[Authoritative Cues in Clinical Queries - Chang et al. 2026]]
