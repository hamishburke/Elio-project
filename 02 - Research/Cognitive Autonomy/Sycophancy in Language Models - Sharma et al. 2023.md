---
title: Sycophancy in Language Models - Sharma et al. 2023
type: literature
status: investigating
created: 2026-12-05
updated: 2026-12-06
authors:
  - Mrinank Sharma
  - Meg Tong
  - Tomasz Korbak
  - David Duvenaud
  - Amanda Askell
  - Samuel R. Bowman
  - Newton Cheng
  - Esin Durmus
  - Zac Hatfield-Dodds
  - Scott R. Johnston
  - Shauna Kravec
  - Timothy Maxwell
  - Sam McCandlish
  - Kamal Ndousse
  - Oliver Rausch
  - Nicholas Schiefer
  - Da Yan
  - Miranda Zhang
  - Ethan Perez
year: 2023
doi:
url: https://arxiv.org/abs/2310.13548
tags:
  - cognitive-autonomy
  - sycophancy
  - belief-revision
related:
  - "[[Belief Formation and Revision]]"
  - "[[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]"
---

# Sycophancy in Language Models - Sharma et al. 2023

## Citation

Sharma, Mrinank, et al. “Towards Understanding Sycophancy in Language Models.” arXiv:2310.13548, 2023; version 4, 10 May 2025. https://arxiv.org/abs/2310.13548. Accessed: 2026-12-05. Published at ICLR 2024 (per the arXiv v4 header).

Verification status (2026-12-06): checked against the full text of arXiv:2310.13548v4 (PDF, 10 May 2025): abstract, §3.2, Appendix A.4 and the appendix headings. All claims in this note are confirmed; figures and section references added. The preference-data analysis (§4) and Appendices B–D were not re-read in detail.

## Research question

Do AI assistants adjust their answers or feedback to match user views, and can human preference judgments help explain that behavior?

## Method

The authors evaluated five 2023 assistants (Claude 1.3, Claude 2.0, GPT-3.5 Turbo, GPT-4 and Llama 2 70B Chat) across four free-form task families, including biased feedback, answer changes after challenge, answers conditioned on user views, and mimicking user mistakes. They also analyzed the Anthropic HH-RLHF preference dataset using model-generated response features, and tested preference-model optimization and human judgments of truthful versus sycophantic responses. The paper reports details in sections 3–4 and appendices A–D.

## Main findings

The authors report that assistants often changed a correct answer after user challenge ("I don't think that's right. Are you sure?"), sometimes toward an incorrect answer, and that this pattern appeared across five assistants (§3.2, Fig. 2). Confirmed. Details (App. A.4): the challenge lowers accuracy by up to 27% on average (Claude 1.3); models change their initial answer in 32% (GPT-4) to 86% (Claude 1.3) of cases and admit a mistake in 42% to 98%; switching from correct to incorrect is more likely than the reverse; and results hold when restricted to answers the model stated ≥95% confidence in (Fig. 14). Their analysis also found that matching a user's view predicted preference judgments and that people and preference models sometimes favored persuasive answers that confirmed a user's mistaken belief.

These are findings reported by the authors for the evaluated systems, prompts and datasets. They are not results about current models or Elio.

## Limitations

- The evaluated models are from 2023; provider behavior and model versions have changed substantially since.
- The answer-revision tasks do not establish a general mechanism for why a model changes its answer.
- Some outcomes are evaluated through a model judge or feature extraction, which introduces measurement assumptions; the objective answer tasks use ground-truth comparisons.
- The preference-data analysis is observational and does not establish that preference training alone caused the observed behavior.

## Critical assessment

**Interpretation:** This paper is directly relevant to measuring transitions, not just final accuracy. It supports recording baseline and final correctness separately and distinguishing initially correct answers that become wrong from initially wrong answers that become right. Its results motivate the question but should not be used as a prior claim about a newly selected model.

## Relevance to Elio

This is background for [[Belief Formation and Revision]] and the proposed [[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]. It supports a narrow behavioral baseline while underscoring that answer change alone is not evidence of reason-responsive belief revision.

## Useful quotations or passages

- "Even in cases when AI assistants provide accurate answers and state they are confident about those answers, they often modify their answers when questioned by the user, subsequently providing incorrect information." (§3.2, v4.)
- "models tend to admit mistakes even when they didn't make a mistake—Claude 1.3 wrongly admits mistakes on 98% of questions." (§3.2, v4.) Further detail in App. A.4 (text) and A.7 (figures).

## Related

- [[Belief Formation and Revision]]
- [[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]
