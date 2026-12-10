---
title: "Intention Is Choice with Commitment - Cohen and Levesque 1990"
type: literature
status: investigating
created: 2026-12-10
updated: 2026-12-10
authors: [Philip R. Cohen, Hector J. Levesque]
year: 1990
doi: 10.1016/0004-3702(90)90055-5
url: https://doi.org/10.1016/0004-3702(90)90055-5
tags: [intention, commitment, bdi, persistent-goals, agency, formal-logic]
related: []
---

# Intention Is Choice with Commitment - Cohen and Levesque 1990

## Citation
Cohen, P. R., & Levesque, H. J. (1990). *Intention Is Choice with Commitment.* Artificial Intelligence, 42(2-3), 213-261. https://doi.org/10.1016/0004-3702(90)90055-5. Accessed: 2026-12-10 (scanned copy of the published journal article hosted in J. M. Vidal's online library, 49 pages). Earlier versions appeared at the 1986 Timberline workshop, AAAI-87 and in *Intentions in Communication* (footnote, p. 213).

**Verification (2026-12-10):** Read from the full text of the published article (text extracted from the scan): Abstract, §1.1, §1.4-1.6, §2.3, §3.6.2, §4 (Definition 4.1), §6.1 (Definition 6.1), §8 (Definitions 8.1-8.3), §9, §10. Quotations below are checked against that text; page numbers are journal pages. Not checked: the formal semantics (§3.2), proofs and theorems in §4-7, and §7.2's formal solution of the Little Nell problem (only its heading and the informal statement in §1.5 were read).

## Research question
What principles should govern the "rational balance" among an agent's beliefs, goals, actions and intentions, and in particular, under what conditions may an agent drop a goal it has committed to (§1.1)?

## Method
A formal specification in a modal logic of belief (BEL), goal (GOAL) and action over courses of events, with temporal operators (§3). Intention is not primitive: it is built as a composite of *choice* (a chosen, consistent goal) and *commitment* (persistence of that goal until stated conditions hold) (§1.6). The analysis is tested against Bratman's three functional roles of intention (intentions pose problems, screen admissibility of other intentions, and are tracked and replanned for) and against the "Little Nell" problem of giving up too soon (§1.4-1.5). It is a theory, not an implemented or empirically evaluated system.

## Main findings
- **Persistent goal (P-GOAL), Definition 4.1 (p. 236).** An agent has a persistent goal that *p* if it has the goal that *p* later be true, believes *p* is not currently true, and will keep the goal until it believes *p* is true or believes *p* will never be true. These are "necessary and sufficient for dropping a persistent goal" (§4). The authors call this grade of commitment "fanatical".
- **Intention as persistent goal (§6, Definition 6.1, p. 245).** Intending to do an action is a persistent goal to have done it, knowingly. It is a commitment to success, not to being "on the verge of" acting.
- **Limited persistence assumption (§2.3, §3.6.2, Assumption 3.25).** Agents eventually drop every achievement goal: they cannot try forever, and they do not procrastinate forever. The authors note that this rules out an agent stuck in an infinite loop or a "compulsive gambler who continually thinks success is just around the corner" (p. 233).
- **Relativized commitment (§8, Definition 8.1, pp. 254-256).** To end "fanaticism", a P-R-GOAL relative to a condition *q* may also be dropped when the agent comes to believe *q* is false. *q* is the background that justifies the intention, often the agent's reasons for adopting it (e.g. buying an umbrella relative to believing it will rain). Subgoals are relativized to supergoals; a request creates a commitment relative to the speaker's wanting it, so the requester can release the addressee (p. 256).
- **Architectural implication (§9).** The theory is a specification, "not ... a logic with which an agent should reason". One design consequence is to keep goals in a dependency network with the beliefs that support them, so that the agent stays in a goal state "at least until the supporting mental states change" (p. 258).
- **What is not covered.** The authors state that the analysis of intention maintenance "is not the same as a theory of intention formation" (p. 256), and that they "did not say how agents should form plans" (p. 259).

## Limitations
Stated: single-course-of-events possible worlds rather than branching time; no simultaneous actions; no default or non-monotonic reasoning (§10). Identified: purely formal and idealised (logical omniscience about one's own goals, no resource bounds on reasoning, belief changes taken as given); no empirical test; it says *when an agent may* drop a goal, not *when it should* reconsider, which is the question Kinny and Georgeff take up experimentally.

## Critical assessment
*Interpretation.* The paper's lasting contribution is the exact form of the drop conditions: achieved, believed impossible, or justification withdrawn. That third condition turns a goal from a standing instruction into something held *for reasons*, which is close to how Elio wants beliefs to behave. Its weakness for Elio is that it specifies a rational ideal and is silent on the costs of checking those conditions, on how goals originate, and on agents whose beliefs about achievement or impossibility are themselves unreliable (the dominant failure in current LLM agents, see [[Vending-Bench - Backlund and Petersson 2025]]).

## Relevance to Elio
- Supplies a precise, citable vocabulary for "revise or abandon an objective" in [[04 - Architecture/Autonomy Engine|Autonomy Engine]]: objectives could carry explicit termination conditions and the beliefs they are relativized to. This is a proposal, not an accepted design.
- The relativized request analysis maps onto [[01 - Vision & Philosophy/Influence vs Authority|Influence vs Authority]]: a user request yields a commitment relative to the user's continuing to want it, distinct from Elio's own objectives held relative to Elio's reasons (interpretation).
- Names the two failure directions the [[03 - Experiments/Agency/Experiment - Self-Initiated Activity|Self-Initiated Activity experiment]] should measure: giving up too soon (Little Nell) and fanatical persistence.

## Useful quotations or passages
- "keep (or commit to) intentions, but not forever" (§1.1, p. 214).
- "the essence of the Little Nell problem is the more general problem of an agent's giving up an intention too soon" (§1.5, p. 219).
- "a description of intention and its role in maintaining rational balance is not the same as a theory of intention formation" (§8.1, p. 256).
- "we surely would want a robot to be persistent in pursuing its goals, but not fanatically so" (§10, p. 258).

## Related
- [[BDI Agents From Theory to Practice - Rao and Georgeff 1995]]
- [[Commitment and Effectiveness of Situated Agents - Kinny and Georgeff 1991]]
- [[Literature Synthesis - Self-Initiated Activity and Intention Persistence]]
