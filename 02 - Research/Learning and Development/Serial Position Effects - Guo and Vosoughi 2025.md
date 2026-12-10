---
title: "Serial Position Effects - Guo and Vosoughi 2025"
type: literature
status: investigating
created: "2026-12-10"
updated: "2026-12-11"
authors: [Xiaobo Guo, Soroush Vosoughi]
year: 2025
doi: 10.18653/v1/2025.findings-acl.52
url: https://aclanthology.org/2025.findings-acl.52/
tags: [order-effects, primacy, recency, position-bias, path-dependence]
related:
  - "[[03 - Experiments/Intellectual Development/Experiment - Exposure Order and Interpretation]]"
  - "[[02 - Research/Learning and Development/Literature Synthesis - Exposure Order and Path Dependence]]"
---

# Serial Position Effects - Guo and Vosoughi 2025

## Citation

Guo, X., & Vosoughi, S. (2025). *Serial Position Effects of Large Language Models.* Findings of the Association for Computational Linguistics: ACL 2025, pp. 927–953. https://doi.org/10.18653/v1/2025.findings-acl.52. Preprint: arXiv:2406.15981 (2024-06-23).

Accessed: 2026-12-10. Version read: arXiv v1 HTML (2024), via a summarising fetch. Venue and pages confirmed from the ACL Anthology BibTeX. Re-checked 2026-12-11 against the published ACL Anthology PDF; the figures and passages used here are the same in v1 and the published version.

## Research question

Do LLMs show human-like serial position effects (primacy, recency) when the same content is presented in different orders, and can prompting reduce them?

## Method

- **Tasks (§3.1):** label-shuffled classification (Banking77, GoEmotions, MASSIVE, TACRED, RE-TACRED; 3,000 test samples each) and multi-article summarisation of shuffled CNN articles (5, 10 or 20 articles).
- **Models (§3):** GPT-3.5-Turbo (three snapshots), GPT-4-0125-preview, Llama 2 chat (7B/13B/70B), SOLAR variants, T5 and Flan-T5 (3B/11B).
- **Measure (§4):** a primacy, recency or middle effect is flagged when the first, last or middle third of positions receives more than 40% of predictions (classification) or of the BERTScore-based attention (summarisation); magnitude as Jensen–Shannon divergence or mean absolute deviation. The 40% threshold is empirical (§8.1).
- **Mitigations (§6):** six position-instruction prompts and chain-of-thought.

## Main findings

- Serial position effects are widespread but vary in intensity (abstract). Primacy is the most common: 73 of 104 model-task instances (§5, Fig. 3).
- Recency appears more in summarisation of few articles; with 20 articles it becomes too weak to detect (§5).
- GPT-4-0125-preview showed no effect on label shuffling but did on summarisation (§5).
- No significant difference between encoder-decoder and decoder-only models (abstract).
- Position-instruction prompts change the effect inconsistently, sometimes in an unintended direction (e.g. a prompt to attend to the last third raised the middle third for FlanT5-11b; §6.1.2); clustering shows the model matters more than the prompt (ARI 0.18–0.39 by model versus about 0 by prompt; §6.1, Table 2).
- Chain-of-thought mitigated the effect in most scenarios but did not eliminate it; Solar-11b and Llama2-13b behaved differently from other models (§6.2, Table 3).

## Claim verification

Checked on 2026-12-11 against the published ACL Anthology PDF (Findings of ACL 2025); the passages below also appear unchanged in arXiv v1.

