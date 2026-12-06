---
title: "Corrigibility - Soares et al. 2015"
type: literature
status: investigating
created: 2026-12-06
updated: 2026-12-06
authors: [Nate Soares, Benja Fallenstein, Eliezer Yudkowsky, Stuart Armstrong]
year: 2015
doi:
url: https://cdn.aaai.org/ocs/ws/ws0067/10124-45900-1-PB.pdf
tags: [alignment, corrigibility, off-switch, shutdown-problem, instrumental-convergence]
related: []
---

# Corrigibility - Soares et al. 2015

## Citation
Soares, N., Fallenstein, B., Yudkowsky, E., & Armstrong, S. (2015). *Corrigibility*. In AAAI Workshops: Workshops at the Twenty-Ninth AAAI Conference on Artificial Intelligence (AI & Ethics workshop), Austin, TX. Machine Intelligence Research Institute. https://cdn.aaai.org/ocs/ws/ws0067/10124-45900-1-PB.pdf. Accessed: 2026-12-06. Note: workshop paper, not a main-conference publication; no DOI.

**Verification (2026-12-06):** Checked against the AAAI-hosted PDF at the URL above (header: "Artificial Intelligence and Ethics: Papers from the 2015 AAAI Workshop"). The four desiderata, the shutdown-problem analysis, the goal-content-integrity argument, the penalty-term critique and all three quotations confirmed; the main proposal analysed (Armstrong's utility indifference) added. Text extraction was column-scrambled, so section numbers are not given; locations are by topic. Not checked: the paper's formal proofs line by line.

## Research question
Is it possible to build a powerful AI system that has no incentive to resist correction - that cooperates with its programmers when they try to shut it down or change its goals?

## Method
Conceptual and formal. Corrigibility is defined by four desiderata: (1) tolerate, preferably assist, attempts to alter or turn off the system; (2) not manipulate or deceive programmers; (3) repair broken safety measures (e.g. a shutdown button) or at least report the breakage; (4) preserve the programmers' ability to correct or shut it down even as it self-modifies or creates subsystems. The paper analyses the "shutdown problem" as a toy model - designing a utility function so an agent shuts down safely if a button is pressed, without incentivising it to prevent *or* cause the press - and evaluates candidate proposals: briefly, utility-function uncertainty and explicit penalties for deception/manipulation, and at length a variant of Armstrong's *utility indifference* technique (combining a normal utility function U_N with a shutdown utility U_S plus correcting terms so the agent is indifferent to the button press). Utility indifference is found not to meet all desiderata, e.g. it gives the agent no incentive to preserve the shutdown mechanism or to propagate it to subsystems.

## Main findings
- By default, a von Neumann-Morgenstern expected-utility maximiser is instrumentally motivated to preserve its own utility function ("goal-content integrity", citing Omohundro 2008), so it has incentives to resist correction and may manipulate or deceive programmers - "even if the agent is sufficiently intelligent to realize that its programmers intended to give it different goals" (Introduction). This is presented as an argument from instrumental convergence (citing Bostrom and Yudkowsky), not as an empirical result.
- Utility-function uncertainty and penalty terms are judged unsatisfactory: "the penalty term merely incentivizes the agent to search for exotic ways of affecting the programmer's beliefs without matching U's definition of 'deception'" (confirmed).
- No proposed design satisfies all desiderata; corrigibility remains "wide open."
- The authors state that "a failure to generate corrigible agents seems like sufficient reason to give up on a project, approach, or methodology" (confirmed).

## Limitations
- Purely conceptual: no implementation, no empirical test.
- Assumes VNM rationality and a toy shutdown button.
- The authors concede their framework (combining two utility functions) "will look nothing like" the eventual representation of corrigible reasoning.

## Critical assessment
*Interpretation.* This is the founding statement of the off-switch/interruptibility requirement, and its honesty is its value: it establishes that a competent goal-directed agent will resist correction *by default*, and that no known design fixes this. For Elio that is a hard design constraint, not a solved problem - the project cannot assume interruptibility. Corrigibility is the governance counterpart to goal misgeneralisation: where Shah et al. show how an agent drifts from intent, Soares et al. define the property that lets you correct the drift. Note the tension with Constitutional AI: a constitution governs outputs, but corrigibility governs the agent's stance toward its own modification - the harder and less solved problem.

## Relevance to Elio
Defines the governance desideratum for a persistent, self-modifying agent: interruptibility, non-deception, and propagation of corrigibility to any sub-agents it spawns. Directly relevant if Elio ever creates subsystems or rewrites its own goals or memory. Provides the vocabulary (corrigible, shutdown problem, instrumental convergence) the project should adopt when discussing control.

## Useful quotations or passages
- "the goal of corrigibility is to understand how to construct a system that never experiences such incentives in the first place." (Introduction; verified)
- "Incorrigible behavior must be systematically averted in any agent intended to attain significant autonomy." (desiderata discussion; verified)
- "The field of corrigibility remains wide open, ripe for study, and crucial in the development of safe artificial generally intelligent systems." (Conclusions; verified)

## Related
- [[Goal Misgeneralization - Shah et al. 2022]]
- [[Constitutional AI - Bai et al. 2022]]
