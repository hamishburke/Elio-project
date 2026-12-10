---
title: "Curriculum Learning - Bengio et al. 2009"
type: literature
status: investigating
created: "2026-12-10"
updated: "2026-12-11"
authors: [Yoshua Bengio, Jérôme Louradour, Ronan Collobert, Jason Weston]
year: 2009
doi: 10.1145/1553374.1553380
url: https://mlanthology.org/icml/2009/bengio2009icml-curriculum
tags: [curriculum-learning, training-dynamics, path-dependence, order-effects]
related:
  - "[[02 - Research/Learning and Development/Literature Synthesis - Exposure Order and Path Dependence]]"
  - "[[03 - Experiments/Intellectual Development/Experiment - Exposure Order and Interpretation]]"
---

# Curriculum Learning - Bengio et al. 2009

## Citation

Bengio, Y., Louradour, J., Collobert, R., & Weston, J. (2009). *Curriculum Learning.* Proceedings of the 26th International Conference on Machine Learning (ICML 2009), Montreal, pp. 41–48. https://doi.org/10.1145/1553374.1553380.

Accessed: 2026-12-10. Version read: full text of an author-format PDF hosted at cognitivemedium.com (first page: "Appearing in Proceedings of the 26th International Conference on Machine Learning, Montreal, Canada, 2009"), extracted with `pdftotext`. Page range from the ICML 2009 bibliography listing in search results; not checked against the ACM copy. Re-checked 2026-12-11 against a second author copy (ronan.collobert.com) for the claim-verification table; the figures below match.

## Research question

Can machine-learning algorithms, like humans and animals, benefit from examples presented in a meaningful order (easy to hard) rather than at random?

## Method

- **Toy experiments (§4):** a linear SVM trained only on "easy" (Bayes-correct) examples versus all examples (50 runs; 16.3% vs 17.1% error, §4.1; not itself a curriculum); and a Perceptron trained for 200 updates on examples ordered from easiest (fewest noisy irrelevant inputs, or largest margin) versus random order, averaged over 500 repetitions; all differences significant (§4.2, Fig. 1).
- **Shape recognition (§5):** a 3-hidden-layer network trained first on *BasicShapes* (less variable) until a "switch epoch", then on *GeomShapes* (target); switch epochs 0 (no curriculum) and powers of 2 to 128; 256 epochs total; 20 seeds per condition (Figs. 2–3).
- **Language modelling (§6):** a ranking language model trained on Wikipedia with the vocabulary grown from 5,000 to 20,000 words in steps of 5,000, versus training directly with 20,000 words (Fig. 5).

## Main findings

- Shape recognition: the best generalisation came from spending about the first half of the training budget on easy examples (§5, Fig. 3). Both conditions converge on the target training set, which the authors read as reaching *different local minima*. A no-curriculum control trained on the union of both datasets was still significantly worse; training only on BasicShapes was poor.
- Language modelling: the curriculum model's log-rank crosses below the no-curriculum model after about 1 billion updates and the gap keeps growing. Final test log-ranks were 2.78 versus 2.83, statistically significant (§6, Fig. 5).
- The authors hypothesise that curricula speed convergence and, for non-convex criteria, guide training to better basins of attraction, a *continuation method*, and act like a regulariser (abstract, §7).

## Claim verification

Checked on 2026-12-11 against the author PDF at ronan.collobert.com (text extracted with `pdftotext`). An ellipsis inside a passage skips only the running page header.

