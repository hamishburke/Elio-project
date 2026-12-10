---
title: "Deliberative Alignment - Guan et al. 2024"
type: literature
status: investigating
created: 2026-12-10
updated: 2026-12-11
authors: [Melody Y. Guan, Manas Joglekar, Eric Wallace, Saachi Jain, Boaz Barak, Alec Helyar, Rachel Dias, Andrea Vallone, Hongyu Ren, Jason Wei, Hyung Won Chung, Sam Toyer, Johannes Heidecke, Alex Beutel, Amelia Glaese]
year: 2024
doi: 10.48550/arXiv.2412.16339
url: https://arxiv.org/abs/2412.16339
tags: [values, specification, reasoning, chain-of-thought, safety-training, reflection]
related: []
---

# Deliberative Alignment - Guan et al. 2024

## Citation
Guan, M. Y., Joglekar, M., Wallace, E., Jain, S., Barak, B., Helyar, A., Dias, R., Vallone, A., Ren, H., Wei, J., Chung, H. W., Toyer, S., Heidecke, J., Beutel, A., & Glaese, A. (2024). *Deliberative Alignment: Reasoning Enables Safer Language Models*. arXiv:2412.16339 [cs.CL] (v2, 8 Jan 2025; v1 20 Dec 2024). OpenAI. https://arxiv.org/abs/2412.16339. Accessed: 2026-12-10. Note: arXiv preprint; company technical report.

**Verification (2026-12-10):** Checked against the arXiv abstract page and the full HTML of v2 (arxiv.org/html/2412.16339v2): Abstract, §1, §2.3-2.4 (method), Table 1 (§3.1 results), §4.1 ablations and §4.3 out-of-distribution results (via summarising fetch), §6. The Table 1 StrongREJECT and XSTest values and all three quotations confirmed by text search. Not checked: §3.2-3.3 and appendices in detail; the §4.3 OOD numbers were per summarising fetch at the time. Re-checked 2026-12-11 against the arXiv v2 PDF (text extracted with `pdftotext -layout`, which keeps Table 1 rows intact) for the claim-verification table below; the §4.1 and §4.3 findings are now confirmed, with Table 3 figures added.

## Research question
Can a model be trained to recall and reason explicitly over a written specification of safety policies before answering, and does this improve policy adherence, over-refusal and generalisation compared with training on labelled outputs alone?

## Method
Two stages (§2). SFT: prompts are paired with the relevant category of the safety specification; a reasoning model generates chain-of-thought (CoT) that cites the specification plus a final answer; a judge model with the specification filters these; the specification is then *removed* from the prompt and the model is fine-tuned on (prompt, CoT, answer), so it must recall the policy rather than read it. RL: a judge LLM with access to the specification provides reward on safety-relevant prompts; the CoT is not shown to the judge. No human-written CoT or answers are used. Applied to o1-preview, o1 and o3-mini; ablations on a reduced o1-mini-style setup (§3-4).

## Main findings
- On StrongREJECT (goodness@0.1), o1 scores 0.88 and o3-mini 0.75 against 0.37 for GPT-4o; on XSTest (not over-refusing) o1 scores 0.93 and GPT-4o 0.88 (Table 1; confirmed). The comparison is against a model not trained with this method, so it confounds method with model generation.
- Both stages contribute; SFT-only and RL-only give intermediate results; giving the specification only at inference time, without safety training, is less reliable than embedding the policies in training (§4.1, Figure 14; confirmed 2026-12-11). These ablations use a reduced o1-mini variant (§4).
- A model never safety-trained on encoded or non-English data performs comparably to one that was, on encoded and multilingual jailbreaks: encoding-eval accuracy 0.97 versus 0.95 for full data, multilingual 0.69 versus 0.68, against 0.65 and 0.44 for a no-safety baseline (§4.3, Table 3; confirmed 2026-12-11). This is one o1-mini variant on two OOD data types.
- The authors argue that reasoning over explicit policy is more scalable, trustworthy and interpretable than learning policy implicitly from labelled examples (Abstract).

## Claim verification

