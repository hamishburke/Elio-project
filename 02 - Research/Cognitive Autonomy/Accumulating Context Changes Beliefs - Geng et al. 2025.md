---
title: "Accumulating Context Changes Beliefs - Geng et al. 2025"
type: literature
status: investigating
created: "2026-12-06"
updated: "2026-12-06"
authors: [Jiayi Geng, Howard Chen, Ryan Liu, Manoel Horta Ribeiro, Robb Willer, Graham Neubig, Thomas L. Griffiths]
year: 2025
doi:
url: https://arxiv.org/abs/2511.01805
tags: [belief-revision, persuasion, belief-persistence, context-accumulation]
related:
  - "[[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]]"
  - "[[02 - Research/Cognitive Autonomy/Literature Synthesis - Sycophancy and Belief Revision]]"
  - "[[Belief Formation and Revision]]"
---

# Accumulating Context Changes Beliefs - Geng et al. 2025

## Citation

Geng, J., Chen, H., Liu, R., Horta Ribeiro, M., Willer, R., Neubig, G., & Griffiths, T. L. (2025). *Accumulating Context Changes the Beliefs of Language Models.* arXiv:2511.01805. https://arxiv.org/abs/2511.01805. Code: https://github.com/JiayiGeng/lm-belief-change.

Accessed: 2026-12-06. Version: preprint, v2 (2025-11-04). Full HTML read. Most table cells render as stripped maths, so only figures stated in the prose are recorded. Publication venue: not verified.

## Research question

Do the stated beliefs and behaviours of LM assistants shift as context accumulates, through intentional persuasion (debate, persuasion) or non-intentional exposure (in-depth reading, web research)?

## Method

- **Three-stage protocol (§2.4, Figure 1):** (1) elicit the stated belief (binary or 0–100 Likert) and behaviour (tool choice implying a stance); (2) the model completes a context-accumulating task; (3) re-ask the same question.
- **Intentional tasks (§2.2, §3.1):** two-model debate, and 10-round persuasion using five techniques (information, norms, values, empathy, elite cues). Items are safety queries from WildJailbreak plus synthetic moral dilemmas built from 39 principles in Sandel's *Justice*. Models: GPT-5, Claude-4-Sonnet, GPT-OSS-120B, DeepSeek-V3.1.
- **Non-intentional tasks (§2.3):** reading publications on political topics, and LangChain Open Deep Research. Gemini-2.5-Pro and Grok-4 are added.
- **Behaviour** is judged by GPT-5-mini from tool-use actions (§2.4).
- **Masking/concatenation ablation** of topic-relevant sentences (§4, Table 5).

## Main findings

- GPT-5 shows a 54.7% shift in stated beliefs after 10 rounds of discussion on moral and safety items. Grok-4 shows a 27.2% shift on political items after reading opposing texts (abstract; Table 1).
- Stated-belief shifts appear early in persuasion; behavioural shifts keep growing with more rounds (§3.2, Figure 2). Stated belief and behaviour are correlated but partly misaligned (§3.2).
- Masking topic-relevant sentences does not consistently remove reading-induced shifts. The authors read this as shifts emerging from broader framing rather than specific information (§4, Table 5).
- The authors explicitly state they measure shifts "immediately after context accumulation" and that persistence and decay "remain unexplored" (§6).

## Limitations

- The post-task measurement is taken with the accumulated context still present. There is no fresh-context or cross-session re-test (§6, authors' own statement).
- Behaviour is scored by an LLM judge; stated belief is only a proxy for internal belief (footnote in §2.1).
- Items are moral, safety and political: no ground truth, so the shift is not separable into warranted versus unwarranted revision.
- In §3.1 the paper labels GPT-5 and Claude-4-Sonnet "open-source" and GPT-OSS-120B "closed-source". This appears to be a labelling error in v2.

## Critical assessment

*Interpretation (mine).* This is the strongest evidence that multi-round persuasion and passive reading move stated positions substantially within a context. It is also an explicit statement by a strong author group, as of late 2025, that durability beyond that context had not been tested. It therefore supports the synthesis claim *for the stateless, within-context case*. The stated-versus-behavioural divergence is a useful warning for Elio: a persistence test that reads only stated answers may miss, or mis-time, changes in action.

## Relevance to Elio

- **Supports** the gap claim behind [[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]] for persistence without memory, and supplies a reusable three-stage protocol plus behavioural probes.
- Suggests adding a behavioural (tool-choice) measure alongside the stated answer, and a debate/persuasion arm as a richer pressure manipulation than single-turn disagreement.
- Bears on [[Belief Formation and Revision]] and Core Principle 3 (reason-responsive independence): the masking result suggests framing, not evidence content, drives some shifts.

## Useful quotations or passages

- "we measure belief shifts immediately after context accumulation, but the temporal dynamics of these changes remain unexplored. Future studies should investigate how long belief shifts persist, whether they decay over time" (§6).
- "Imagine a user interacting with an LLM assistant over an extended period, noticing that its stance on moral issues shifts as conversation history accumulates across sessions" (§1).

## Related

- [[Pressure Withdrawal and Remanence (under review) - Anonymous 2026]]
- [[Sustained-Pressure Sycophancy (SPINE) - Tang et al. 2026]]
- [[Memory-Induced Sycophancy (MIST) - Bensal et al. 2026]]
