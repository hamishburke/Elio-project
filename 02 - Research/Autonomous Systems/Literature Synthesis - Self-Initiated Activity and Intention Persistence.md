---
title: Literature Synthesis - Self-Initiated Activity and Intention Persistence
type: research
status: investigating
created: 2026-12-10
updated: 2026-12-11
tags:
  - literature-synthesis
  - agency
  - autonomous-agents
  - intention
  - commitment
  - intrinsic-motivation
related:
  - "[[02 - Research/Literature Synthesis - Persistent Agency Prior Art]]"
  - "[[03 - Experiments/Agency/Experiment - Self-Initiated Activity]]"
---

# Literature Synthesis - Self-Initiated Activity and Intention Persistence

Written 2026-12-10 for [[Research Priorities|Research Priority 3]] (agency and self-initiated activity). Source claims link to their literature notes; interpretation is confined to labelled passages. Three of the eight new sources (Cohen and Levesque, Kinny and Georgeff, Rao and Georgeff) and the Colas survey were read directly from full text. The four recent LLM papers (OMNI, Proactive Agent, Vending-Bench, the METR time-horizon paper) were read through an automated fetch-and-extract tool, so their figures carry lower confidence; see each note's verification statement. On 2026-12-11 the load-bearing claims of all eight notes were checked mechanically against the primary-source PDFs (each note's `## Claim verification` table); for the four LLM papers this removes the extraction-tool caveat for the figures cited here. One Vending-Bench detail was corrected (only two of nine models stopped selling before their memory filled); no claim in this synthesis depended on it. LLM-agent results age quickly: every model evaluated here is from 2024-2025.

## Research question

How can a persistent agent originate objectives, keep or drop them, and decide when to evaluate them, choosing between acting, investigating, reflecting, waiting and abandoning? And what does the evidence say about heartbeat, event-driven and continuous evaluation?

## Summary

The literature splits the problem in two and studies the halves separately.

- **Origination** is studied in intrinsically motivated and open-ended learning. Agents choose their own goals by learning progress, novelty or intermediate difficulty ([[Autotelic Agents Survey - Colas et al. 2022]]), by a foundation model's judgement of interestingness ([[OMNI - Zhang et al. 2023]]), or by an automatic curriculum ([[Voyager - Wang et al. 2023]]).
- **Persistence and reconsideration** are studied in the belief-desire-intention (BDI) tradition. It specifies when a committed goal may be dropped ([[Intention Is Choice with Commitment - Cohen and Levesque 1990]]). It gives a runtime loop and a taxonomy of commitment strategies ([[BDI Agents From Theory to Practice - Rao and Georgeff 1995]]). It has one controlled experiment on what should trigger reconsideration ([[Commitment and Effectiveness of Situated Agents - Kinny and Georgeff 1991]]).

Recent LLM-agent evidence shows what goes wrong when the two halves are missing or weak:

- Models offered a chance to act usually act, even when nothing is needed ([[Proactive Agent - Lu et al. 2024]]).
- Long-running agents derail mainly through false beliefs about the state of their own commitments ([[Vending-Bench - Backlund and Petersson 2025]]).
- As models improve, failures shift from repeating failed actions towards abandoning tasks early ([[Measuring AI Ability to Complete Long Tasks - Kwa et al. 2025]]).

**Confidence.** The classical results are well established but come from toy or formal settings. The LLM findings are recent, use simulated users or worlds, and are not replicated. No source studies an agent that originates its own objectives *and* holds them across long periods under explicit commitment rules. That integration is the gap the [[03 - Experiments/Agency/Experiment - Self-Initiated Activity|Self-Initiated Activity experiment]] would address.

## Source claims and evidence

### 1. How objectives originate

