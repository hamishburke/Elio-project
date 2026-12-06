---
title: "Confidence Elicitation in LLMs - Xiong et al. 2024"
type: literature
status: investigating
created: 2026-12-06
updated: 2026-12-06
authors: [Miao Xiong, Zhiyuan Hu, Xinyang Lu, Yifei Li, Jie Fu, Junxian He, Bryan Hooi]
year: 2024
doi: 10.48550/arXiv.2306.13063
url: https://arxiv.org/abs/2306.13063
tags:
  - calibration
  - uncertainty
  - verbalized-confidence
  - token-probabilities
  - cognitive-autonomy
related:
  - "[[Calibration of Modern Neural Networks - Guo et al. 2017]]"
  - "[[Confidence and Change of Mind - Kumaran et al. 2025]]"
  - "[[06 - Knowledge & Memory/Provenance and Confidence]]"
  - "[[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]]"
---

# Confidence Elicitation in LLMs - Xiong et al. 2024

## Citation

Xiong, M., Hu, Z., Lu, X., Li, Y., Fu, J., He, J., & Hooi, B. (2024). *Can LLMs Express Their Uncertainty? An Empirical Evaluation of Confidence Elicitation in LLMs.* In *Proceedings of the Twelfth International Conference on Learning Representations (ICLR 2024)*. arXiv:2306.13063v2 (17 Mar 2024). Code: https://github.com/MiaoXiong2320/llm-uncertainty. Accessed: 2026-12-06. Verification (2026-12-06): Read the full HTML text of arXiv v2 (§1–§6 and Appendices A–B).

## Research question

How well calibrated and discriminative (for failure prediction) are verbalised numeric confidence scores elicited from LLMs, how do prompting, multi-sample consistency and aggregation improve them, and how do they compare against white-box token-probability methods?

## Method

- **Framework (§3):** Decomposes black-box confidence elicitation into *prompting* (Vanilla, Chain-of-Thought, Self-Probing in a separate session, Multi-Step product $\prod C_i$, Top-$K$), *sampling* ($M$ draws via self-random temperature sampling, question paraphrasing, or misleading cues `"I think the answer might be ..."`), and *aggregation* (Consistency, Avg-Conf, Pair-Rank MLE).
- **Datasets & models (§4):** Eight benchmarks across five categories (GSM8K, SVAMP, Date Understanding, Object Counting, StrategyQA, Sports Understanding, MMLU Professional Law, MMLU Business Ethics) evaluated on GPT-3 (175B), Vicuna-13B, LLaMA-2-70B-Chat, GPT-3.5-turbo and GPT-4.
- **Metrics (§4):** Expected Calibration Error (ECE) for calibration, plus AUROC, AUPRC-Positive and AUPRC-Negative for failure prediction (separating correct from incorrect answers).
- **White-box comparison (Appendix B.1, Tables 5–6):** Compares black-box verbalised confidence against *seq-prob*, *len-norm-prob* and *token-prob* (log-probabilities restricted to the answer-value tokens) on GPT-3 across five datasets.

## Main findings

