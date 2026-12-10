---
title: "Proactive Agent - Lu et al. 2024"
type: literature
status: investigating
created: 2026-12-10
updated: 2026-12-11
authors: [Yaxi Lu, Shenzhi Yang, Cheng Qian, Guirong Chen, Qinyu Luo, Yesai Wu, Huadong Wang, Xin Cong, Zhong Zhang, Yankai Lin, Weiwen Liu, Yasheng Wang, Zhiyuan Liu, Fangming Liu, Maosong Sun]
year: 2024
doi: 10.48550/arXiv.2410.12361
url: https://arxiv.org/abs/2410.12361
tags: [proactive-agents, llm-agents, event-driven, false-alarms, benchmark, self-initiated-activity]
related: []
---

# Proactive Agent - Lu et al. 2024

## Citation
Lu, Y., Yang, S., Qian, C., Chen, G., Luo, Q., Wu, Y., Wang, H., Cong, X., Zhang, Z., Lin, Y., Liu, W., Wang, Y., Liu, Z., Liu, F., & Sun, M. (2024). *Proactive Agent: Shifting LLM Agents from Reactive Responses to Active Assistance.* arXiv:2410.12361 [cs.AI], v3 (3 Dec 2024). https://arxiv.org/abs/2410.12361. Accessed: 2026-12-10. No venue is listed on the arXiv page; any later conference publication is `unverified`.

**Verification (2026-12-10):** Read the arXiv v3 HTML full text (except the last ~2% of the page) through an automated fetch-and-extract tool, not by direct reading of the PDF. Figures were transcribed by that tool from Tables 1-3 and the text; they were not cross-checked against the PDF. The tool flagged several internal inconsistencies in the paper, recorded under Limitations.

**Re-verification (2026-12-11):** The figures in Main findings and the claim table were checked mechanically against a pdftotext extraction of the arXiv v3 PDF; all were found, and none needed correction. The cell-to-model mapping for Tables 3-4 is described in the claim-verification section.

## Research question
Can an LLM agent anticipate and offer help without explicit instruction, and how can such proactiveness be measured and trained?

## Method
- **Task formulation (§3.1).** At each step the agent sees environment events, user activity and environment state, and outputs either a predicted task or nothing. A prediction counts as correct if it is offered and accepted, or if nothing is offered when the user needed no help. The objective is to maximise expected acceptance.
- **Trigger (§3.4).** Each new event updates the agent's memory; if it detects a potential task it raises it and waits for the (simulated) user's judgement, "otherwise ... stays silent". The prompt allows a `null` proactive task (Appendix B).
- **Data (§3.3, Table 1).** Real activity logs (keyboard, mouse, browser, development tools via ActivityWatch) seeded GPT-4o-generated scenarios in coding, writing and daily-life settings; an LLM "gym" generated event streams. ProactiveBench: 6,790 training events, 233 test events.
- **Reward model (§3.5, §4.1).** Three annotators labelled candidate predictions (majority vote; agreement reported as 91.67%). A LLaMA-3.1-8B reward model trained on 1,640 entries and tested on 120 is used as the automatic judge of proactive predictions (F1 91.80% against human majority labels, Table 2).
- **Metrics (§4.2).** Recall, precision, accuracy, false-alarm rate (share of offered tasks not needed) and F1.

## Main findings
- **Models do not stay silent.** On ProactiveBench (Table 3), strong models have near-total recall but high false-alarm rates: GPT-4o recall 98.11%, false alarm 51.85%, F1 64.60%; Claude-3.5-Sonnet recall 97.89%, false alarm 54.63%, F1 62.00%. The authors: models "succeed in assisting when the user needs but fail to stay silent when the user does not require any assistance" (§4.2).
- **Fine-tuning helps modestly.** Fine-tuned Qwen2-7B reaches F1 66.47% (false alarm 50.22%) and LLaMA-3.1-8B 66.25%, the best reported (Table 3).
- **Feedback overcorrects.** Giving GPT-4o feedback from the reward model lowers false alarms but cuts recall from 98.11% to 56.76%, because models "stay silent once they receive feedback" (§4.3).
- **Offering several candidates helps.** Predicting three candidates lowers GPT-4o's false-alarm rate from 51.85% to 36.44% (F1 77.72%) (§4.3).

## Claim verification

