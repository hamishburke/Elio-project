---
title: "Commitment and Effectiveness of Situated Agents - Kinny and Georgeff 1991"
type: literature
status: investigating
created: 2026-12-10
updated: 2026-12-10
authors: [David N. Kinny, Michael P. Georgeff]
year: 1991
doi:
url: https://www.ijcai.org/Proceedings/91-1/Papers/014.pdf
tags: [commitment, reconsideration, bdi, tileworld, meta-level-control, event-driven]
related: []
---

# Commitment and Effectiveness of Situated Agents - Kinny and Georgeff 1991

## Citation
Kinny, D. N., & Georgeff, M. P. (1991). *Commitment and Effectiveness of Situated Agents.* In Proceedings of the Twelfth International Joint Conference on Artificial Intelligence (IJCAI-91), Vol. 1, pp. 82-88. https://www.ijcai.org/Proceedings/91-1/Papers/014.pdf. Accessed: 2026-12-10. (Some bibliographic records give pp. 82-87; the PDF runs to p. 88 including references.)

**Verification (2026-12-10):** Read the full text of the IJCAI proceedings PDF (7 pages), all sections, from extracted text. Figures could not be read as images; the curve descriptions below are the authors' prose descriptions of Figures 1-10, not values read off the plots. No numeric effectiveness values per condition are given in the text.

## Research question
How does an agent's commitment to its current plan affect its effectiveness in a dynamic world, and which strategies for reacting to change (what should trigger replanning) work best (§1)?

## Method
A PRS (Procedural Reasoning System) agent in a simplified Tileworld: a grid on which holes with random scores, life-expectancies and gestation periods appear and vanish; the agent scores by reaching them (§2.1). The agent has perfect, zero-cost knowledge of the current world and plans single-target shortest paths (§2.2). Controlled variables (§2.3-2.4, §3):
- **Rate of world change** (ratio of world clock to agent clock; written "I" in the extracted text, exact symbol `unverified`, written γ here).
- **Planning time** p (cost of forming a plan, in abstract time).
- **Degree of boldness:** the number of plan steps executed before replanning. 1 step = *cautious*, 4 = *normal*, whole plan = *bold*.
- **Reaction strategy:** which events trigger replanning in a bold agent: none (blind commitment), target disappears, target disappears or a nearer hole appears, target disappears or any new hole appears.

Effectiveness = score / maximum possible score. Each point is a standard experiment of 5 games differing only in random seed; curves span up to 15 values of γ (§2.5).

## Main findings
- **Effectiveness falls steeply once the world changes faster than the agent can act** (effectiveness from 0.9 to 0.5 for a factor-of-2 rise in γ; §3.1).
- **Cautious agents suffer more from planning cost.** Raising p separates the cautious agent's curves much more than the bold agent's, because it replans every step (§3.2).
- **The best degree of boldness depends on planning cost and dynamism.** With p = 4 the bold agent beats normal, which beats cautious. As p falls, the gap narrows and, in more dynamic worlds, the normal agent overtakes the bold one; at p = 1 the cautious agent matches the bold one at high rates of change (§3.3, Figures 5-7). The authors' explanation: in slow worlds frequent replanning is a burden; in fast worlds boldness "continues to pursue vanished targets or fails to notice better opportunities".
- **Selective event filters beat both blind commitment and indiscriminate reactivity.** Replanning when the target disappears "improves performance significantly"; adding replanning when a nearer hole appears is "better still"; reacting to *any* new hole is worse than blind commitment except at high γ, and improves relative to blind commitment when planning is cheaper (p = 1) (§3.4, Figures 8-9).
- **With a good filter, boldness wins everywhere.** For an agent that replans whenever its target disappears, the bold agent was "everywhere superior to the more cautious ones" (§3.4, Figure 10).
- **Conclusion:** "the combination of commitment with intelligent reactive replanning was observed to result in optimal behaviour" for the domains explored (§4).

## Limitations
Stated or implicit in the design: a toy gridworld; perfect and free perception; correct and complete plans; single-target planning; abstract time; 5 seeds per point (§2.2, §2.5). "Optimal" in §4 means best among the strategies tried, not a proven optimum. Identified: the event filters are hand-designed for the domain (the agent does not learn which events matter); the agent never has to decide *whether* to have goals at all, only which hole to pursue; the results are qualitative curve shapes with no statistical tests.

## Critical assessment
*Interpretation.* This is the closest thing the classical literature has to a controlled experiment on Elio's heartbeat-versus-event question. A fixed reconsideration interval (k steps) is a heartbeat; a reaction strategy is an event filter. The result is that neither pure policy is best: commitment plus a cheap filter tuned to *relevance* of events (the current target vanished, a better option appeared) dominated. The key enabler is the paper's own principle, citing Russell and Wefald: decide cheaply whether an event warrants expensive deliberation (§2.3). Whether this transfers to LLM agents is untested: for an LLM, "planning time" is token cost and latency, and perception is not perfect, so the filter itself can be wrong.

## Relevance to Elio
- Directly informs the comparison conditions in [[03 - Experiments/Agency/Experiment - Self-Initiated Activity|Experiment - Self-Initiated Activity]] (fixed schedule vs event-triggered vs periodic evaluation) and suggests adding *rate of world change* and *cost of evaluation* as manipulated variables, since the best policy depended on both.
- Supports [[01 - Vision & Philosophy/Core Principles|Core Principle 8]] (a timer can trigger evaluation but is not agency) with experimental evidence that *what* triggers reconsideration matters more than how often.
- Bears on [[08 - Ideas & Questions/What Does Continuous Runtime Mean?|What Does Continuous Runtime Mean?]]: being "always available" is cheap only if most events are filtered without full deliberation.

## Useful quotations or passages
- "The key is to decide cheaply using some simple estimate of utility whether an event warrants more expensive deliberation" (§2.3, p. 83).
- "reacting to any new hole is worse than blind commitment, except for high values of γ" (§3.4, p. 87; the rate symbol is transcribed as γ, see Method).
- "the combination of commitment with intelligent reactive replanning was observed to result in optimal behaviour" (§4, p. 88).

## Related
- [[Intention Is Choice with Commitment - Cohen and Levesque 1990]]
- [[BDI Agents From Theory to Practice - Rao and Georgeff 1995]]
- [[Literature Synthesis - Self-Initiated Activity and Intention Persistence]]
