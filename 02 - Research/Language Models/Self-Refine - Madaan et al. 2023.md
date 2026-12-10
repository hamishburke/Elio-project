---
title: "Self-Refine - Madaan et al. 2023"
type: literature
status: investigating
created: 2026-12-10
updated: 2026-12-11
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
- **Almost no gain on math reasoning (Table 1).** GPT-3.5 `64.1 → 64.1`, ChatGPT `74.8 → 75.0`, GPT-4 `92.9 → 93.1`. The authors attribute this to "the inability to accurately identify whether there is any error". ChatGPT's feedback said "everything looks good" on 94% of instances (§3.3). The authors also state that math gains are "much bigger (5%+)" when an external source flags incorrect answers (§3.3). *Correction (2026-12-11):* an earlier version of this note repeated that statement as a finding. The paper's own Appendix H.1 (Table 9) reports oracle-feedback gains of `4.8` points for GPT-3.5, `1.4` for ChatGPT and `0.7` for GPT-4, so the "5%+" figure is not borne out by the reported table. What the table does show is that an external correctness signal helps more than self-feedback alone (`0`, `0.2`, `0.2`).
- **Feedback quality matters (Table 2).** For example, sentiment reversal drops from `43.2` with specific feedback to `31.2` with generic feedback, and to `0` with no feedback.
- **Most failures come from the critic (§4).** In 70 manually analysed samples (35 successes and 35 failures, from Code Optimization and Math Reasoning), 33% of failures were feedback mislocating the error and 61% were feedback suggesting an inappropriate fix. Only 6% were the refiner implementing good feedback badly.
- **Weaker models fail (§4).** Vicuna-13B could not reliably produce feedback in the required format, and often repeated its output or hallucinated a conversation instead of refining.

## Claim verification

Checked on 2026-12-11 against the arXiv v2 PDF text (`pdftotext`). Table passages are cell sequences as extracted, with `...` marking omitted cells; columns are GPT-3.5, ChatGPT and GPT-4, each as base value then Self-Refine value. A first blind-judge pass (2026-12-11) judged C1–C3, C6, C7 and C9 `unresolved` because the passages did not by themselves name the dataset, condition or table columns; those passages were lengthened to include captions, headers or the sentence naming the subject, and directions were aligned to the judge's definitions. A second, independent blind pass (2026-12-11) agreed with every row.

| Claim ID | Claim | Locator | Verbatim passage | Support | Direction |
|---|---|---|---|---|---|
| C1 | With GPT-4 as base model, Self-Refine raises the dialogue-response preference score from 25.4% to 74.6%. | §3.3, Table 1 | In preference-based tasks such as Dialogue Response Generation, Sentiment Reversal, and Acronym Generation, S ELF -R EFINE leads to especially high gains. For example in Dialogue Response Generation, GPT-4 preference score improve by 49.2% – from 25.4% to 74.6%. | supports | positive |
| C2 | In Table 1, Self-Refine raises GPT-4 sentiment reversal from 3.8 to 36.2 and ChatGPT constrained generation from 44.0 to 67.0. | Table 1 | GPT-3.5 Task ChatGPT GPT-4 Base +S ELF -R EFINE Base +S ELF -R EFINE Base +S ELF -R EFINE Sentiment Reversal 8.8 30.4 (↑21.6) 11.4 43.2 (↑31.8) 3.8 36.2 (↑32.4) ... Constrained Generation 28.0 37.0 (↑9.0) 44.0 67.0 (↑23.0) 15.0 45.0 (↑30.0) Table 1: S ELF -R EFINE results on various tasks using GPT-3.5, ChatGPT, and GPT-4 as base LLM. | supports | positive |
| C3 | In Table 1, Self-Refine changes math reasoning from 64.1 to 64.1 (GPT-3.5), 74.8 to 75.0 (ChatGPT) and 92.9 to 93.1 (GPT-4). | Table 1 | GPT-3.5 Task ChatGPT GPT-4 Base +S ELF -R EFINE Base +S ELF -R EFINE Base +S ELF -R EFINE ... Math Reasoning 64.1 64.1 (0) 74.8 75.0 (↑0.2) 92.9 93.1 (↑0.2) ... Table 1: S ELF -R EFINE results on various tasks using GPT-3.5, ChatGPT, and GPT-4 as base LLM. | supports | null_effect |
| C4 | The authors attribute the small math gains to the model's inability to tell whether there is an error; ChatGPT's feedback was "everything looks good" for 94% of instances. | §3.3 | The modest performance gains in Math Reasoning can be traced back to the inability to accurately identify whether there is any error. ... (e.g., ChatGPT feedback for 94% instances is 'everything looks good') | supports | negative |
| C5 | The authors state that math gains are much bigger (5%+) when an external source identifies incorrect answers. | §3.3 | the gains with S ELF -R EFINE on Math Reasoning are much bigger (5%+) if an external source can identify if the current math answer is incorrect | supports | positive |
| C6 | With oracle feedback, Self-Refine raises math reasoning by 4.8 points for GPT-3.5, 1.4 for ChatGPT and 0.7 for GPT-4. | Appendix H.1, Table 9 | GPT-3.5 Task ChatGPT GPT-4 Base +S ELF -R EFINE Base +S ELF -R EFINE Base +S ELF -R EFINE Math Reasoning 64.1 64.1 (0) 74.8 75.0 (↑0.2) 92.9 93.1 (↑0.2) Math Reasoning (Oracle) 64.06 68.9 (↑4.8) 74.8 76.2 (↑1.4) 92.9 93.8 (↑0.7) Table 9: S ELF -R EFINE results on Math Reasoning using GPT-3.5, ChatGPT, and GPT-4 as base LLM with Oracle feedback. | supports | positive |
| C7 | In the Self-Refine feedback ablation, replacing Self-Refine's feedback with generic feedback lowers the sentiment transfer score from 43.2 to 31.2, and the task fails without feedback. | §4, Table 2 | The impact of the feedback quality Feedback quality plays a crucial role in S ELF -R EFINE. ... This effect is more pronounced in tasks like Sentiment Transfer, where changing from our feedback to generic feedback leads to a significant performance drop (43.2 to 31.2), and the task fails without feedback. | supports | negative |
| C8 | Of 70 manually analysed Self-Refine samples (35 failures), 33% of failures came from feedback mislocating the error, 61% from feedback suggesting an inappropriate fix, and 6% from the refiner implementing good feedback incorrectly. | §4 | We manually analyze 70 samples in total (35 success cases and 35 failure cases) ... When S ELF -R EFINE failed to improve the original generation, the majority of issues were due to erroneous feedback rather than faulty refinements. Specifically, 33% of unsuccessful cases were due to feedback inaccurately pinpointing the error's location, while 61% were a result of feedback suggesting an inappropriate fix. Only 6% of failures were due to the refiner incorrectly implementing good feedback. | supports | negative |
| C9 | With Vicuna-13B as base model, Self-Refine's refinement step failed: the model could not consistently produce feedback in the required format and often repeated its output or hallucinated a conversation. | §4 | we instantiated S ELF -R EFINE with Vicuna-13B ... While Vicuna-13B is capable of generating initial outputs, it struggles significantly with the refinement process. Specifically, Vicuna-13B was not able to consistently generate the feedback in the required format. ... Instead of refining its output, Vicuna-13B either repeated the same output or generated a hallucinated conversation | supports | negative |
| C10 | The authors report an average improvement of about 20% absolute in task performance. | Abstract | improving by ∼20% absolute on average in task performance | supports | positive |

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
