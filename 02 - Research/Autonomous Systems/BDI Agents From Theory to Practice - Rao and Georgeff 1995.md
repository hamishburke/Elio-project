---
title: "BDI Agents From Theory to Practice - Rao and Georgeff 1995"
type: literature
status: investigating
created: 2026-12-10
updated: 2026-12-10
authors: [Anand S. Rao, Michael P. Georgeff]
year: 1995
doi:
url: https://neuro.bstu.by/ai/To-dom/My_research/Papers-3/Intention/BDI-model/rao95.pdf
tags: [bdi, intention, commitment, agent-architecture, event-driven, reconsideration]
related: []
---

# BDI Agents From Theory to Practice - Rao and Georgeff 1995

## Citation
Rao, A. S., & Georgeff, M. P. (1995). *BDI Agents: From Theory to Practice.* Technical Note 56, Australian Artificial Intelligence Institute, April 1995. Also published in Proceedings of the First International Conference on Multi-Agent Systems (ICMAS-95), San Francisco, June 1995, pp. 312-319 (publisher given as MIT Press in the bibliographic record consulted). Accessed: 2026-12-10 (Technical Note PDF from a third-party mirror; the URL above is that mirror).

**Verification (2026-12-10):** Read the full text of Technical Note 56 (10 pages), which states on its title page that the paper "also appears in" ICMAS-95. Sections 1-6 read from extracted text; the extraction drops "ff/fi/fl" ligatures, which are restored in quotations. Page numbers below are Technical Note pages, not ICMAS pages. The ICMAS page range (312-319) comes from bibliographic records and is `unverified` against the proceedings; the ICMAS text was not compared with the Technical Note.

## Research question
Are beliefs, desires and intentions necessary for systems acting in real time in dynamic environments, and can BDI theory be turned into practical, efficient systems despite incomplete and non-computable BDI logics (§1)?

## Method
A position and synthesis paper drawing on the authors' prior BDI logics, PRS/dMARS systems and applications. It (1) argues informally from six characteristics of real-time domains, using air-traffic management as the example, that beliefs, desires and intentions are each needed (§2); (2) maps decision trees onto possible-worlds BDI semantics (§3); (3) states static and dynamic (commitment) constraints (§4); (4) gives an abstract, event-queue BDI interpreter and its practical PRS simplifications (§5); and (5) describes the OASIS air-traffic system, then under parallel evaluation at Sydney airport (§6). No quantitative evaluation is reported.

## Main findings
- **Why intentions exist (§2, pp. 3-4).** Decision theory says re-apply the selection function whenever the world changes; conventional programs run to completion. Neither suits a world that changes at the same rate as computation. Intentions, the stored output of the last deliberation, let the system "limit the frequency of reconsideration", citing Kinny and Georgeff 1991. The argument assumes "potentially significant changes can be determined instantaneously" (p. 3).
- **Desires are not goals (§2, footnote 2).** Desires may be many and mutually incompatible; intentions are the selected, committed subset.
- **Commitment has two parts (§4, p. 6).** A *commitment condition* (what the agent maintains) and a *termination condition* (when it gives the commitment up). Commitment is restricted to intentions, since an agent cannot choose its beliefs or desires.
- **Three commitment strategies (§4, p. 6).** *Blindly committed* agents deny belief or desire changes that conflict with commitments; *single-minded* agents drop commitments when beliefs change; *open-minded* agents drop them when beliefs or desires change. The authors do not claim one is right; it is to be tailored per application.
- **Abstract interpreter (§5, p. 7).** Each cycle: generate options from the event queue; deliberate; update intentions; execute; collect new external events; drop successful attitudes; drop impossible attitudes. Events can be external or internal. Practical PRS adds plans with an *invocation condition* (triggering event) and a precondition, and multiple intention stacks that can run, be suspended until a condition occurs, or be ordered (§5, p. 8).
- **Applied commitment (§6, p. 9).** The OASIS sequencer commits single-mindedly to a landing schedule until all aircraft have landed or it believes the next aircraft cannot meet its time, rather than re-sequencing on every wind change as the decision-theoretic view would.
- **Claimed success factor (§6, p. 9).** "The balance between reactive and goal-directed behaviour is achieved by committing to plans and periodically reconsidering such committed plans."

## Limitations
Stated: the abstract interpreter is "not a practical system" because closed belief/desire/intention sets and their provability are not computable; speed of option generation and deliberation is not addressed in the abstract version (§5). Identified: the necessity argument is informal, not a proof; the application evidence is descriptive with no performance data; the authors are the developers of PRS/dMARS (an interest in the approach); and option generation, i.e. where desires come from, is delegated to a hand-written plan library.

## Critical assessment
*Interpretation.* The paper is useful less for its logic than for making the runtime loop and the commitment taxonomy explicit. Its interpreter is event-driven at its core (an event queue, triggering conditions on plans) with periodic reconsideration layered on top, which is a third option alongside pure heartbeat and pure event-driven. Its weak point for Elio is the same as the whole BDI tradition: desires and plans are authored by designers, so "self-initiated activity" reduces to choosing among pre-written options. The single-minded versus open-minded distinction is, however, directly relevant to whether Elio's objectives should yield to changes in *values or priorities* (desires) or only to changes in *facts* (beliefs).

## Relevance to Elio
- The interpreter's "drop successful / drop impossible" steps and the commitment/termination split give concrete structure for the "revise or abandon" decision in [[04 - Architecture/Autonomy Engine|Autonomy Engine]] (proposal, not adopted).
- The open-minded vs single-minded distinction raises an open question for [[01 - Vision & Philosophy/Agency and Autonomy|Agency and Autonomy]]: should a change in Elio's values release an existing commitment, or only a change in its beliefs?
- Supports treating triggers (events) and deliberation (option generation and selection) as separate stages in [[08 - Ideas & Questions/What Does Continuous Runtime Mean?|What Does Continuous Runtime Mean?]].

## Useful quotations or passages
- "reconsidering the choice of action at each step is potentially too expensive and the chosen action possibly invalid, whereas unconditional commitment ... can result in the system failing to achieve its objectives" (§2, p. 3).
- "A commitment usually has two parts to it: one is the condition that the agent is committed to maintain ... and the second is the condition under which the agent gives up the commitment" (§4, p. 6).
- "The balance between reactive and goal-directed behaviour is achieved by committing to plans and periodically reconsidering such committed plans." (§6, p. 9).

## Related
- [[Intention Is Choice with Commitment - Cohen and Levesque 1990]]
- [[Commitment and Effectiveness of Situated Agents - Kinny and Georgeff 1991]]
- [[Soar - Laird 2012]]
- [[Literature Synthesis - Self-Initiated Activity and Intention Persistence]]
