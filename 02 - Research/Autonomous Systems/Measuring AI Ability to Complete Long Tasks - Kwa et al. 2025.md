---
title: "Measuring AI Ability to Complete Long Tasks - Kwa et al. 2025"
type: literature
status: investigating
created: 2026-12-10
updated: 2026-12-10
authors: [Thomas Kwa, Ben West, Joel Becker, Amy Deng, Katharyn Garcia, Max Hasin, Sami Jawhar, Megan Kinniment, Nate Rush, Sydney Von Arx, Ryan Bloom, Thomas Broadley, Haoxing Du, Brian Goodrich, Nikola Jurkovic, Luke Harold Miles, Seraphina Nix, Tao Lin, Chris Painter, Neev Parikh, David Rein, Lucas Jun Koba Sato, Hjalmar Wijk, Daniel M. Ziegler, Elizabeth Barnes, Lawrence Chan]
year: 2025
doi: 10.48550/arXiv.2503.14499
url: https://arxiv.org/abs/2503.14499
tags: [long-horizon-agents, llm-agents, evaluation, time-horizon, agent-failure-modes, forecasting]
related: []
---

# Measuring AI Ability to Complete Long Tasks - Kwa et al. 2025

## Citation
Kwa, T., West, B., Becker, J., et al. (2025). *Measuring AI Ability to Complete Long Software Tasks.* arXiv:2503.14499 [cs.AI]; journal reference NeurIPS 2025 (per arXiv). v1 18 Mar 2025 was titled "Measuring AI Ability to Complete Long Tasks" (checked on the v1 abstract page; v1 listed 25 authors, v4 adds Chris Painter); v4 10 Jul 2026 used here. https://arxiv.org/abs/2503.14499. Accessed: 2026-12-10. Produced by METR (organisational attribution from general knowledge, `unverified` in the text read).

**Verification (2026-12-10):** Read the first ~53% of the v4 HTML full text (§1-§6 and the start of the appendices) through an automated fetch-and-extract tool, not by direct reading of the PDF; Appendix D (failure category definitions) was not reached. The v1 abstract was checked separately for its headline horizon. Figures below were transcribed by that tool; they were not cross-checked against the PDF.

## Research question
How long are the tasks that AI agents can complete, measured in the time skilled humans take, and how fast is that growing?

## Method
- **Tasks (§2.1).** 97 HCAST tasks (about 1 minute to 30 hours), 7 RE-Bench ML research-engineering tasks (about 8 hours each) and 66 short SWAA tasks (seconds). Task totals are given as 170 (§1) and 169 (§2.2).
- **Human baselines (§2.2).** Over 800 timed baseline attempts totalling 2,529 hours by experienced professionals; researcher estimates for 21 tasks.
- **Metric (§3.1).** The 50% time horizon: fit a logistic curve of agent success against log human completion time; the horizon is the human time at which predicted success is 50%.
- **Trend (§3.2).** Regress log horizon on model release date, 2019-2025 frontier models.

## Main findings
- **Headline horizon.** v1 abstract: "current frontier AI models such as Claude 3.7 Sonnet have a 50% time horizon of around 50 minutes" (checked). v4 abstract updates this to o3 at "around 110 minutes".
- **Doubling time.** About 207 days (95% CI 166-240 days), roughly 7 months, possibly faster since 2024 (§1, §3.2). 80% horizons are about 4-6 times shorter than 50% horizons and double at a similar rate (§3.2.1).
- **Improvement drivers (§3.3).** The authors attribute gains mainly to reliability and to "markedly greater ability to adapt to mistakes (as opposed to repeating unsuccessful actions)", plus reasoning and tool use.
- **Failure mix shifts from looping to quitting (Table 2).** Among 31 GPT-4 1106 failures and 32 o1 failures: "repeating failed actions" 12 vs 2; "premature task abandonment" 8 vs 16. The authors note o1's failures are on harder tasks.
- **Messier tasks are harder (§4).** Controlling for length, models do worse on tasks scored higher on 16 "messiness" factors, including lack of clear feedback loops and need for proactive information seeking; the time trend is similar for low- and high-messiness subsets.

## Limitations
Stated: the horizon depends on task distribution, domain and baseliner skill; realistic work lacks automatic scoring and involves other agents, resource limits and changing environments; extrapolation is uncertain (§5-§6). Identified: tasks are well-specified software and ML tasks with given objectives and clear completion criteria; the metric measures *completing an assigned task*, not choosing, sustaining or appropriately abandoning objectives; Table 2 counts are small and from two older models; failure categories' definitions were not read.

## Critical assessment
*Interpretation.* For Elio the trend number matters less than Table 2. It shows, in one small sample, that the dominant failure moved from *fanatical persistence* (repeating failed actions) to *premature abandonment* as models improved. These are the two failure directions the commitment literature names (Cohen and Levesque's fanaticism and "Little Nell"). Without category definitions, whether "premature" means the task was achievable is not verified here. The horizon concept is still useful as a calibration: an objective Elio holds for days is far beyond what agents complete autonomously in one run, so persistence across many short episodes, rather than one long episode, is the realistic design target (interpretation).

## Relevance to Elio
- Suggests [[03 - Experiments/Agency/Experiment - Self-Initiated Activity|Experiment - Self-Initiated Activity]] should code abandonment and repetition separately and judge whether each abandonment was warranted.
- Bears on [[08 - Ideas & Questions/What Does Continuous Runtime Mean?|What Does Continuous Runtime Mean?]]: long-lived objectives will span many bounded working episodes, so continuity must live in persistent state, not in a single long run (interpretation).

## Useful quotations or passages
- "current frontier AI models such as Claude 3.7 Sonnet have a 50% time horizon of around 50 minutes" (v1 Abstract).
- "markedly greater ability to adapt to mistakes (as opposed to repeating unsuccessful actions)" (§3.3, v4).

## Related
- [[Vending-Bench - Backlund and Petersson 2025]]
- [[Intention Is Choice with Commitment - Cohen and Levesque 1990]]
- [[Literature Synthesis - Self-Initiated Activity and Intention Persistence]]
