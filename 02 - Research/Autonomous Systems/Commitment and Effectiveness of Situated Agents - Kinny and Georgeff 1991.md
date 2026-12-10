---
title: "Commitment and Effectiveness of Situated Agents - Kinny and Georgeff 1991"
type: literature
status: investigating
created: 2026-12-10
updated: 2026-12-11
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
- **The best degree of boldness depends on planning cost and dynamism.** With p = 4 the bold agent beats normal, which beats cautious. As p falls, the gap narrows (C4) and, in more dynamic worlds, the normal agent overtakes the bold one (`unverified` by the blind check: the sentence is split by figures in the PDF text, C11); at p = 1 the cautious agent matches the bold one at high rates of change (§3.3, Figures 5-7; C10). The authors' explanation: in slow worlds frequent replanning is a burden; in fast worlds boldness "continues to pursue vanished targets or fails to notice better opportunities".
- **Selective event filters beat both blind commitment and indiscriminate reactivity.** Replanning when the target disappears "improves performance significantly"; adding replanning when a nearer hole appears is "better still"; reacting to *any* new hole is worse than blind commitment except at high γ, and improves relative to blind commitment when planning is cheaper (p = 1) (§3.4, Figures 8-9).
- **With a good filter, boldness wins everywhere.** For an agent that replans whenever its target disappears, the bold agent was "everywhere superior to the more cautious ones" (§3.4, Figure 10).
- **Conclusion:** "the combination of commitment with intelligent reactive replanning was observed to result in optimal behaviour" for the domains explored (§4).

## Claim verification

Checked on 2026-12-11 against text extracted from the IJCAI-91 proceedings PDF. The rate-of-change symbol is extracted as "I" and transcribed as γ in this note. Page numbers are proceedings pages.

| Claim ID | Claim | Locator | Verbatim passage | Support | Direction |
|---|---|---|---|---|---|
| C1 | Each plotted point is a standard experiment of 5 games with identical initial configurations differing only in random seed, and an agent is characterized by running such experiments at up to 15 points spanning a range of values of I. | §2.5, p. 84 | "This led us to define a standard experiment consisting of 5 games with identical initial configurations, but differing in the random seed that determined their evolution. The variation in effectiveness was recorded and served as a confidence limit on the mean effectiveness value. Each such experiment produced one point on a graph. A characterization of an agent consisted in running such an experiment at up to 15 points spanning a 25 range of values in I ." | supports | not_directional |
| C2 | For a bold agent, once holes start to disappear before being filled, effectiveness declines with a sudden, initially steep onset, falling from 0.9 to 0.5 for a factor of 2 increase in the rate of world change. | §3.1, p. 85 | "Figure 1 shows the effectiveness c of a bold agent as a function of I across 2 orders of magnitude. At the baseline rate of world change (I = 1) in our standard world, holes appear and disappear sufficiently slowly that any agent with a moderately effective strategy will successfully fill each hole soon after it appears and achieve a perfect score (c = 1). As I increases, hole life-expectancies decrease reciprocally, as measured by the agent's clock. Eventually holes start to disappear before the agent has filled them, and c drops below 1. This decline in effectiveness has a sudden onset and is initially steep, with c falling from 0.9 to 0.5 for a factor of 2 increase in I." | supports | negative |
| C3 | With planning time p = 4, the bold agent beats the normal agent, which beats the cautious agent. | §3.3, Figure 5, p. 86 | "All have planning time p = 4 ... In this case the bold agent is superior to the normal agent, which is superior to the cautious agent." | supports | positive |
| C4 | As planning time decreases, the gap between the cautious and the bolder agents becomes narrower. | §3.3, Figures 6-7, p. 86 | "An interesting phenomenon appears as we continue to make this comparison while decreasing the planning time p (Figures 6 and 7). As p decreases two things happen: the gap between the cautious and the bolder agents becomes narrower" | supports | not_directional |
| C5 | For a bold agent with p = 2, replanning when the target disappears improves performance significantly, and adding replanning when a nearer hole appears is better still. | §3.4, Figure 8, p. 87 | "The performance curves for these strategies, for a bold agent with p = 2, appear in Figure 8. We observe that reacting to the disappearance of the target improves performance significantly. Combining this with replanning when a nearer hole appears is better still." | supports | positive |
| C6 | Reacting to any new hole is worse than blind commitment except at high values of I, and improves relative to blind commitment when planning is cheaper. | §3.4, Figures 8-9, p. 87 | "reacting to any new hole is worse than blind commitment , except for high values of I ... the strategy of reacting to every new hole has improved relative to blind commitment, due to the decreased cost of planning." | supports | mixed |
| C7 | For an agent that replans whenever its target disappears, the bold agent is everywhere superior to more cautious agents. | §3.4, Figure 10, p. 87 | "In Figure 10 we see the effect of degree of boldness for an agent that replans whenever its target disappears. Comparing these results with Figure 7, it is seen that the simple change in commitment from blind to reactive results in the bold agent being everywhere superior to the more cautious ones." | supports | positive |
| C8 | The authors conclude that commitment combined with intelligent reactive replanning gave optimal behaviour in the domains they explored. | §4, p. 88 | "For the domains and agents we have explored, the combination of commitment with intelligent reactive replanning was observed to result in optimal behaviour." | supports | positive |
| C9 | The design principle is to decide cheaply whether an event warrants more expensive deliberation. | §2.3, p. 83 | "The key is to decide cheaply using some simple estimate of utility whether an event warrants more expensive deliberation" | supports | not_directional |
| C10 | In the final graph, the cautious agent is as effective as the bold agent at high rates of change. | §3.3, Figure 7, p. 87 | "In the final graph the cautious agent is as effective as the bold agent at high rates of change." | supports | null_effect |
| C11 | The normal agent becomes superior to the bold agent in more dynamic worlds. | §3.3, pp. 86-87 (the sentence is split across a page break and Figures 6-7 in the PDF text, so no short contiguous passage carries it) | "the normal agent becomes ... superior to the bold agent in more dynamic worlds." | unresolved | positive |

*Blind check (2026-12-11).* An independent judge, shown only each claim and its verbatim passage, re-checked every row after the first pass's disagreements were fixed by lengthening passages or narrowing claims; rows still disputed were narrowed again and re-judged. It agreed on every row after C1, C6 and C10 were narrowed to the passage's own terms (I for the rate of world change; no planning-time qualifier). C11 stays `unresolved`: its passage skips words between "becomes" and "superior".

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
