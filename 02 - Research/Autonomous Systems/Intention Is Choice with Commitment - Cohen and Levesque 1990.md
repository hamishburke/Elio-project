---
title: "Intention Is Choice with Commitment - Cohen and Levesque 1990"
type: literature
status: investigating
created: 2026-12-10
updated: 2026-12-11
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
- **Persistent goal (P-GOAL), §4, p. 236 (definition number in claim C1).** An agent has a persistent goal that *p* if it has the goal that *p* later be true, believes *p* is not currently true, and will keep the goal until it believes *p* is true or believes *p* will never be true. These are "necessary and sufficient for dropping a persistent goal" (§4). The authors call this grade of commitment "fanatical".
- **Intention as persistent goal (§6, p. 245; definition number in claim C2).** Intending to do an action is a persistent goal to have done it, knowingly. It is a commitment to success, not to being "on the verge of" acting.
- **Limited persistence assumption (§2.3, §3.6.2, Assumption 3.25).** Agents eventually drop every achievement goal: they cannot try forever, and they do not procrastinate forever. The authors note that this rules out an agent stuck in an infinite loop or a "compulsive gambler who continually thinks success is just around the corner" (p. 233).
- **Relativized commitment (§8, pp. 254-256; definition number in claim C5).** To end "fanaticism", a P-R-GOAL relative to a condition *q* may also be dropped when the agent comes to believe *q* is false. *q* is the background that justifies the intention, often the agent's reasons for adopting it (e.g. buying an umbrella relative to believing it will rain). Subgoals are relativized to supergoals; a request creates a commitment relative to the speaker's wanting it, so the requester can release the addressee (p. 256).
- **Architectural implication (§9).** The theory is a specification, "not ... a logic with which an agent should reason". One design consequence is to keep goals in a dependency network with the beliefs that support them, so that the agent stays in a goal state "at least until the supporting mental states change" (p. 258).
- **What is not covered.** The authors state that the analysis of intention maintenance "is not the same as a theory of intention formation" (p. 256), and that they "did not say how agents should form plans" (p. 259).

## Claim verification

Checked on 2026-12-11 against OCR text extracted from the scanned journal article (J. M. Vidal's online library). The OCR splits some words into spaced letters (e.g. "c o m m i t m e n t") and garbles logical symbols, so most passages avoid those spans and use `...` where they are skipped; where a contiguous span is needed, the OCR text is quoted as extracted ("-qq" in C5 is the OCR rendering of not-q). Page numbers are journal pages; for pages without a printed header in the OCR they are estimated from neighbouring headers.

| Claim ID | Claim | Locator | Verbatim passage | Support | Direction |
|---|---|---|---|---|---|
| C1 | A persistent goal (one grade of commitment, called fanatical) is kept until the agent thinks it satisfied or thinks it will never be true, and these conditions are necessary and sufficient for dropping it. | §4, Definition 4.1, p. 236 | "To capture one grade of commitment (fanatical) that an agent might have towards his goals, we define a persistent goal, P-GOAL, to be one that the agent will not give up until he thinks it has been satisfied, or until he thinks it will never be true. ... Thus, these conditions are necessary and sufficient for dropping a persistent goal." | supports | not_directional |
| C2 | (Fanatically) intending to do an action is a special kind of commitment (a persistent goal) to have done it, knowingly rather than accidentally; it is a commitment to success, to having done the action. | §6, Definition 6.1, p. 245 | "First of all, (fanatically) intending to do an action a is a special kind of c o m m i t m e n t (i.e., persistent goal) to have done a. However, it is not a c o m m i t m e n t just to doing a, for that would allow the agent to be committed to doing something accidentally or unknowingly. It seems reasonable to require that the agent be committed to believing he is about to do the intended action, and then doing it. Thus, intentions are future-directed, but here directed toward something happening next. This is as close as we can come to present-directed intention. Secondly, it is a c o m m i t m e n t to success--to having done the action." | supports | not_directional |
| C3 | Agents are assumed to have limited persistence and not to procrastinate forever, so they eventually drop all achievement goals. | §3.6.2, Assumption 3.25, pp. 233-234 | "They cannot try forever to achieve their goals; eventually they give up. On the other hand, agents do not forever defer working on their goals. ... Thus, agents eventually drop all achievement goals." | supports | not_directional |
| C4 | The assumption that agents eventually drop all achievement goals rules out pathological cases such as an agent executing an infinite loop or a compulsive gambler who keeps thinking success is just around the corner. | §3.6.2, pp. 233-234 | "Thus, agents eventually drop all achievement goals. Because one cannot conclude that agents always act on their goals, one needs to guard against infinite procrastination. However, one could have an agent who forever fails to achieve his goals, but believes success is still achievable. The limiting case here is an agent who executes an infinite loop. Another case is that of a compulsive gambler who continually thinks success is just around the corner. Our assumption rules out these pathological cases from consideration" | supports | not_directional |
| C5 | A necessary condition for giving up a relativized persistent goal (P-R-GOAL) is believing it satisfied, believing it unachievable, or believing the relativizing condition q false; such q form a background that justifies the intention and often are the agent's reasons (e.g. buying an umbrella relative to believing it will rain). | §8.1, Definition 8.1, p. 254 | "That is, a necessary condition for giving up a P-R-GOAL is that the agent x believes it is satisfied, or believes it is unachievable, or believes -qq. Such propositions q form a background that justifies the agent's intentions. In many cases, such propositions constitute the agent's reasons for adopting the intention. For example, x could adopt the persistent goal to buy an umbrella relative to his belief that it will rain. He could then consider dropping his persistent goal should he come to believe that the forecast has changed." | supports | not_directional |
| C6 | The intention engendered by a request seems to be a P-R-GOAL relative to the speaker's goal that the addressee do the act, so the addressee can get off the hook if he learns the speaker no longer wants it done. | §8.2, p. 256 | "The kind of intention that is engendered by a request seems to be a P-R-GOAL. Namely, the speaker tries to bring it about that (P-R-GOAL addressee (DONE addressee a) [GOAL speaker ©(DONE addressee a)]) . The addressee can get "off the h o o k " if he learns the speaker does not want him to do the act after all." | supports | not_directional |
| C7 | The theory can be regarded as a specification for designing an artificial agent and should not be viewed as a logic with which an agent should reason. | §9, p. 257 | "The theory presented here can be regarded as a specification for the design of an artificial agent, and should not be viewed as a logic with which an agent should reason." | supports | not_directional |
| C8 | The account of intention maintenance is not a theory of intention formation, and the paper does not say how agents should form plans. | §8.1, p. 256; §10, p. 259 | "a description of intention and its role in maintaining rational balance is not the same as a theory of intention formation. ... as we did not say how agents should form plans" | supports | not_directional |
| C9 | One could design a system that keeps its goals in a dependency network with its beliefs, so that it stays in a goal state at least until the supporting mental states change. | §9, p. 258 | "One could design a system that maintains rational balance by keeping its goals in a dependency network along with its beliefs, as has been done for the robot Flakey at SRI under the Intelligent Communicating Agents project. The robot would be in a goal state at least until the supporting mental states change." | supports | not_directional |

*Blind check (2026-12-11).* An independent judge, shown only each claim and its verbatim passage, re-checked every row after the first pass's disagreements were fixed by lengthening passages or narrowing claims; rows still disputed were narrowed again and re-judged. It agreed with every row.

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