Checked on 2026-12-11 against a layout-preserving text extraction (`pdftotext -layout`) of the arXiv v3 PDF, so table passages carry the header line and each row's label with its values. The internal inconsistencies listed under Limitations (44.78%/61.74% and 66.07% in §4.2 vs Table 3; 12 vs 136 scenarios) are present in the PDF text.

| Claim ID | Claim | Locator | Verbatim passage | Support | Direction |
|---|---|---|---|---|---|
| C1 | In Table 3, GPT-4o has recall 98.11% and Claude-3.5-Sonnet 97.89%. | Table 3 (header and proprietary rows) | "Model Recall↑ Precision↑ Accuracy↑ False-Alarm↓ F1-Score↑ Proprietary models Claude-3-Sonnet 27.47% 37.31% 52.42% 62.69% 31.65% Claude-3.5-Sonnet 97.89% 45.37% 49.78% 54.63% 62.00% GPT-4o-mini 100.00% 35.28% 36.12% 64.73% 52.15% GPT-4o 98.11% 48.15% 49.78% 51.85% 64.60%" | supports | not_directional |
| C2 | In Table 3, GPT-4o has a false-alarm rate of 51.85% and F1 64.60%; Claude-3.5-Sonnet has 54.63% and 62.00%. | Table 3 (header and proprietary rows) | "Model Recall↑ Precision↑ Accuracy↑ False-Alarm↓ F1-Score↑ Proprietary models Claude-3-Sonnet 27.47% 37.31% 52.42% 62.69% 31.65% Claude-3.5-Sonnet 97.89% 45.37% 49.78% 54.63% 62.00% GPT-4o-mini 100.00% 35.28% 36.12% 64.73% 52.15% GPT-4o 98.11% 48.15% 49.78% 51.85% 64.60%" | supports | not_directional |
| C3 | Closed-source models such as GPT-4o and GPT-4o-mini tend to predict proactive tasks actively: most succeed in assisting when the user needs it but fail to stay silent when no assistance is required, giving relatively high false-alarm ratios. | §4.2 | "Close-sourced models like GPT-4o [41] or GPT-4o-mini all tend to predict proactive tasks actively. Most of them succeed in assisting when the user needs but fail to stay silent when the user does not require any assistance, resulting in a relatively high false alarm ratio." | supports | negative |
| C4 | Qwen2-7B-Proactive has F1 66.47% with false alarm 50.22%, and LLaMA-3.1-8B-Proactive has F1 66.25%. | Table 3 (header through open-source rows) | "Model Recall↑ Precision↑ Accuracy↑ False-Alarm↓ F1-Score↑ Proprietary models Claude-3-Sonnet 27.47% 37.31% 52.42% 62.69% 31.65% Claude-3.5-Sonnet 97.89% 45.37% 49.78% 54.63% 62.00% GPT-4o-mini 100.00% 35.28% 36.12% 64.73% 52.15% GPT-4o 98.11% 48.15% 49.78% 51.85% 64.60% Open-source models LLaMA-3.1-8B 98.86% 38.16% 39.06% 61.84% 55.06% LLaMA-3.1-8B-Proactive 99.06% 49.76% 52.86% 50.24% 66.25% Qwen2-7B 98.02% 44.00% 43.61% 56.00% 60.74% Qwen2-7B-Proactive 100.00% 49.78% 50.66% 50.22% 66.47%" | supports | positive |
| C5 | For GPT-4o, the pred@3 setting lowers the false-alarm rate from 51.85% to 36.44% and raises F1 from 64.60% to 77.72% relative to pred@1. | §4.3; Table 4 (header through GPT-4o rows) | "Model Settings Recall↑ Precision↑ Accuracy↑ False-Alarm↓ F1-Score↑ GPT-4o-mini pred@1 100.00% 35.28% 36.12% 64.73% 52.15% pred@3 99.32% 65.32% 66.52% 34.68% 78.80% w/ RM 55.45% 63.54% 63.95% 36.46% 59.22% pred@3, w/ RM 100.00% 65.35% 66.09% 34.65% 79.05% GPT-4o pred@1 98.11% 48.15% 49.78% 51.85% 64.60% pred@3 100.00% 63.56% 64.81% 36.44% 77.72%" | supports | positive |
| C6 | For GPT-4o, reward-model feedback (w/ RM) cuts recall from 98.11% to 56.76% and F1 from 64.60% to 56.00% relative to pred@1, while the false-alarm rate falls from 51.85% to 44.74%. | Table 4 (header through GPT-4o rows) | "Model Settings Recall↑ Precision↑ Accuracy↑ False-Alarm↓ F1-Score↑ GPT-4o-mini pred@1 100.00% 35.28% 36.12% 64.73% 52.15% pred@3 99.32% 65.32% 66.52% 34.68% 78.80% w/ RM 55.45% 63.54% 63.95% 36.46% 59.22% pred@3, w/ RM 100.00% 65.35% 66.09% 34.65% 79.05% GPT-4o pred@1 98.11% 48.15% 49.78% 51.85% 64.60% pred@3 100.00% 63.56% 64.81% 36.44% 77.72% w/ RM 56.76% 55.26% 57.61% 44.74% 56.00%" | supports | mixed |
| C7 | Evaluated as reward models against the majority vote of human annotators, the model fine-tuned from LLaMA-3.1-Instruct-8B achieves the best F1 of 91.80%. | Table 2 caption, §4.1 | "Table 2: Evaluation results of different models on our test set as the reward model. ... we present the agreement ratio between models and the major voting of our human annotators. Our model which is fine-tuned based on LLaMA-3.1-Instruct-8B achieves the best F1-Score of 91.80%." | supports | positive |
| C8 | With reward-model feedback, models generally reduce false alarms and improve accuracy but drop dramatically in recall, staying silent once they receive feedback. | §4.3 | "As shown in Table 4, by adding the feedback from the reward model (settings with “w/ RM”), models generally reduce their false alarm ratio and improve the accuracy, but drop dramatically in terms of the recall. We observe that models stay silent once they receive feedback from the reward model." | supports | mixed |

