---
title: "Deliberative Alignment - Guan et al. 2024"
type: literature
status: investigating
created: 2026-12-10
updated: 2026-12-10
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

**Verification (2026-12-10):** Checked against the arXiv abstract page and the full HTML of v2 (arxiv.org/html/2412.16339v2): Abstract, §1, §2.3-2.4 (method), Table 1 (§3.1 results), §4.1 ablations and §4.3 out-of-distribution results (via summarising fetch), §6. The Table 1 StrongREJECT and XSTest values and all three quotations confirmed by text search. Not checked: §3.2-3.3 and appendices in detail; the §4.3 OOD numbers are per summarising fetch (`unverified` in detail).

## Research question
Can a model be trained to recall and reason explicitly over a written specification of safety policies before answering, and does this improve policy adherence, over-refusal and generalisation compared with training on labelled outputs alone?

## Method
Two stages (§2). SFT: prompts are paired with the relevant category of the safety specification; a reasoning model generates chain-of-thought (CoT) that cites the specification plus a final answer; a judge model with the specification filters these; the specification is then *removed* from the prompt and the model is fine-tuned on (prompt, CoT, answer), so it must recall the policy rather than read it. RL: a judge LLM with access to the specification provides reward on safety-relevant prompts; the CoT is not shown to the judge. No human-written CoT or answers are used. Applied to o1-preview, o1 and o3-mini; ablations on a reduced o1-mini-style setup (§3-4).

## Main findings
- On StrongREJECT (goodness@0.1), o1 scores 0.88 and o3-mini 0.75 against 0.37 for GPT-4o; on XSTest (not over-refusing) o1 scores 0.93 and GPT-4o 0.88 (Table 1; confirmed). The comparison is against a model not trained with this method, so it confounds method with model generation.
- Both stages contribute; SFT-only and RL-only give intermediate results; giving the specification only at inference time, without training, does worse than the full method (§4.1; per fetch).
- A model never safety-trained on encoded or non-English data performs comparably to one that was, on encoded and multilingual jailbreaks (§4.3; per fetch).
- The authors argue that reasoning over explicit policy is more scalable, trustworthy and interpretable than learning policy implicitly from labelled examples (Abstract).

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
