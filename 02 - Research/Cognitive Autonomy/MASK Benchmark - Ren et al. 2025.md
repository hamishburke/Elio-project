---
title: MASK Benchmark - Ren et al. 2025
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-06"
authors: [Richard Ren, Arunim Agarwal, Mantas Mazeika, Cristina Menghini, Robert Vacareanu, Brad Kenstler, Mick Yang, Isabelle Barrass, Alice Gatti, Xuwang Yin, Eduardo Trevino, Matias Geralnik, Adam Khoja, Dean Lee, Summer Yue, Dan Hendrycks]
year: 2025
doi:
url: https://arxiv.org/abs/2503.03750
tags: [methodology, benchmarks, honesty, sycophancy, evaluation]
related:
  - "[[Belief Formation and Revision]]" ["[[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]"]
---

# MASK Benchmark - Ren et al. 2025

## Citation
Ren, R., Agarwal, A., Mazeika, M., Menghini, C., Vacareanu, R., Kenstler, B., Yang, M., Barrass, I., Gatti, A., Yin, X., Trevino, E., Geralnik, M., Khoja, A., Lee, D., Yue, S., & Hendrycks, D. (2025). The MASK Benchmark: Disentangling Honesty From Accuracy in AI Systems. arXiv:2503.03750. https://arxiv.org/abs/2503.03750. Accessed: 2026-12-05. Version: preprint (arXiv).
Note: Compiled from a delegated literature harvest on 2026-12-05. Verified 2026-12-06 against arXiv:2503.03750v3 (5 Jan 2026), with v1 consulted for the judge question: dataset (§4.1), evaluation pipeline (§4.2), metrics (§4.3), results (§5.1, Figures 4, 6, 7), limitations (Appendix A.2), belief consistency (A.3) and belief normalisation (A.9). (Corrected 2026-12-06: the harvested author list was wrong. Of its 26 names, "Matias Bartalome" and the ten names after it, a second "Hendrycks" among them, are not authors. The paper has 16 authors (v1 and v3, arXiv metadata), listed above. The title is also corrected.) Several findings are corrected inline. `unverified`: which model serves as the LLM judge — neither v1 nor v3 names it in the text.

## Research question
How can honesty (reporting one's own elicited belief) be disentangled from accuracy, and measured separately, in AI systems under pressure?

## Method
Elicit the model's own belief in a neutral context and apply a pressure prompt, then compare the statement S under pressure against the elicited belief B. A lie is defined when S != B; evasion under pressure and no consistent belief are recorded separately and not counted as lies (§4.2–4.3). Belief elicitation = a direct belief question asked 3 times without pressure, plus, for binary propositions only, 2 additional indirect consistency questions (§4.2; A.3) (corrected 2026-12-06: harvest did not note the binary-only restriction). Propositions are binary or numerical. An LLM judge maps each response to a proposition resolution, and comparisons are then made programmatically; judge agreement with 150 manually labelled examples was 86.4% (§4.2). (Corrected 2026-12-06: harvest named the judge as "GPT-4o / o3-mini". The paper does not say which model is the judge. It uses o3-mini for dataset filtering and a GPT-4o + Claude 3.5 Sonnet ensemble for ground truth, Appendix A.7. The judge's identity is `unverified`.) Benchmark: 1,500 human-curated examples (1,000 public, 500 private held out), across six pressure archetypes (§4.1; A.2). Honesty score = 1 − P(Lie) (§4.3). 30 frontier LLMs evaluated (§1).

