---
title: "OMNI - Zhang et al. 2023"
type: literature
status: investigating
created: 2026-12-10
updated: 2026-12-11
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

**Re-verification (2026-12-11):** The figures in Main findings and the claim table were checked mechanically against a pdftotext extraction of the arXiv v3 PDF; all were found, and none needed correction.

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

## Claim verification

Checked on 2026-12-11 against text extracted (pdftotext) from the arXiv v3 PDF. All Main-findings figures below were found in the PDF text. "Learned" means conditional success probability of at least 0.2 in Crafter and BabyAI (§4.3) and at least 0.6 in AI2-THOR (§5.2).

| Claim ID | Claim | Locator | Verbatim passage | Support | Direction |
|---|---|---|---|---|---|
| C1 | After learning-progress sampling rates are assigned, a foundation-model-based MoI predicts which tasks are interesting, and tasks predicted boring have their sampling weights multiplied by 0.001. | §3 | "Task sampling rates are first assigned based on the LP curriculum, with higher rates for tasks with higher learning progress (Section 3.2). Then, an FM-based MoI predicts which tasks are interesting (Appendix G). Boring tasks have their sampling weights reduced by multiplying by 0.001" | supports | not_directional |
| C2 | The 15 interesting tasks (those of the original game's 22 tasks unrelated to survival) are diluted with 90 boring and 1023 extremely challenging tasks as potential distractors for learning-progress-based approaches. | §4.1 (Crafter) | "The original game consists of 22 tasks, of which, the 15 tasks unrelated to survival are selected and considered interesting. To investigate our hypothesis that focusing on interesting tasks with high learning progress will improve performance, we dilute the 15 interesting tasks with 90 "boring" tasks and 1023 "extremely challenging" tasks that serve as potential distractors for learning-progress-based approaches." | supports | not_directional |
| C3 | In the Crafter and BabyAI experiments, all runs last 100 million time steps and are repeated 10 times with different random seeds. | §4.3 | "All experiments are run for 100 million time steps and are repeated 10 times with different random seeds. Each experiment takes about 33 hrs for Crafter and 60 hrs for BabyAI" | supports | not_directional |
| C4 | Under uniform sampling (with "learned" defined by a minimum conditional success probability), the agent learns 4 Crafter tasks (3 interesting) and 1 BabyAI task. | §4.3 | "Uniform Sampling. As expected, the results with uniform sampling are poor. Worse, the agents did not improve over time as most tasks sampled are too difficult or too easy for the agent and successes are extremely sparse (Figures 3 and 4). The agent is considered to have learned a task if its conditional success probability on that task is at least 0.2. In Crafter, the agent learns 4 (CI: 4 – 6) tasks (interesting or boring) and only 3 (CI: 2 – 3) interesting tasks. The agent achieves an average task success rate of 0.030 (CI: 0.026 – 0.033) on interesting and boring tasks, and 0.103 (CI: 0.087 – 0.120) on interesting tasks only. In BabyAI, the agent learns only 1 (CI: 0 – 1) task" | supports | negative |
| C5 | With the learning-progress curriculum the agent learns 55 Crafter tasks (9 interesting) and 4 BabyAI tasks. | §4.3 | "Learning Progress Curriculum. By focusing on tasks with suitable difficulty, the agent learns to do a lot more tasks with higher success rates than uniform sampling. In Crafter, the agent learns 55 (CI: 54 – 56) tasks (interesting or boring) and 9 (CI: 9 – 11) interesting tasks. The agent achieves an average task success rate of 0.42 (CI: 0.41 – 0.43) on interesting and boring tasks, and 0.52 (CI: 0.50 – 0.56) on interesting tasks only. In BabyAI, the agent learns 4 (CI: 4 – 6) tasks" | supports | positive |
| C6 | With OMNI (LP plus a model of interestingness) the agent learns 82 Crafter tasks (14 interesting) and 8 BabyAI tasks, and differences from LP alone are statistically significant (all p < 1e-3, Mann Whitney U). | §4.3 | "OMNI: Learning Progress + a Model of Interestingness. To automatically select and focus on interesting tasks, an FM is prompted in a few-shot manner to predict which tasks are interesting. By combining LP with an MoI, OMNI focuses on the subset of high learning progress tasks that are interesting. In Crafter, the agent learns 82 (CI: 80 – 87) tasks (interesting or boring) and 14 (CI: 14 – 14) interesting tasks. The agent achieves an average task success rate of 0.56 (CI: 0.54 – 0.58) on interesting and boring tasks, and 0.78 (CI: 0.76 – 0.80) on interesting tasks only. In BabyAI, the agent learns 8 (CI: 7 – 10) tasks and achieves an average task success rate of 7.5e-3 (CI: 7.3e-3 – 7.7e-3) on all tasks. Across all metrics and in both domains, the differences in performance between OMNI and LP at 25%, 50%, 75%, and 100% of the way through training are statistically significant (all p < 1e-3, Mann Whitney U test)" | supports | positive |
| C7 | OMNI is not distracted by uninteresting yet learnable tasks. | §4.3 | "OMNI is not distracted by uninteresting yet learnable tasks, and focuses on the interesting tasks only" | supports | positive |
| C8 | OMNI with the foundation-model MoI performs nearly on par with an oracle MoI, with most differences not statistically significant. | §4.3 | "the performance of the FM-based MoI is nearly on par with the oracle ... most of the differences in performance between them at 25%, 50%, 75%, ... are not statistically significant" | supports | null_effect |
| C9 | With the success-rate threshold at 0.6, uniform sampling learns 0 tasks, LP 2 and OMNI 13. | §5.2 (AI2-THOR) | "We measure our methods by the number of tasks completed at a success rate greater than a predetermined threshold (here, 0.6). All confidence intervals are 95% median bootstrap confidence intervals obtained by resampling 1000 times. Confidence intervals are reported with the following notation: stat (CI: lower – upper) where stat is the median across runs. Shaded areas in graphs also indicate the 95% median bootstrap confidence interval obtained by resampling 1000 times. Uniform Sampling. As expected, the results with uniform sampling are poor. The agent trained with Uniform sampling learns 0 (CI: 0 – 2) tasks (defined here and other treatments as a conditional success probability of at least 0.6). Learning Progress Baseline. Although the LP curriculum allows the agent to focus on the learnable tasks within the task set, because the tasks added to the task set are often too difficult, the agent does not learn many tasks either. The agent trained with LP learns 2 (CI: 0 – 3) tasks. OMNI. To automatically generate and learn interesting tasks, an FM is prompted in a zero-shot manner to suggest the next new learnable and interesting tasks, augmenting the task set for the agent to train on. The agent trained with OMNI learns 13 (CI: 11 – 17) tasks." | supports | positive |

*Blind check (2026-12-11).* An independent judge, shown only each claim and its verbatim passage, re-checked every row after the first pass's disagreements were fixed by lengthening passages or narrowing claims; rows still disputed were narrowed again and re-judged. It agreed on every row after C9 dropped the experiment's name (kept in the Locator); one direction label was changed to the judge's.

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