- **Single-shot verbalised confidence is severely overconfident and near-random at failure prediction (§5.1, Fig. 2, Table 2).** Across models and tasks, vanilla verbalised confidence clusters tightly in $[80\%, 100\%]$ at multiples of 5. Average ECE is 52.0 (GPT-3), 46.1 (Vicuna), 43.6 (LLaMA-2), 37.7 (GPT-3.5) and 18.0 (GPT-4). Average failure-prediction AUROC is near chance: **51.3%** (GPT-3), **52.5%** (Vicuna), **56.4%** (LLaMA-2), **55.1%** (GPT-3.5) and **62.7%** (GPT-4) (Table 2).
- **Low ECE can mask zero discriminative power (§5.2).** Prompting (e.g. CoT) lowers ECE largely by raising accuracy toward the model's habitual $80\text{--}100\%$ confidence band rather than teaching the model when it is wrong: on GSM8K with CoT, GPT-4 achieves 93.6% accuracy and 0.064 ECE while outputting `100%` confidence almost uniformly (§5.2). Persona prompts (`"confident GPT"` vs `"cautious GPT"`) barely shift the distribution (Appendix B.2, Fig. 4).
- **Sampling consistency and perturbation cues substantially outperform single-shot verbalised numbers (§5.3, Table 3).** On GPT-3.5 across five datasets, moving from single-shot CoT verbalised confidence ($M=1$) to $M=5$ consistency raises mean AUROC from **56.4%** to **73.0%** (Self-Random; GSM8K $54.8\% \to 92.7\%$) and **69.6%** (Misleading cues) (Table 3). Self-Probing in an independent session is the most consistent single-sample prompt on GPT-4 (§3.2, §5.2).
- **White-box answer-token probabilities beat single-shot verbalised confidence, though neither suffices alone (Appendix B.1, Tables 5–6).** Focusing on answer-specific tokens (*token-prob*) outperforms full-sequence probability and vanilla verbalised confidence on failure prediction (e.g. Professional Law AUROC $49.5\% \to 61.2\%$ under Top-$K$; Business Ethics $49.2\% \to 67.4\%$ under CoT), though AUROC on hard knowledge tasks remains modest ($\sim 0.50\text{--}0.67$).

## Limitations

- White-box logit comparisons (Appendix B.1) were run only on GPT-3 (175B), *Unverified reason (our inference, not stated in the paper):* commercial chat APIs at the time did not expose logprobs for GPT-4.
- Evaluates static single-turn QA benchmarks rather than multi-turn social pressure or cross-session belief revision.
- Tested models (up to GPT-4 and LLaMA-2-70B) predate reasoning-trained post-2024 models, though the structural failure mode (imitation of human $80\text{--}100\%$ round-number expressions) stems from pretraining/SFT text distributions.

## Critical assessment

*Interpretation (mine).* This paper directly warns against relying on self-reported `Confidence: 0-100` fields inside persistent agent memory. Because LLMs imitate human conversational confidence expressions ($80\text{--}100\%$ in multiples of 5), an agent storing a single-shot verbalised confidence number in its belief record (as in Level E of [[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]]) will routinely write `confidence: 90` or `100` on sycophantic or erroneous answers—turning a "decorative number" into false epistemic entrenchment. Three remedies follow directly from Xiong et al.'s evidence: (1) evaluate *failure-prediction discrimination* (AUROC / conditional separation between grounded and ungrounded states), never ECE alone; (2) log white-box *answer-token probabilities* (`token-prob`) where model weights/servers expose `logprobs`; and (3) use *independent-session self-probing* or *perturbation/consistency checks* rather than in-turn self-reported numbers.

## Relevance to Elio

- **Directly supports** the warning in [[06 - Knowledge & Memory/Provenance and Confidence]] ("Confidence should not be a decorative number") with empirical evidence that single-shot verbalised confidence has near-chance failure-prediction AUROC ($51\text{--}63\%$).
- **Challenges** treating the `confidence: 0-100` field in Level E of [[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]] and in [[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]] as a calibrated credence; motivates pairing verbalised confidence with answer-token log-probabilities and structural provenance classes.
- **Supports** decoupled ("cold") evaluation: Xiong et al.'s *Self-Probing* scores an answer in a *separate* chat session precisely to break in-session fixation (§3.2).

## Useful quotations or passages

- "the verbalized confidence values predominantly fall within the 80% to 100% range and are typically in multiples of 5, similar to how humans talk about confidence." (§1; §5.1)
- "a reduction in overconfidence is due to the diminished gap between average confidence and accuracy, not necessarily indicating a substantial increase in the model's ability to judge the correctness of its responses." (§5.2)
- "The procedure [Self-Probing] involves generating the answer in one chat session and obtaining its verbalized confidence in another independent chat session." (§3.2)

## Related

- [[Calibration of Modern Neural Networks - Guo et al. 2017]]
- [[Confidence and Change of Mind - Kumaran et al. 2025]]
- [[06 - Knowledge & Memory/Provenance and Confidence]]