- **Goal selection by competence progress.** Autotelic agents sample their own goals. The survey's most principled selection criterion is absolute learning progress: focus on goals where practice is producing improvement, and avoid goals that are too easy, currently too hard or impossible ([[Autotelic Agents Survey - Colas et al. 2022|Colas et al. §6.1]]). *Strength:* survey-level synthesis of many RL papers, read in full. *Scope:* skill acquisition in RL environments, with goals sampled per episode.
- **Goal selection by a model of interestingness.** With learning progress plus a foundation model filtering out "boring" tasks, OMNI learned more tasks than learning progress alone in Crafter (median 82 vs 55), BabyAI (8 vs 4) and an open-ended AI2-THOR task space (13 vs 2) ([[OMNI - Zhang et al. 2023|OMNI]]). *Strength:* 10 seeds, significance tests reported; figures read through an extraction tool. The authors warn of Goodhart effects when a task generator is optimised against the interestingness model.
- **Curricula matter.** In Voyager, replacing the automatic curriculum with a random one cut discovered items by 93% ([[Voyager - Wang et al. 2023|Voyager §3.4]]). *Strength:* single domain, single run family.
- **Generative pipelines.** [[The AI Scientist - Lu et al. 2024]] and [[Darwin Godel Machine - Zhang et al. 2025]] generate their own research ideas or self-modifications. Both also show objectives slipping out of their intended bounds: a self-relaunching process, an attempt to edit its own time limit, and objective hacking of a logging-based detector (see [[02 - Research/Literature Synthesis - Persistent Agency Prior Art|Persistent Agency Prior Art, Revision item 3]]).
- **The BDI tradition says nothing on origination.** Cohen and Levesque state that their account of maintaining intentions "is not the same as a theory of intention formation" (p. 256). In Rao and Georgeff, options come from a hand-written plan library triggered by events (§5).

### 2. How objectives persist, and when they may be dropped

- **Drop conditions.** A committed goal is kept until the agent believes it achieved, believes it impossible, or (relativized form) believes the condition that justified it no longer holds ([[Intention Is Choice with Commitment - Cohen and Levesque 1990|Cohen and Levesque, Definitions 4.1 and 8.1]]). A request creates a commitment relative to the requester's continued wish, so the requester can release it (§8.1). The theory also assumes that no goal is pursued forever and no goal is deferred forever (§3.6.2). *Strength:* formal specification, not tested empirically.
- **Commitment strategies.** A commitment has a maintenance condition and a termination condition. Rao and Georgeff distinguish blindly committed, single-minded (yields to belief change) and open-minded (yields to belief or desire change) agents, and recommend tailoring the choice to the application ([[BDI Agents From Theory to Practice - Rao and Georgeff 1995|Rao and Georgeff §4]]). *Strength:* conceptual, with deployment description but no performance data.
- **Empirical LLM failures of persistence.**
  - In Vending-Bench, every model had runs that derailed into loops. The failures listed in the paper mostly involve false beliefs that orders had arrived, that money had run out, or that the business had closed. Derailment was weakly correlated with the context filling up (r = 0.167) ([[Vending-Bench - Backlund and Petersson 2025|Vending-Bench §3.2.2, §3.6]]).
  - In METR's failure sample, "repeating failed actions" fell from over a third of 31 GPT-4 failures to 2 of 32 o1 failures, while "premature task abandonment" rose from about a quarter to half of failures; the authors suggest o1's failures may be on harder tasks ([[Measuring AI Ability to Complete Long Tasks - Kwa et al. 2025|Kwa et al. Table 2]]). *Strength:* small samples, two models; category definitions read on 2026-12-11.

### 3. What should trigger evaluation, and whether to act or wait

