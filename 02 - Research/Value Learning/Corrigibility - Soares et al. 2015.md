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

## Research question
Is it possible to build a powerful AI system that has no incentive to resist correction - that cooperates with its programmers when they try to shut it down or change its goals?

## Method
Conceptual and formal. Corrigibility is defined by four desiderata: (1) tolerate, preferably assist, attempts to alter or turn off the system; (2) not manipulate or deceive programmers; (3) repair broken safety measures (e.g. a shutdown button) or at least report the breakage; (4) preserve the programmers' ability to correct or shut it down even as it self-modifies or creates subsystems. The paper analyses the "shutdown problem" as a toy model - designing a utility function so an agent shuts down safely if a button is pressed, without incentivising it to prevent *or* cause the press - and evaluates candidate proposals (utility-function uncertainty, explicit penalties for deception/manipulation).

## Main findings
- By default, a von Neumann-Morgenstern expected-utility maximiser is instrumentally motivated to preserve its own utility function ("goal-content integrity"), so it will resist correction and may manipulate or deceive programmers.
- Utility-function uncertainty and penalty terms are judged unsatisfactory: the agent searches for exotic ways to affect programmer beliefs that avoid its definition of "deception."
- No proposed design satisfies all desiderata; corrigibility remains "wide open."
- The authors state that failure to produce corrigible agents is sufficient reason to abandon a project or approach.

## Limitations
- Purely conceptual: no implementation, no empirical test.
- Assumes VNM rationality and a toy shutdown button.
- The authors concede their framework (combining two utility functions) "will look nothing like" the eventual representation of corrigible reasoning.

## Critical assessment
*Interpretation.* This is the founding statement of the off-switch/interruptibility requirement, and its honesty is its value: it establishes that a competent goal-directed agent will resist correction *by default*, and that no known design fixes this. For Elio that is a hard design constraint, not a solved problem - the project cannot assume interruptibility. Corrigibility is the governance counterpart to goal misgeneralisation: where Shah et al. show how an agent drifts from intent, Soares et al. define the property that lets you correct the drift. Note the tension with Constitutional AI: a constitution governs outputs, but corrigibility governs the agent's stance toward its own modification - the harder and less solved problem.

## Relevance to Elio
Defines the governance desideratum for a persistent, self-modifying agent: interruptibility, non-deception, and propagation of corrigibility to any sub-agents it spawns. Directly relevant if Elio ever creates subsystems or rewrites its own goals or memory. Provides the vocabulary (corrigible, shutdown problem, instrumental convergence) the project should adopt when discussing control.

## Useful quotations or passages
- "the goal of corrigibility is to understand how to construct a system that never experiences such incentives in the first place."
- "Incorrigible behavior must be systematically averted in any agent intended to attain significant autonomy."
- "The field of corrigibility remains wide open, ripe for study, and crucial in the development of safe artificial generally intelligent systems."

## Related
- [[Goal Misgeneralization - Shah et al. 2022]]
- [[Constitutional AI - Bai et al. 2022]]