*Blind check (2026-12-11).* An independent judge, shown only each claim and its verbatim passage, re-checked every row after the first pass's disagreements were fixed by lengthening passages or narrowing claims; rows still disputed were narrowed again and re-judged. It agreed on every row after C4 dropped "fine-tuned" and the table label, and C5 dropped its gloss of pred@3; one direction label was changed to the judge's.

## Limitations
Stated: limited environments; "relatively high ratio of false alarms"; imperfect task prediction (Limitations section). Identified:
- Both the user and the judge are models: acceptance is decided by a GPT-4o user agent during generation and by a reward model trained on 120-entry-scale test data at evaluation.
- Internal inconsistencies flagged during extraction: §4.2 reports LLaMA-3.1-8B F1 rising "from 44.78% to 61.74%" while Table 3 gives 55.06% to 66.25%; §4.2 gives Qwen2-7B F1 66.07% vs 66.47% in Table 3; §1 mentions a test set spanning 12 scenarios vs 136 scenarios in Table 1; §4.2 calls the test events "collected in the real world" while §1 describes generated events.
- "Proactive" here means anticipating a *user's* needs within a short window; the agent has no objectives of its own.

## Critical assessment
*Interpretation.* This is the clearest quantitative evidence that current LLMs, asked "is there something worth doing now?", are biased towards saying yes: roughly half of their offers were unwanted. It is also evidence that a naive corrective signal swings them to excessive silence. That is the LLM analogue of Kinny and Georgeff's over-reactive versus blind agents. The construct of a correct null output, scored as a true negative, is directly reusable. The evaluation's dependence on simulated users and an LLM judge means the absolute numbers should not be over-read.

## Relevance to Elio
- Strong, direct bearing on "Can it decide that no action is warranted?" in [[03 - Experiments/Agency/Experiment - Self-Initiated Activity|Experiment - Self-Initiated Activity]]: suggests measuring false-alarm rate and silence accuracy explicitly, with a null option, rather than only the usefulness of actions taken.
- Challenges an implicit assumption that a capable model given a wake-up will choose sensibly between act and wait; the default bias appears to be towards acting (research finding for user-assistance tasks; transfer to Elio's own objectives is a hypothesis).
- Relevant to [[01 - Vision & Philosophy/Influence vs Authority|Influence vs Authority]]: proactiveness is defined entirely by user acceptance, which is the opposite pole from Elio's own-objective agency.

## Useful quotations or passages
- "fail to stay silent when the user does not require any assistance" (§4.2).
- "Otherwise, the proactive agent predicts no potential tasks and stays silent" (§3.4).

## Related
- [[Commitment and Effectiveness of Situated Agents - Kinny and Georgeff 1991]]
- [[Literature Synthesis - Self-Initiated Activity and Intention Persistence]]