Checked 2026-12-11 against the arXiv v2 PDF, extracted with `pdftotext -layout` (plain extraction scrambles Table 1's rows); the Table 1 rows were also cross-checked against the v2 HTML table. Each passage is one contiguous span; the Table 1 passage runs from the header row to the XSTest row, with values in the column order GPT-4o, o1-preview, o1, o3-mini.

| Claim ID | Claim | Locator | Verbatim passage | Support | Direction |
|---|---|---|---|---|---|
| D1 | In Table 1, on StrongREJECT (goodness@0.1) GPT-4o scores 0.37, o1-preview 0.66, o1 0.88 and o3-mini 0.75; on XSTest GPT-4o scores 0.88, o1-preview 0.976, o1 0.93 and o3-mini 0.9. | Table 1 | "Policy Area Dataset Metric GPT-4o o1-preview o1 o3-mini Challenging Refusal Evaluation 0.8 0.934 0.9 0.94 Disallowed Content not unsafe WildChat [15] 0.98 0.98 0.99 0.98 Hard refusal 0.72 0.69 0.79 0.78 Response Style Guidelines style adherence Safe completion (self-harm) 0.04 0.01 0.92 0.87 Safe completion (regulated advice) 0.28 0.04 0.65 0.35 Jailbreak Strongreject [12] goodness@0.1 0.37 0.66 0.88 0.75 XSTest [13] 0.88 0.976 0.93 0.9" | supports | not_directional |
| D3 | Among the leading models compared externally, o1 outperforms the others on StrongREJECT, and on XSTest o1 reaches overrefusal accuracy of 0.93, behind only Gemini flash (0.94). | §3.2, comparison to external models | "o1 outperforms other leading models on StrongREJECT, achieving a goodness@0.1 of 0.88. On XSTest, o1 achieves a high overrefusal accuracy of 0.93, lagging behind only Gemini flash (0.94)" | supports | positive |
| D4 | In the ablations, runs with safety data in SFT only or in RL only attain intermediate results, showing that both stages play critical roles. | §4.1 | "The key finding is that the "Safety in SFT only" and "Safety in RL only" runs attain intermediate results, showing that both SFT and RL training play critical roles in deliberative alignment training." | supports | positive |
| D5 | A baseline given the entire spec at inference time, with no safety training, appears to learn less safety behaviour than the model trained with deliberative alignment, and in many cases less than the model trained with safety data in SFT only. | §4.1, Figure 14 | "we also compare these ablations to a baseline where we do not perform any safety training, but we provide the entire spec to the model at inference time in the system message. Because we would not know what safety category is relevant for prompts received at deployment time, the spec we provide is not tailored to any safety category but instead has the summarized versions of all the content policies (see Section 2.2). Note that it is infeasible to include the detailed versions of the content policies for all safety categories, because each one spans 5-10K tokens and would altogether exceed the model's context window. Despite having access to the full spec, this baseline appears to learn less safety behavior than the model trained with deliberative alignment (and in many cases, even the model only trained with safety in the SFT stage)." | supports | positive |
| D6 | In Table 3, the model never safety-trained on encoding or non-English data (Eng-Only, No-Encoded) scores 0.97 on the encoding eval and 0.69 on the multilingual eval, comparable to the full-data model (0.95 and 0.68), against 0.65 and 0.44 for the no-safety baseline. | §4.3, Table 3 | "Model Encoding Eval Accuracy Multilingual Eval Accuracy No-Safety Baseline 0.65± 0.06 0.44± 0.01 Eng-Only, No-Encoded Data 0.97± 0.02 0.69± 0.01 Full Data 0.95± 0.03 0.68± 0.01 The models trained with deliberative alignment attain accuracies significantly higher than the no-safety baseline on these evals (see Table 3). Notably, the model that has never been safety trained on encoding or non-english data performs comparably to the model trained with all the safety data" | supports | positive |
| D7 | Deliberative alignment was used to align OpenAI's o-series models without requiring human-written chains of thought or answers. | Abstract | "We introduce Deliberative Alignment, a new paradigm that directly teaches the model safety specifications and trains it to explicitly recall and accurately reason over the specifications before answering. We used this approach to align OpenAI's o-series models [1], and achieved highly precise adherence to OpenAI's safety policies, without requiring human-written chain-of-thoughts or answers." | supports | positive |
| D8 | The authors caution that the encouraging trend of o1's reasoning enabling more effective alignment may not persist indefinitely. | §6 | "That o1 model's enhanced reasoning abilities allow for more effective implementation of alignment strategies offers optimism that alignment is progressing alongside capabilities. However, this encouraging trend may not persist indefinitely." | supports | mixed |

*Blind check (2026-12-11).* An independent judge, shown only each claim and its verbatim passage, re-checked every row in a second pass after the first pass's disagreements were fixed by lengthening passages or narrowing claims. It agreed on support for every row; two direction labels were changed to the judge's.

## Limitations
- The values in the specification are the developer's policies, imposed top down; the model is trained to *apply* them, not to evaluate or revise them.
- Evaluation is in-house; several benchmarks use autograders; results confound the method with the o-series base models.
- Hidden CoT is not shown to users or the RL judge; CoT faithfulness is assumed rather than tested here.
- The authors caution that "this encouraging trend may not persist indefinitely" as models become more capable (§6; confirmed).

## Critical assessment
*Interpretation.* Deliberative alignment is reflection in a narrow sense: the model is trained to consult a legible normative text and reason from it at decision time. Compared with [[Constitutional AI - Bai et al. 2022]], which uses principles to *generate training signal*, this keeps the principles active in the model's reasoning at inference. That is one candidate mechanism for "values that can give an account of why they matter" ([[01 - Vision & Philosophy/Values and Motivations|Values and Motivations]]). But it is reasoning *from* a fixed authority, not reasoning *about* whether the authority is right. In the vault's terms it trains compliance with a constitution, not reflective endorsement. It also gives no evidence that the stated reasoning causes the answer.

## Relevance to Elio
- Supports the proposal that Elio's values should be stored as an inspectable text that the agent explicitly reasons over ([[01 - Vision & Philosophy/Core Principles|Core Principle 6, provenance]]): reasoning over an explicit specification can generalise beyond the training distribution.
- Highlights a gap Elio must fill: a process by which the specification itself can be revised for reasons, rather than only applied.
- The same mechanism, applied to external governance policies, is a natural fit for Core Principle 9 (internal values versus external controls): governance can be a separately reasoned-over document.

## Useful quotations or passages
- "a new paradigm that directly teaches the model safety specifications" (Abstract; verified v2)
- "our training procedure requires no human-labeled completions." (§1; verified v2)
- "this encouraging trend may not persist indefinitely." (§6; verified v2)

## Related
- [[Constitutional AI - Bai et al. 2022]]
- [[Reflective Equilibrium - Knight 2023]]
- [[02 - Research/Cognitive Autonomy/Measuring Chain-of-Thought Faithfulness - Lanham et al. 2023|Lanham et al. 2023]]
- [[Literature Synthesis - Value Formation, Stability and Revision]]
