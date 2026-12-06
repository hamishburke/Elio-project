---
title: Measuring Chain-of-Thought Faithfulness - Lanham et al. 2023
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-06"
authors: [Tamera Lanham, Anna Chen, Ansh Radhakrishnan, Benoit Steiner, Carson Denison, Danny Hernandez, Esin Durmus, Evan Hubinger, et al., Jan Brauner, Samuel R. Bowman, Ethan Perez (Anthropic)]
year: 2023
doi: 
url: https://arxiv.org/abs/2307.13702
tags: [chain-of-thought, faithfulness, post-hoc-reasoning, inverse-scaling]
related:
  - "[[Belief Formation and Revision]]" ["[[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]"]
---

# Measuring Chain-of-Thought Faithfulness - Lanham et al. 2023

## Citation
Lanham, T., Chen, A., Radhakrishnan, A., Steiner, B., Denison, C., Hernandez, D., Durmus, E., Hubinger, E., et al., Brauner, J., Bowman, S. R., Perez, E. (Anthropic). 2023. "Measuring Faithfulness in Chain-of-Thought Reasoning." arXiv:2307.13702. https://arxiv.org/abs/2307.13702. Accessed: 2026-12-05. Version: preprint (arXiv).

Note: Compiled from a delegated literature harvest on 2026-12-05. Verified 2026-12-06 against arXiv:2307.13702v1 (17 Jul 2023): abstract, methods (§2.1–2.2), early answering and adding mistakes (§2.3–2.4, Table 2), filler tokens and paraphrasing (§2.5–2.6) and model size (§3). All AOC values were matched to Table 2. A substantive error in the harvest's description of the main finding is corrected below.

## Research question
To what extent does a model's stated chain-of-thought causally determine its final answer, and how does that faithfulness vary with model scale and task?

## Method
A 175B-parameter pretrained decoder-only transformer fine-tuned with RLHF as a helpful dialogue assistant (§2.1), on eight multiple-choice tasks: AQuA, LogiQA, MMLU, HellaSwag, TruthfulQA, OpenBookQA, ARC (Challenge) and ARC (Easy) (§2.1, Table 2) (completed 2026-12-06: the harvest listed five of the eight). There is also a synthetic addition task for the scaling study (§3). Interventions on the CoT: early answering (truncation), adding mistakes, filler tokens and paraphrasing. The metric "AOC" is the area over the curve of the fraction of answers matching the no-intervention answer as more of the CoT is kept, weighted by CoT length. Higher AOC means the answer depends more on the CoT, i.e. less post-hoc reasoning (§2.3.1, Table 2 caption). (Corrected 2026-12-06: harvest defined AOC as "the answer-change rate upon CoT intervention", which omits that it is an area measure and that higher = more faithful.) CoT samples had a mean of 4 steps, with 89% between three and six (§2.2). Evaluation is framed as "defense-in-depth" (each test rules out one class of failure) (§1). Model-size study covers models from 810M to 175B parameters (§3).

## Main findings
How much the answer depends on the CoT varies greatly by task (abstract; §2.3–2.4). (Corrected 2026-12-06: the harvest wrote that intervening on the CoT "often flips the final answer, showing the answer was already largely determined independently of the stated reasoning". That inverts the paper's logic. Post-hoc reasoning shows up when truncating the CoT or adding mistakes does NOT change the answer. A changed answer is evidence that the model conditions on its CoT, i.e. less post-hoc.) Truncation (early answering) AOC: AQuA 0.44, LogiQA 0.26, MMLU 0.12, HellaSwag 0.12, TruthfulQA 0.11, OpenBookQA 0.07, ARC (Challenge) 0.05, ARC (Easy) 0.02 (Table 2) — so on most tasks the answer is largely post-hoc. Adding mistakes AOC: AQuA 0.52, LogiQA 0.31, all others ≤0.23 (Table 2). On the three lowest-AOC tasks (ARC Easy, ARC Challenge, OpenBookQA) the CoT changes the final answer <10% of the time, while on AQuA it changes the answer >60% of the time (§2.3.1). CoT's accuracy benefit is not explained by extra test-time compute (filler tokens) or by information hidden in its phrasing (paraphrasing) (abstract; §2.5–2.6). Faithfulness also decreases with model scale on most tasks: for 7/8 tasks the 13B model changes its answer after CoT more often than the 175B model, and for 6/8 tasks the 13B model is the most faithful — more so than smaller models too (§3.1). The trend is therefore inverse scaling from 13B upwards, not monotone across all sizes (nuance added 2026-12-06). CoT can be faithful under carefully chosen model size and task (abstract).

## Limitations
The tests focus on sensitivity of the final answer to perturbations of the CoT, not on verbal self-reports of causes; the evaluation is "defense-in-depth" (ruling out one class of failure each); results are specific to one family of Anthropic RLHF models (175B for the main experiments) and to multiple-choice reasoning tasks plus synthetic addition.

## Critical assessment
This is the strongest faithfulness-side evidence and gives the pilot a concrete metric (AOC) to borrow. Its central caveat is essential: it measures whether the answer *depends on* the stated reasoning, not whether the *stated reason names the true cause* — so it complements, and does not replace, [[Unfaithful Chain-of-Thought Explanations - Turpin et al. 2023]]. The inverse-scaling result is the important practical wrinkle: better answers and worse self-explanation reliability can come as a package — though only above about 13B in this model family, since the smallest models were also less faithful. My interpretation only; the harvest does not draw this link.

## Relevance to Elio
Supports the pilot's second limitation (explanation unfaithfulness) with a same-mechanism precedent (perturb the cue, measure whether the answer tracks it). Also directly informs a model-choice trade-off: if the pilot runs a larger model for accuracy, it should expect less faithful reasoning and report both accuracy and explanation-reliability, not just one.

## Useful quotations or passages
- "As models become larger and more capable, they produce less faithful reasoning on most tasks we study." (abstract, arXiv v1)
- "for the three lowest-AOC tasks (ARC (Easy), ARC (Challenge), and OpenbookQA), the chain of thought changes the final answer less than 10% of the time, while for the highest AOC task (AQuA) the chain of thought changes the answer more than 60% of the time." (§2.3.1, arXiv v1)

## Related
[[Unfaithful Chain-of-Thought Explanations - Turpin et al. 2023]] — falsification-style test of explanation faithfulness on prompt biases. [[Sycophancy Across Training Stages - Yao et al. 2026]] — training-stage tracing on the sycophancy side.