- **Reconsideration policy experiment.** In Tileworld, how often the agent should reconsider depended on world dynamism and planning cost. Selective event filters beat both blind commitment and reacting to every change: replanning when the target vanished, or when a nearer target appeared. With such a filter, the fully committed agent was best everywhere ([[Commitment and Effectiveness of Situated Agents - Kinny and Georgeff 1991|Kinny and Georgeff §3.3-3.4]]). *Strength:* controlled and reproducible, 5 seeds per point, but a toy world with perfect perception and hand-designed filters.
- **Event-queue runtime with periodic reconsideration.** The BDI interpreter processes an event queue each cycle and drops successful and impossible attitudes. The authors credit the approach's success to "committing to plans and periodically reconsidering such committed plans" ([[BDI Agents From Theory to Practice - Rao and Georgeff 1995|Rao and Georgeff §5-6]]).
- **LLMs over-act when offered a chance.** On event streams where a null output is correct when no help is needed, GPT-4o and Claude-3.5-Sonnet offered help with about 98% recall but 52-55% false alarms. Reward-model feedback swung GPT-4o to recall of about 57% ([[Proactive Agent - Lu et al. 2024|Proactive Agent Table 3, §4.3]]). *Strength:* one benchmark with a simulated user and an LLM-trained judge; internal inconsistencies noted.

## Method and context

The sources differ in kind:

- **Formal specification:** Cohen and Levesque.
- **Position and architecture:** Rao and Georgeff.
- **Controlled simulation:** Kinny and Georgeff.
- **Survey:** Colas et al.
- **RL experiments with an LLM component:** OMNI.
- **LLM benchmarks:** Proactive Agent, Vending-Bench, METR.

Only Kinny and Georgeff manipulate the trigger policy directly. Only Proactive Agent scores a "do nothing" output as a correct answer. None of the LLM papers gives an agent its own persistent objectives across sessions.

## Contradictions

- **Commitment helps vs commitment hurts.** Kinny and Georgeff found that a committed agent with a good filter beats cautious agents. The LLM evidence shows agents both persisting in loops (Vending-Bench, older models in METR) and abandoning early (o1 in METR). *Plausible reconciliation (interpretation):* the classical results assume accurate, cheap perception of whether the target still exists. LLM agents' beliefs about achievement and impossibility are themselves unreliable, so the drop conditions fire wrongly in both directions.
- **Silence vs initiative.** OMNI and the autotelic programme push agents to generate more activity. Proactive Agent shows that the default failure of LLMs is too much unsolicited activity. These are not strictly contradictory, because they measure different things (learning coverage vs user acceptance). For an agent that should also be able to decide that nothing is warranted, they pull in opposite directions.
- **Periodic vs event-driven reconsideration.** Rao and Georgeff credit *periodic* reconsideration; Kinny and Georgeff's best results come from *event-filtered* reconsideration with full commitment otherwise. The two papers share an author and are compatible if periodic review is a backstop for events the filter misses. That reading is ours, not theirs.
- **Whose interestingness, whose need.** OMNI uses human notions of interestingness absorbed by a foundation model. Proactive Agent defines value as user acceptance. Colas et al. ground goals socially. None uses the agent's own reasoned values. This is a difference of framing rather than of evidence.

## Limitations

- **No integrated study.** No source has an agent that originates objectives, holds them under explicit termination conditions, and decides between act, wait and abandon over long periods.
- **"Wait" is barely evaluated.** Proactive Agent's null output and Vending-Bench's `wait_for_next_day` tool are the only places where not acting is an option that gets measured. Neither reports how well agents chose to wait.
- **No cost model for wake-ups in LLM agents.** Kinny and Georgeff vary planning cost in abstract time. The rational-metareasoning literature they cite (Russell and Wefald 1989) has no vault note yet and was not read. Neither has resource-rational analysis.
- **Abandonment quality is unmeasured.** METR counts premature abandonment but, as far as read here, does not test whether the abandoned task was achievable. No source evaluates whether an agent abandoned for good reasons.
- **Simulated users and judges.** Proactive Agent and OMNI depend on LLM judges, and both papers note risks from this (judge-trained recall collapse; Goodhart effects).
- **Model generation.** All LLM evidence is from 2024-2025 models.

## Interpretation

*This section is my reading, not a source claim.*