| Claim ID | Claim | Locator | Verbatim passage | Support | Direction |
|---|---|---|---|---|---|
| C1 | Serial position effects are widespread across tasks and models, though their intensity varies. | Abstract | "Our extensive testing across various tasks and models confirms the widespread occurrence of these effects, although their intensity varies." | supports | negative |
| C2 | Primacy is the most common effect, in 73 of 104 model-task instances. | §5, Fig. 3 | "the primacy effect is the most common across all models and tasks, appearing in 73 out of 104 instances" | supports | negative |
| C3 | For label shuffling, a primacy, recency or middle effect is flagged when the first, last or middle third of labels accounts for more than 40% of predictions. | §4.1 | "To identify SPE, we analyze the cumulative distribution of predicted labels across our experiments. We define a primacy effect (P) as occurring when the first third of the labels account for more than 40% of the predictions. Similarly, a recency effect (R) is identified if the last third exceeds 40% of predictions. We also define a middle effect (M) when the middle third of labels reaches this threshold." | supports | not_directional |
| C4 | Recency is clearly visible when summarising 5 articles, but with 20 articles it is too subtle to meet the detection criterion. | §5 | "in the Summ5 setup, which only involves 5 articles, the recency effect is clearly visible. However, in the Summ20 scenario with 20 articles, the effect, while still present, is too subtle to meet our identification criteria" | supports | mixed |
| C5 | GPT-4-0125-preview showed no effect in label shuffling but did in summarisation. | §5 | "GPT-4-0125-preview did not show any SPE in label shuffling tasks, although it was present in summarization tasks" | supports | mixed |
| C6 | No significant difference was found between encoder-decoder and decoder-only models. | §1 | "we found no significant difference in the presence of SPE between encoder-decoder and decoder-only models" | supports | null_effect |
| C7 | Position-instruction prompts can push the effect in an unintended direction. | §6.1.2 | "although the Last1 prompt was intended to focus attention on the last third of the input, it inadvertently increased the prominence of labels in the middle section" | supports | negative |
| C8 | A clustering reaching ARI 0.18 to 0.39 shows a moderate association with the predicted-label distributions, which the authors read as model architecture influencing them more than prompt design. | §6.1.2, Table 2 (this sentence begins "In contrast, the model-based" before a page break; text extraction places it out of order) | "clustering achieves ARI values ranging from 0.18 to 0.39 ... Although these scores are far from the perfect match ARI of 1, they indicate a moderate association with the distribution of the predicted labels. This difference highlights the more substantial influence of model architecture over prompt design in shaping the label distribution outcomes in our experiments." | supports | not_directional |
| C9 | Chain-of-thought mitigates the effect in most scenarios but does not eliminate it. | §6.2, Table 3 | "CoT, with its directive to thoroughly analyze all options, can mitigate SPE in LLMs for most scenarios, although it does not completely eliminate it" | supports | mixed |
| C10 | The authors note that the observed effects could depend on their task-specific prompt designs. | §8.3 | "All our experiments were conducted using prompts specifically designed for each task. Although these prompts were carefully crafted and informed by previous research, the sensitivity of LLMs to prompt nuances means that the observed SPE could potentially be influenced by the specific designs used." | supports | not_directional |
| C11 | Clustering by prompt gives an ARI near 0, close to random guessing. | §6.1.2, Table 2 | "The data presented in Table 2 reveal that the Adjusted Rand Index between model-based clusters and prompt-based clusters are notably distinct. The ARI for prompt-based clustering groups approaches 0, suggesting that the prompt-based groupings nearly equate to random guessing in terms of their correlation with the true clustering of the distributions." | supports | null_effect |

*Blind check (2026-12-11).* An independent judge, shown only each claim and its verbatim passage, re-checked every row in a second pass after the first pass's disagreements were fixed by lengthening passages or narrowing claims. It agreed on support for every row; two direction labels were changed to the judge's.

## Limitations

- Empirical thresholds sometimes misclassify (§8.1); English only (§8.2); results may depend on prompt design (§8.3).
- Positions are list items in one prompt, not extended exposure to coherent bodies of thought.
- Model snapshots are now dated.

## Critical assessment

*Interpretation (mine).* Primacy is the modal in-context position effect across many models, which gives a prior for Elio's experiment: when two frameworks are presented within one context, the first may be over-weighted. But "position effect" here means differential use of items in a single prompt; it says nothing about whether the over-weighted item changes how later items are *interpreted*. The weak, model-specific mitigations are a warning that instructing an agent to "weigh both equally" is unlikely to remove an order effect.

## Relevance to Elio

- Gives a baseline expectation (primacy more common than recency, model-dependent) for the in-context arm of [[03 - Experiments/Intellectual Development/Experiment - Exposure Order and Interpretation]].
- Contrasts with [[Evidence Integration and Order Effects - Kawada and Kellis 2026]], which measures recency weighting for sequential evidence messages: the direction of order effects depends on task and format.
- Relates to [[02 - Research/Memory and Context/Lost in the Middle - Liu et al. 2024]].

## Useful quotations or passages

- "the primacy effect is the most common across all models and tasks, appearing in 73 out of 104 instances" (§5).
- "the observed SPE could potentially be influenced by the specific designs used" (§8.3).

## Related

- [[02 - Research/Learning and Development/Literature Synthesis - Exposure Order and Path Dependence]]
- [[Premise Order Effects in Reasoning - Chen et al. 2024]]
