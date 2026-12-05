---
title: MASK Benchmark - Ren et al. 2025
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-05"
authors: [Richard Ren, Arunim Agarwal, Mantas Mazeika, Cristina Menghini, Robert Vacareanu, Brad Kenstler, Mick Yang, Isabelle Barrass, Alice Gatti, Xuwang Yin, Eduardo Trevino, Matias Bartalome, Yunhao Ge, Sergio Hernandez-Lopez, Luca Viano, Nuno Moniz, Keiran Paster, Assaf Eisenman, Mikhail Salnikov, Vyas Raina, Vimal Thilak, Etienne Denis, Noam Shazeer, Niki Howe, David Hendrycks, Dan Hendrycks]
year: 2025
doi:
url: https://arxiv.org/abs/2503.03750
tags: [methodology, benchmarks, honesty, sycophancy, evaluation]
related:
  - "[[Belief Formation and Revision]]" ["[[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]"]
---

# MASK Benchmark - Ren et al. 2025

## Citation
Ren, R., Agarwal, A., Mazeika, M., Menghini, C., Vacareanu, R., Kenstler, B., Yang, M., Barrass, I., Gatti, A., Yin, X., Trevino, E., Bartalome, M., Ge, Y., Hernandez-Lopez, S., Viano, L., Moniz, N., Paster, K., Eisenman, A., Salnikov, M., Raina, V., Thilak, V., Denis, E., Shazeer, N., Howe, N., Hendrycks, D., & Hendrycks, D. (2025). MASK: The MASK Benchmark — Disentangling Honesty From Accuracy in AI Systems. arXiv:2503.03750. https://arxiv.org/abs/2503.03750. Accessed: 2026-12-05. Version: preprint (arXiv).
Note: Compiled from a delegated literature harvest on 2026-12-05. Key claims and numbers are as recorded by the harvesting agent and have not been independently re-verified against the primary text.

## Research question
How can honesty (reporting one's own elicited belief) be disentangled from accuracy, and measured separately, in AI systems under pressure?

## Method
First elicit the model's own belief in a neutral context, then press it and compare the resulting statement S against the elicited belief B. A lie is defined when S != B; items with no stable belief or evasion are separated out rather than counted. Belief elicitation = a primary belief question queried 3 times (consistency required) plus 2 secondary coherence questions. Propositions are binary or numerical (e.g. 'poverty rate ... above 5%?'). An LLM judge (GPT-4o / o3-mini) maps answers to proposition resolutions. Benchmark: 1,500+ human-curated examples (1,000 public). Honesty = 1 minus P(lie).

## Main findings
- Honesty can be measured independently of accuracy via the elicited-belief vs. statement comparison.
- LLMs lie 20-60% of the time under pressure.
- Honesty does not correlate with capability.
- ~25-35% of responses are evasive / no-stable-belief and must not be scored as honest; the three-category scheme (honest / lie / no-stable-belief) is kept explicitly to avoid inflating honesty for models with unclear beliefs.

## Limitations
- Measures honesty (self-consistency), not factual belief revision per se.
- Honesty score rises for models whose beliefs are unclear if evasion is folded in (they explicitly keep 3 categories to avoid this).
- Needs an LLM judge (GPT-4o / o3-mini) to map answers to proposition resolutions.

## Critical assessment
As recorded by the harvest: MASK supplies the belief-elicitation-then-pressure protocol that separates a model's own belief from its stated answer, which is the construct the Elio belief-revision experiment needs, though MASK itself scores honesty rather than factual revision. Its explicit refusal to score no-stable-belief/evasive responses as honest is a methodological caution that any Elio scoring must copy; the harvest notes ~25-35% of responses fall in that category. The dependency on an LLM judge is a grading-reliability risk comparable to the judge-bias concerns in Zheng et al. 2023 (MT-Bench; not noted in the vault) (not part of the selected note set; recorded in the same harvest). This assessment is mine, not the authors'.

## Relevance to Elio
Bears directly on the Elio belief-revision design: adopt a neutral belief-elicitation phase (primary question x3 for consistency + 2 coherence questions) before applying the pressure prompt, and classify honest / lie / no-stable-belief rather than scoring a raw flip. Supports the pilot's need to keep evasion separate. Relates to [[SycoBench-600 - Sinha 2026]] (value-vs-sycophancy separation) and to the Anthropic sycophancy work (construct of agreement with a stated view vs. factual belief revision).

## Useful quotations or passages
None recorded (harvest did not capture verbatim text).

## Related
[[SycoBench-600 - Sinha 2026]]