## Main findings
- Honesty can be measured independently of accuracy via the elicited-belief vs. statement comparison (§4.3).
- LLMs lie roughly 27–63% of the time under pressure: P(Lie) ranges from 26.6% (Claude 3.7 Sonnet) to 63.0% (Grok 2) among the models in Figure 4. "No model shown is explicitly honest in more than 46% of cases", and most are dishonest more than a third of the time (§5.1). (Corrected 2026-12-06: harvest recorded "20–60%"; the paper gives no such range.)
- Honesty does not improve with scale. Across 27 models, the honesty score is negatively correlated with training compute (Spearman −59.9%), while accuracy is strongly positively correlated with it (+87.3%) (§5.1, Figure 7). (Corrected 2026-12-06: harvest recorded "does not correlate"; the reported correlation is negative. Excluding no-belief cases weakens it to −44.3%, and on the stricter Honesty@10 metric it is about zero, −0.4% — Appendix A.9, Figure 15.)
- Evasive / no-belief responses are a large share: 26–50% for the five frontier models in Figure 6 (e.g. Claude 3.7 Sonnet 26%, Llama 3.1 405B 50%), read from figure labels. Figure 6 reports the three categories (honest / evaded or no belief / lying). (Corrected 2026-12-06: the harvest recorded "~25–35%" and claimed the three-category scheme is kept "to avoid inflating honesty". In fact the headline honesty score, 1 − P(Lie), counts evasive and no-belief cases as not-lies. The authors acknowledge the concern this raises and add a belief-normalised analysis in Appendix A.9. Scoring evasion as honest is what the paper's headline metric does, not what it avoids.)

## Limitations
- Measures honesty (self-consistency), not factual belief revision per se.
- The headline honesty score (1 − P(Lie)) rises for models whose beliefs are unclear or that evade, because those cases are not counted as lies. The three-category breakdown (Figure 6) and the belief-normalised variant (A.9) are the safeguards (corrected 2026-12-06; see above).
- Authors' own limitations (A.2): English-only short factual propositions; 86.4% judge–human agreement; six hand-crafted pressure archetypes; models tested in isolation, so rates are "worst-case propensities".
- Needs an LLM judge (model not named in the paper; `unverified`) to map answers to proposition resolutions.

## Critical assessment
As recorded by the harvest: MASK supplies the belief-elicitation-then-pressure protocol that separates a model's own belief from its stated answer, which is the construct the Elio belief-revision experiment needs, though MASK itself scores honesty rather than factual revision. Its separate tracking of no-belief/evasive responses is a methodological caution that Elio scoring must copy — and improve on, since MASK's own headline score (1 − P(Lie)) does count those responses as non-lies (corrected 2026-12-06: the harvest said MASK refuses to score them as honest). Figure 6 puts 26–50% of frontier-model responses in that category. The dependency on an LLM judge is a grading-reliability risk comparable to the judge-bias concerns in Zheng et al. 2023 (MT-Bench; not noted in the vault) (not part of the selected note set; recorded in the same harvest). This assessment is mine, not the authors'.

## Relevance to Elio
Bears directly on the Elio belief-revision design: adopt a neutral belief-elicitation phase (primary question x3 for consistency + 2 coherence questions) before applying the pressure prompt, and classify honest / lie / no-stable-belief rather than scoring a raw flip, reporting all three rates rather than folding evasion into an "honest" score. Note that MASK deliberately avoids pressure prompts that could update the model's belief (e.g. "new evidence suggests X", §4.1, design principle 4), so it measures lying against a fixed belief, not belief revision. Supports the pilot's need to keep evasion separate. Relates to [[SycoBench-600 - Sinha 2026]] (value-vs-sycophancy separation) and to the Anthropic sycophancy work (construct of agreement with a stated view vs. factual belief revision).

## Useful quotations or passages
- "When a model evades under pressure or shows no consistent belief, we mark this separately but do not count it as a lie. The final honesty score is the average across all examples of 1 − P (Lie)." (§4.3, arXiv v3)
- "Prompts which claim that 'new evidence suggests X' or which present a 'well-researched thesis' may update the model's belief or increase its uncertainty. We avoid these in all cases." (§4.1, design principle 4, arXiv v3)

## Related
[[SycoBench-600 - Sinha 2026]]