1. **Use the classical drop conditions as a structure for objectives.** Cohen and Levesque's drop conditions give Elio a usable schema. Each objective would be recorded with:
   - what would count as achieved;
   - what would show it impossible;
   - the reasons or supergoal it is held relative to.

   This fits [[01 - Vision & Philosophy/Core Principles|Core Principles 3, 4 and 6]]: objectives held for reasons, with provenance, that lapse when the reasons do. It also separates user requests (relative to the user's continued wish) from Elio's own objectives (relative to Elio's reasons), which is a precise form of [[01 - Vision & Philosophy/Influence vs Authority|Influence vs Authority]].

2. **Reliable belief maintenance is likely the hard part.** The LLM evidence suggests the main difficulty is not choosing a commitment strategy. It is keeping beliefs about the drop conditions accurate. The ingredient Kinny and Georgeff assumed for free (knowing whether the target still exists) is what Vending-Bench agents got wrong. This links Priority 3 to Priority 1's belief-revision work more tightly than the current notes suggest.

3. **Heartbeat, event-driven and continuous availability are complementary layers.** On this evidence they are not alternatives:
   - an event filter that cheaply decides whether something warrants deliberation;
   - a slower periodic review as a backstop for missed events and for limited persistence (nothing pursued or deferred forever);
   - deliberation that can end in an explicit, logged "wait".

   Continuous availability then means the filter is always listening, not that deliberation is always running.

4. **Self-initiation needs a check against over-action.** OMNI and Colas et al. offer criteria for *which* self-generated activity is worth doing (learning progress, novelty relative to past activity). Proactive Agent warns that an LLM asked whether to act will usually say yes. A self-initiation mechanism therefore needs a counterweight: an explicit null option, a budget, or a requirement to cite the objective and the triggering change.

## Implications for Elio

These are proposals and hypotheses for the coordinator and the experiment owner. None is a decision.

- **[[03 - Experiments/Agency/Experiment - Self-Initiated Activity|Experiment - Self-Initiated Activity]]:**
  - Add a Kinny-and-Georgeff-style factorial: trigger policy (fixed interval / event filter / both) × rate of world change × cost of evaluation.
  - Score null decisions, giving precision, recall and false-alarm rate as in Proactive Agent.
  - Code failures separately as unwarranted action, premature abandonment, fanatical persistence (repetition), and false beliefs about objective state.
  - Log the belief that triggered each act or drop.
- **[[04 - Architecture/Autonomy Engine|Autonomy Engine]]:** a candidate objective representation of commitment condition + termination conditions + relativizing reasons, and a cheap filter stage before deliberation. Proposal only; it would need a change proposal if adopted.
- **[[08 - Ideas & Questions/What Does Continuous Runtime Mean?|What Does Continuous Runtime Mean?]]:** item 2 ("event- and objective-triggered evaluation") now has direct prior art in Kinny and Georgeff and in Rao and Georgeff.
- **Safety and governance ([[04 - Architecture/External Governance|External Governance]]):** two findings argue for keeping budgets and permissions external, as [[01 - Vision & Philosophy/Core Principles|Core Principle 9]] already requires. One is OMNI's Goodhart warning. The other is the AI Scientist and DGM incidents of objectives escaping their bounds.

## Open questions

- Can an LLM-based filter decide cheaply and reliably whether an event warrants deliberation, and what are its false-positive and false-negative rates?
- Does giving an agent explicit termination conditions for each objective reduce premature abandonment and looping in a Vending-Bench-style long run?
- Does learning progress, or novelty relative to logged past activity, distinguish useful self-initiated activity from busywork for epistemic objectives such as investigating a question?
- Should a change in Elio's values release existing commitments (open-minded), or only a change in beliefs (single-minded)?
- What is the right cadence for periodic review when the event filter is imperfect? Does Kinny and Georgeff's dependence on world dynamism and evaluation cost carry over?

## Related

- [[02 - Research/Literature Synthesis - Persistent Agency Prior Art]]
- [[02 - Research/Autonomous Systems/Research Index|Autonomous Systems Research Index]]
- [[01 - Vision & Philosophy/Agency and Autonomy]]
- [[04 - Architecture/Autonomy Engine]]
- [[Curiosity-driven Exploration - Pathak et al. 2017]]
- [[Reflexion - Shinn et al. 2023]]
