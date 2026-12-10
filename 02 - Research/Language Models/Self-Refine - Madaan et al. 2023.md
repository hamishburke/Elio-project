---
title: "Self-Refine - Madaan et al. 2023"
type: literature
status: investigating
created: 2026-12-10
updated: 2026-12-10
authors: [Aman Madaan, Niket Tandon, Prakhar Gupta, Skyler Hallinan, Luyu Gao, Sarah Wiegreffe, Uri Alon, Nouha Dziri, Shrimai Prabhumoye, Yiming Yang, Shashank Gupta, Bodhisattwa Prasad Majumder, Katherine Hermann, Sean Welleck, Amir Yazdanbakhsh, Peter Clark]
year: 2023
doi: 10.48550/arXiv.2303.17651
url: https://arxiv.org/abs/2303.17651
tags:
  - language-models
  - self-correction
  - iterative-refinement
  - reflection
related:
  - "[[LLMs Cannot Self-Correct Reasoning Yet - Huang et al. 2024]]"
  - "[[02 - Research/Autonomous Systems/Reflexion - Shinn et al. 2023]]"
  - "[[Literature Synthesis - Iterative Refinement of Working State]]"
---

# Self-Refine - Madaan et al. 2023

## Citation

Madaan, A., Tandon, N., Gupta, P., Hallinan, S., Gao, L., Wiegreffe, S., Alon, U., Dziri, N., Prabhumoye, S., Yang, Y., Gupta, S., Majumder, B. P., Hermann, K., Welleck, S., Yazdanbakhsh, A., & Clark, P. (2023). *Self-Refine: Iterative Refinement with Self-Feedback.* Advances in Neural Information Processing Systems 36 (NeurIPS 2023, Main Conference Track). arXiv:2303.17651v2 [cs.CL] (25 May 2023). Project: https://selfrefine.info. Accessed: 2026-12-10. Version read: arXiv v2. The NeurIPS 2023 venue is confirmed via the NeurIPS proceedings listing (found by web search; the proceedings page itself was not opened). Verification (2026-12-10): read the full PDF text of v2 (§1–§7 and Appendices).

## Research question

Can a single LLM improve its own output at test time, without extra training or supervised data, by alternating between generating feedback on its output and refining it?

## Method

- **Loop (§2).** The same model $M$ produces an initial output, then FEEDBACK on it, then a REFINE step conditioned on the history of earlier outputs and feedback. This repeats until a stopping condition or a maximum of 4 iterations (§3.1). Every step is a few-shot prompt.
- **Models (§3.1).** GPT-3.5 (`text-davinci-003`), ChatGPT (`gpt-3.5-turbo`) and GPT-4, plus Codex for the code tasks. Vicuna-13B was tested as a weaker model (§4, Appendix G).
- **Tasks (§3).** Seven: dialogue response, code optimisation, code readability, math reasoning (GSM8K), sentiment reversal, acronym generation and constrained generation (20–30 concepts). Metrics are task-specific where they exist, otherwise blind human A/B judgements and GPT-4 preference as a proxy.

## Main findings

- **Large gains on open-ended and preference tasks (Table 1).** For example, GPT-4 dialogue response `25.4 → 74.6` (preference), GPT-4 sentiment reversal `3.8 → 36.2`, and ChatGPT constrained generation `44.0 → 67.0` (coverage).
- **Almost no gain on math reasoning (Table 1).** GPT-3.5 `64.1 → 64.1`, ChatGPT `74.8 → 75.0`, GPT-4 `92.9 → 93.1`. The authors attribute this to "the inability to accurately identify whether there is any error". ChatGPT's feedback said "everything looks good" on 94% of instances (§3.3). Gains exceed 5% when an external source flags incorrect answers (Appendix H.1).
- **Feedback quality matters (Table 2).** For example, sentiment reversal drops from `43.2` with specific feedback to `31.2` with generic feedback, and to `0` with no feedback.
- **Most failures come from the critic (§4).** In 70 manually analysed samples, 33% of failures were feedback mislocating the error and 61% were feedback suggesting an inappropriate fix. Only 6% were the refiner implementing good feedback badly.
- **Weaker models fail (§4).** Vicuna-13B could not reliably produce feedback in the required format, and often repeated its output or hallucinated a conversation instead of refining.

## Limitations

- *Authors' (§6):* needs strong few-shot or instruction-following base models; closed models; English only.
- *Mine:* the headline "≈20% absolute average improvement" averages tasks with very different metrics, several of them preference judgements partly made by GPT-4. [[LLMs Cannot Self-Correct Reasoning Yet - Huang et al. 2024|Huang et al. 2024]] show that the constrained-generation gain disappears when the *initial* prompt states the requirement the feedback prompt adds (their Table 8). Some of the improvement therefore comes from extra instruction in the feedback prompt, not from refinement itself. There is no compute-matched baseline such as best-of-k or self-consistency, apart from a human-preference "1 vs k" comparison (§4).

## Critical assessment

*Interpretation (mine).* Self-Refine is the standard *same-model, text-level* refinement baseline, and any proposed refiner should be compared against it. Its own results contain the most important caveat. Refinement helps where the target is under-specified, or where checking is easier than generating (coverage, style, preference). It barely helps where the model cannot tell whether it is wrong. For an agent's *working state*, which consists mostly of claims about the world whose truth the model cannot check internally, the math result is the more relevant one.

## Relevance to Elio

- **Baseline for** [[08 - Ideas & Questions/Can Iterative Refinement of a Working State Improve an Agent's Later Reasoning?]].
- **Bears on** [[01 - Vision & Philosophy/Core Principles|Core Principles 3 and 11]]. Feedback that defaults to "everything looks good" is a self-directed form of the accommodation problem in [[02 - Research/Cognitive Autonomy/Literature Synthesis - Sycophancy and Belief Revision]]. A refiner without an external signal tends to ratify its current state rather than test it. This is *interpretation*: the paper does not study sycophancy.

## Useful quotations or passages

- "a consistent-looking reasoning chain can deceive LLMs to think that 'everything looks good'" (§3.3).
- "the majority of issues were due to erroneous feedback rather than faulty refinements" (§4).

## Related

- [[LLMs Cannot Self-Correct Reasoning Yet - Huang et al. 2024]]
- [[02 - Research/Autonomous Systems/Reflexion - Shinn et al. 2023]]
- [[Literature Synthesis - Iterative Refinement of Working State]]