| Claim ID | Claim | Locator | Verbatim passage | Support | Direction |
|---|---|---|---|---|---|
| C1 | The best generalisation was obtained with a two-stage curriculum that spent the first half of the 256-epoch training budget on the easier examples rather than the target examples. | §5 (shape recognition), Fig. 3 | "Clearly, the best generalization is obtained by doing a 2-stage curriculum where the first half of the total allowed training time (of 256 epochs) is spent on the easier examples rather than on the target examples." | supports | positive |
| C2 | Curriculum and no-curriculum models both converge on the target training set, which the authors read as reaching different local minima. | §5 | "both types of models converge (in the sense of early stopping) to a local minimum with respect to the error on the target training distribution, suggesting that different local minima are obtained" | supports | not_directional |
| C3 | A no-curriculum control trained on the union of both shape datasets was still significantly worse than the curriculum. | §5 | "we trained a no-curriculum model with the union of the BasicShapes and GeomShapes training sets, with a final test error still significantly worse than with the curriculum" | supports | positive |
| C4 | On the target distribution, the curriculum model's log rank crosses the no-curriculum model's error after about 1 billion updates, shortly after switching to the 20,000-word vocabulary, and the difference keeps increasing. | §6 (language modelling), Fig. 5 | "In Figure 5, we observe that the log rank on the target ... distribution with the curriculum strategy crosses the error of the no-curriculum strategy after about 1 billion updates, shortly after switching to the target vocabulary size of 20,000 words, and the difference keeps increasing afterwards." | supports | positive |
| C5 | Final test log-ranks were 2.78 with the curriculum strategy versus 2.83 without, a statistically significant difference. | §6 (language modelling) | "the log rank on the target ... distribution with the curriculum strategy crosses the error of the no-curriculum strategy after about 1 billion updates, shortly after switching to the target vocabulary size of 20,000 words, and the difference keeps increasing afterwards. The final test set average logranks are 2.78 and 2.83 respectively, and the difference is statistically significant." | supports | positive |
| C6 | Training a linear SVM only on "easy" examples gave lower generalisation error, 16.3% versus 17.1% averaged over 50 runs, a statistically significant difference. | §4.1 | "Starting from random initial parameters (50 times), we train a linear SVM with 50 training examples. Let w be the weight vector of the Bayes classifier. We find that training only with “easy” examples (for which yw0 x > 0) gives rise to lower generalization error: 16.3% error vs 17.1% error (average over 50 runs), and the difference is statistically significant." | supports | positive |
| C7 | The authors hypothesise that a curriculum acts as a continuation method guiding training to better basins of attraction. | §7 | "guiding training towards better regions in parameter space, i.e. into basins of attraction (local minima) of the descent procedure associated with better generalization: a curriculum can be seen as a particular continuation method" | supports | not_directional |
| C8 | Earlier work found worse results than no curriculum when neural capacity was fixed. | §7 (citing Krueger & Dayan) | "they found that compared to using no curriculum, worse results were obtained with fixed neural resources" | prior-work-only | negative |

*Blind check (2026-12-11).* An independent judge, shown only each claim and its verbatim passage, re-checked every row in a second pass after the first pass's disagreements were fixed by lengthening passages or narrowing claims. It agreed on support for every row; one direction label (C7) was changed to the judge's.

## Limitations

- Small models and synthetic or simple tasks by current standards; the language-model effect is small (2.78 vs 2.83).
- Curriculum-trained models saw more examples in one experiment; the union control addresses this only partly (§5).
- Authors' own caveats (§7): some curricula may be useless for some tasks; earlier work (Krueger and Dayan 2009) found worse results with fixed capacity; why curricula help "remains to be clarified".

## Critical assessment

*Interpretation (mine).* This is the canonical evidence that *training order can change the final solution*, not only the speed of reaching it, because non-convex optimisation is path-dependent. It is the strongest mechanism by which an exposure-order effect could be durable in a parametric learner. Two cautions. First, the effect is easy-to-hard ordering of one task's examples, not ordering of competing frameworks. Second, the effect is measured as better or worse generalisation, not as a qualitatively different interpretation. A sequel showing that order changes *which* of two equally good solutions is reached would be closer to Elio's question. I have not found such a study in this review.

## Relevance to Elio

- Supplies the parametric version of the path-dependence hypothesis behind [[03 - Experiments/Intellectual Development/Experiment - Exposure Order and Interpretation]] (Research and Design Philosophy §8): ordering can steer a learner into different basins.
- Contrasts with [[Factual Knowledge Acquisition in Pretraining - Chang et al. 2024]], where single early exposures are largely forgotten. Together they suggest that durable parametric order effects work through the *shaping of representations*, not retention of specific early content. That is an interpretation, not a tested claim.

## Useful quotations or passages

- "Humans and animals learn much better when the examples are not randomly presented but organized in a meaningful order" (abstract, p. 1).
- "the art of teaching is difficult and humans do not agree among themselves about the order in which concepts should be introduced to pupils" (§7).

## Related

- [[02 - Research/Learning and Development/Literature Synthesis - Exposure Order and Path Dependence]]
- [[Loss of Plasticity - Dohare et al. 2024]]
