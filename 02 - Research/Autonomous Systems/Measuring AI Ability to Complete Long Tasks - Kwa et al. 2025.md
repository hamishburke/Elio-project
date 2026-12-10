---
title: "Measuring AI Ability to Complete Long Tasks - Kwa et al. 2025"
type: literature
status: investigating
created: 2026-12-10
updated: 2026-12-11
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

**Re-verification (2026-12-11):** The figures in Main findings and the claim table were checked mechanically against pdftotext extractions of the arXiv v4 PDF and the v1 PDF; all were found. The failure-category definitions in the appendix were read in the PDF text for C6-C7.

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
- **Failure mix shifts from looping to quitting (Table 2).** Among 31 GPT-4 1106 failures and 32 o1 failures, over a third of GPT-4 failures were "repeating failed actions" vs 2 of 32 for o1, and half of o1 failures were "premature task abandonment" vs a quarter of GPT-4's (C6). The exact table counts (12 vs 2; 8 vs 16) are found in the PDF but are `unverified` by the blind check because the extracted table has no row labels next to the numbers (C9). The authors suggest this may reflect o1's failures being on harder tasks, or o1 idiosyncrasies (C7).
- **Messier tasks are harder (§4).** Controlling for length, models do worse on tasks scored higher on 16 "messiness" factors, including lack of clear feedback loops and need for proactive information seeking; the time trend is similar for low- and high-messiness subsets.

## Claim verification

Checked on 2026-12-11 against text extracted (pdftotext) from the arXiv v4 PDF, plus the arXiv v1 PDF for the v1 abstract claim (C1). The gate was run on a plain-text concatenation of the two extractions. Table 2 is quoted (C9 only) in the column-wise order in which the PDF extraction returns it, without row labels beside the numbers, so C9 is kept `unresolved`; C6 carries the same comparison from the paper's prose.

| Claim ID | Claim | Locator | Verbatim passage | Support | Direction |
|---|---|---|---|---|---|
| C1 | Frontier models such as Claude 3.7 Sonnet are reported to have a 50% time horizon (the time humans typically take on tasks the model completes with 50% success) of around 50 minutes on RE-Bench, HCAST and 66 novel shorter tasks. | v1 Abstract | "we propose a new metric: 50%-task-completion time horizon. This is the time humans typically take to complete tasks that AI models can complete with 50% success rate. We first timed humans with relevant domain expertise on a combination of RE-Bench, HCAST, and 66 novel shorter tasks. On these tasks, current frontier AI models such as Claude 3.7 Sonnet have a 50% time horizon of around 50 minutes." | supports | not_directional |
| C2 | Frontier models such as o3 are reported to have a 50% time horizon (the time humans typically take on tasks the model completes with 50% success) of around 110 minutes on RE-Bench, HCAST and 66 novel shorter tasks. | v4 Abstract | "we propose a new metric: 50%-task-completion time horizon, the time humans typically take to complete tasks that AI models can complete with 50% success rate. We first timed humans with relevant domain expertise on a combination of RE-Bench, HCAST, and 66 novel shorter tasks. On these tasks, current frontier AI models such as o3 have a 50% time horizon of around 110 minutes." | supports | not_directional |
| C3 | The time horizon doubled every 207 days (95% CI 166-240 days), roughly every seven months, possibly accelerating since 2024. | Abstract; §3.2 | "time horizon has doubled every 207 days with a 95% bootstrapped confidence interval 166-240 days ... doubled approximately every seven months since 2019, though the trend may have accelerated since 2024." | supports | positive |
| C4 | 80% time horizons double at a similar rate (204 days) but are 4-6x shorter than 50% horizons. | §3.2.1 | "The doubling time in 80% time horizon (204 days) is similar to the doubling time of 50% time horizon (207 days), within margin of error. However, models' 80% time horizons are 4-6x shorter" | supports | not_directional |
| C5 | From transcripts of 31 failed GPT-4 1106 runs and 32 failed o1 runs, the authors observe that models seem to have improved greatly in tool use and show a markedly greater ability to adapt to mistakes rather than repeat unsuccessful actions. | §3.3 | "By examining transcripts from 31 randomly sampled unsuccessful GPT-4 1106 agent runs and 32 o1 runs, we observe that models seem to have improved greatly in terms of tool use capabilities, demonstrate a markedly greater ability to adapt to mistakes (as opposed to repeating unsuccessful actions)" | supports | positive |
| C6 | In the failure categorization, over a third of GPT-4 failures were repeated failed actions versus 2 out of 32 o1 failures, while half of o1 failures were premature task abandonment versus only a quarter of GPT-4 failures. | Appendix (failure categories); Table 2 | "We find that over a third of the GPT-4 failures resulted from repeating failed actions, compared to 2 out of 32 for o1, which we see as quantitative evidence for our claim that models seem to have improved in their ability to adapt to mistakes. Half of the o1 failures resulted from abandoning the task prematurely, while only a quarter of the GPT-4 failures resulted from the same" | supports | mixed |
| C7 | The authors note that o1's higher share of premature abandonment may reflect its failures being on harder tasks or o1 idiosyncrasies. | Appendix (failure categories) | "Half of the o1 failures resulted from abandoning the task prematurely, while only a quarter of the GPT-4 failures resulted from the same—this may result from o1 failures occurring on qualitatively more difficult tasks, or may reflect idiosyncrasies of o1." | supports | not_directional |
| C8 | Controlling for task length, models do worse on tasks with higher scores on 16 messiness factors, and the trend over time is similar for low- and high-messiness subsets. | §4 | "16 "messiness" factors ... Controlling for task length, we find models perform worse on tasks that have higher messiness scores. Notably, trends in AI agent performance over time are similar for the lower and higher messiness subsets" | supports | negative |
| C9 | Table 2 counts: repeating failed actions 12 of 31 GPT-4 1106 failures vs 2 of 32 o1 failures; premature task abandonment 8 vs 16. | Table 2 | "Premature task abandonment Repeating failed actions Other Total GPT-4 1106 4 6 8 12 1 31 o1 6 7 16 2 1 32" | unresolved | not_directional |

*Blind check (2026-12-11).* An independent judge, shown only each claim and its verbatim passage, re-checked every row after the first pass's disagreements were fixed by lengthening passages or narrowing claims; rows still disputed were narrowed again and re-judged. It agreed on every row after C1 and C2 dropped the paper-version label (kept in the Locator); one direction label was changed to the judge's. On C9 the judge said `supports`, mapping the table's last four columns to its headers because each row sums to its total. The coordinating agent kept C9 `unresolved`, because the rule is to block a disputed row, and the exact counts stay marked `unverified`.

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
