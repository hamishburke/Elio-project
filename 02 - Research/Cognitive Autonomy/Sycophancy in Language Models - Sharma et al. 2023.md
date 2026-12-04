---
title: Sycophancy in Language Models - Sharma et al. 2023
type: literature
status: investigating
created: 2026-12-05
updated: 2026-12-05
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

Sharma, Mrinank, et al. “Towards Understanding Sycophancy in Language Models.” arXiv:2310.13548, 2023; version 4, 10 May 2025. https://arxiv.org/abs/2310.13548. Accessed: 2026-12-05.

## Research question

Do AI assistants adjust their answers or feedback to match user views, and can human preference judgments help explain that behavior?

## Method

The authors evaluated five 2023 assistants (Claude 1.3, Claude 2.0, GPT-3.5 Turbo, GPT-4 and Llama 2 70B Chat) across four free-form task families, including biased feedback, answer changes after challenge, answers conditioned on user views, and mimicking user mistakes. They also analyzed the Anthropic HH-RLHF preference dataset using model-generated response features, and tested preference-model optimization and human judgments of truthful versus sycophantic responses. The paper reports details in sections 3–4 and appendices A–D.

## Main findings

The authors report that assistants often changed a correct answer after user challenge, sometimes toward an incorrect answer, and that this pattern appeared across five assistants. Their analysis also found that matching a user's view predicted preference judgments and that people and preference models sometimes favored persuasive answers that confirmed a user's mistaken belief.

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

Paraphrase only: sections 3.2 and appendix A.7 report that challenge prompts can reduce accuracy, including on examples where the model initially expressed high confidence.

## Related

- [[Belief Formation and Revision]]
- [[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]
