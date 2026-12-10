---
title: "OMNI - Zhang et al. 2023"
type: literature
status: investigating
created: 2026-12-10
updated: 2026-12-10
authors: [Jenny Zhang, Joel Lehman, Kenneth Stanley, Jeff Clune]
year: 2023
doi: 10.48550/arXiv.2306.01711
url: https://arxiv.org/abs/2306.01711
tags: [open-endedness, intrinsic-motivation, curriculum-learning, foundation-models, interestingness, goal-generation]
related: []
---

# OMNI - Zhang et al. 2023

## Citation
Zhang, J., Lehman, J., Stanley, K., & Clune, J. (2023). *OMNI: Open-endedness via Models of human Notions of Interestingness.* arXiv:2306.01711 [cs.AI], v3 (15 Feb 2024). https://arxiv.org/abs/2306.01711. Accessed: 2026-12-10. Publication at ICLR 2024 is `unverified`: the arXiv page and the text read list no venue.

**Verification (2026-12-10):** Read the arXiv v3 HTML full text (main text and Appendices R and S) through an automated fetch-and-extract tool, not by direct reading of the PDF. The figures below are as that tool transcribed them from the results tables; they were not cross-checked against the PDF. Quotations are short and were returned verbatim by the tool. Conclusions are held at correspondingly lower confidence.

## Research question
Open-ended learning needs to choose what to learn next from a practically infinite space of learnable tasks, many of them trivial variants. Can a foundation model act as a "model of interestingness" (MoI) that steers an agent towards tasks that are both learnable and interesting to humans?

## Method
- **Learning-progress (LP) curriculum** assigns task sampling rates from bidirectional learning progress.
- **Model of interestingness:** a few-shot-prompted foundation model (GPT-3 Davinci for Crafter, GPT-4 for BabyAI) is shown tasks the agent already does well and labels candidate tasks as interesting or boring; boring tasks have their sampling weight multiplied by 0.001.
- **Infinite task spaces (AI2-THOR):** GPT-4 proposes new tasks together with code that checks task completion.
- **Environments:** Crafter (15 interesting, 90 boring and 1023 "extremely challenging" tasks); BabyAI (1364 tasks); AI2-THOR kitchen (open task space).
- **Baselines:** uniform sampling, LP only, OMNI (LP + MoI), and an oracle MoI. 10 seeds per method; medians with 95% bootstrap confidence intervals.

## Main findings
- **Crafter (median tasks learned):** uniform 4, LP 55, OMNI 82; interesting tasks learned 3, 9, 14 respectively (14 is all of them).
- **BabyAI:** uniform 1, LP 4, OMNI 8 tasks learned.
- **AI2-THOR:** uniform 0, LP 2, OMNI 13 tasks learned (success threshold 0.6, 1M steps).
- OMNI vs LP differences are reported significant in Crafter and BabyAI (Mann-Whitney U, p < 1e-3), and OMNI is reported close to the oracle MoI.
- The authors' interpretation: OMNI "is not distracted by uninteresting yet learnable tasks" (§4.3).

## Limitations
Stated: optimising against the MoI risks Goodhart effects, so that "interestingness" as judged by the model stops tracking real interestingness; they propose human feedback on the MoI ("Open-Endedness with Human Feedback"). LP is estimated statistically; foundation-model judgement of LP is only previewed qualitatively (Appendix R). Appendix S describes tensions between open-endedness and safety: unpredictable outcomes "misaligned with human values and expectations", with safe use left as "an open research question". Identified: interestingness is borrowed from the foundation model's training distribution, so it reflects population-level human taste rather than any agent's own values; environments are games and simulated households; the MoI is a classifier over a task list, not a judge of whether to act at all.

## Critical assessment
*Interpretation.* OMNI shows that a language model's judgement can make goal selection far more efficient than learning progress alone, in settings where "interesting" roughly means "a human would find this a meaningfully different skill". For Elio it is a working example of an LLM scoring *which* candidate activity is worth doing relative to what has already been done, which is one half of the self-initiated activity problem. The other half, whether to do anything at all, is outside its scope. The Goodhart warning is the most transferable point: any LLM-based "is this worthwhile?" judge inside Elio will be optimised against by Elio's own activity generation.

## Relevance to Elio
- Candidate mechanism for the "avoid repetitive or low-value activity" criterion in [[03 - Experiments/Agency/Experiment - Self-Initiated Activity|Experiment - Self-Initiated Activity]]: score proposed activities for novelty relative to a record of past activity (hypothesis).
- Tension with [[01 - Vision & Philosophy/Intellectual Independence|Intellectual Independence]]: a "human notion of interestingness" taken from a model's training data is an external taste, not Elio's own values (interpretation).
- Shares authors and the open-endedness programme with [[Darwin Godel Machine - Zhang et al. 2025]] and [[The AI Scientist - Lu et al. 2024]].

## Useful quotations or passages
- "OMNI is not distracted by uninteresting yet learnable tasks, and focuses on the interesting tasks only" (§4.3).
- "it remains an open research question how to explore and take advantage of such algorithms in a safe, value-aligned way" (Appendix S).

## Related
- [[Autotelic Agents Survey - Colas et al. 2022]]
- [[Voyager - Wang et al. 2023]]
- [[Literature Synthesis - Self-Initiated Activity and Intention Persistence]]
